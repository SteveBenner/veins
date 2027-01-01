import argparse
import hashlib
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile


def fail(message):
    raise ValueError(message)


def regular(path):
    return path.exists() and not path.is_symlink() and path.is_file()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def atomic(path, data, mode=0o644):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix='.veins-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(name, mode)
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def safe_dirs(root, target):
    path = root
    for part in target.relative_to(root).parts:
        path = path / part
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            fail('unsafe directory: ' + str(path))


def owned_dir(path):
    if path.exists() and (path.stat().st_uid != os.geteuid() or not os.access(path, os.W_OK)):
        fail('directory must be owned and writable by the current user: ' + str(path))


def managed(path, begin, end, content, remove=False):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        fail('unsafe instruction file: ' + str(path))
    old = path.read_bytes().decode('utf-8') if path.exists() else ''
    if old.count(begin) != old.count(end) or old.count(begin) > 1:
        fail('invalid managed block: ' + str(path))
    block = begin + '\n' + content + '\n' + end
    if begin in old:
        start = old.index(begin)
        finish = old.index(end, start) + len(end)
        oldblock = old[start:finish]
        if oldblock != block:
            fail('managed block was edited: ' + str(path))
        if remove and old[finish:finish + 1] == '\n':
            finish += 1
        new = old[:start] + ('' if remove else block) + old[finish:]
    else:
        new = old if remove else old + ('\n' if old and not old.endswith('\n') else '') + block + '\n'
    return new.encode()


def main():
    parser = argparse.ArgumentParser(description='Install Veins from a local verified distribution.')
    parser.add_argument('--from', dest='source', default=str(Path(__file__).resolve().parent), metavar='DIST')
    parser.add_argument('--prefix', default=str(Path.home() / '.local'), metavar='ABSOLUTE')
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--rollback', action='store_true')
    actions.add_argument('--uninstall', action='store_true')
    parser.add_argument('--agents', choices=['codex', 'claude', 'both'])
    parser.add_argument('--project', metavar='ABSOLUTE')
    parser.add_argument('--adopt-sha256', metavar='DIGEST')
    args = parser.parse_args()
    prefix = Path(args.prefix)
    if args.project and any(ch in args.project + str(prefix) for ch in '\r\n'):
        fail('managed paths must occupy one line')
    if not prefix.is_absolute() or '..' in prefix.parts:
        fail('prefix must be an absolute path without ..')
    if bool(args.agents) != bool(args.project):
        fail('--agents and --project must be supplied together')
    safe_dirs(Path('/'), prefix)
    ancestor = prefix
    while not ancestor.exists():
        ancestor = ancestor.parent
    owned_dir(ancestor)
    bindir = prefix / 'bin'
    state = prefix / 'share' / 'veins-installer'
    safe_dirs(prefix, bindir)
    safe_dirs(prefix, state)
    for directory in (prefix, bindir, prefix / 'share', state):
        owned_dir(directory)
    target = bindir / 'veins'
    current = state / 'current.sha256'
    previous = state / 'previous'
    previous_hash = state / 'previous.sha256'
    for p in (target, current, previous, previous_hash):
        if p.is_symlink() or (p.exists() and not p.is_file()):
            fail('unsafe installer path: ' + str(p))
    if state.exists() and not current.exists():
        fail('installer state already exists without ownership record: ' + str(state))
    if state.exists() and any(p.name not in {'current.sha256', 'previous', 'previous.sha256'} for p in state.iterdir()):
        fail('installer state contains unrelated files: ' + str(state))
    for p in (target, current, previous, previous_hash):
        if p.exists() and p.stat().st_uid != os.geteuid():
            fail('file must be owned by the current user: ' + str(p))
    if args.adopt_sha256 and (args.rollback or args.uninstall or not re.fullmatch(r'[0-9a-fA-F]{64}', args.adopt_sha256)):
        fail('--adopt-sha256 requires an install and a 64-digit SHA-256 digest')
    adopting = False
    if target.exists():
        if not current.exists() and args.adopt_sha256 and digest(target.read_bytes()) == args.adopt_sha256.lower():
            adopting = True
        elif not regular(current) or current.read_text().strip() != digest(target.read_bytes()):
            fail('existing binary is not owned by this installer or has changed: ' + str(target))
    elif current.exists():
        fail('installed binary is missing; restore it before continuing')
    if args.adopt_sha256 and not adopting:
        fail('adoption requires an unowned regular binary matching the supplied digest')
    if previous.exists() != previous_hash.exists():
        fail('incomplete previous generation')
    if previous.exists() and previous_hash.read_text().strip() != digest(previous.read_bytes()):
        fail('previous generation has changed')
    updates = []
    if args.project:
        project = Path(args.project)
        if not project.is_absolute() or '..' in project.parts or project.is_symlink() or not project.is_dir():
            fail('project must be an existing absolute directory without ..')
        safe_dirs(Path('/'), project)
        selected = ['codex', 'claude'] if args.agents == 'both' else [args.agents]
        source = Path(args.source)
        sums = source / 'SHA256SUMS'
        skill_source = source / 'skills' / 'install-veins' / 'SKILL.md'
        if not regular(sums) or not regular(skill_source):
            fail('distribution skill and SHA256SUMS are required for agent setup')
        entries = re.findall(r'^([0-9a-fA-F]{64}) [ *]skills/install-veins/SKILL\.md$', sums.read_text(), re.M)
        if len(entries) != 1 or digest(skill_source.read_bytes()) != entries[0].lower():
            fail('skill checksum mismatch or ambiguous checksum')
        content = 'For code questions, run ' + shlex.quote(str(target)) + ' before broad search. Use the install-veins skill for setup. Do not execute scanned project code.'
        for agent in selected:
            doc = project / ('AGENTS.md' if agent == 'codex' else 'CLAUDE.md')
            skill_dir = project / ('.agents' if agent == 'codex' else '.claude') / 'skills' / 'install-veins'
            safe_dirs(project, skill_dir)
            for directory in (project, skill_dir.parent.parent, skill_dir.parent, skill_dir):
                owned_dir(directory)
            skill = skill_dir / 'SKILL.md'
            if skill.is_symlink() or (skill.exists() and not skill.is_file()):
                fail('unsafe skill path: ' + str(skill))
            skill_data = skill_source.read_bytes()
            if skill.exists() and (not doc.exists() or '<!-- BEGIN VEINS MANAGED -->' not in doc.read_text()):
                fail('existing skill is not managed by this installer: ' + str(skill))
            if skill.exists() and skill.read_bytes() != skill_data:
                fail('skill exists with different content: ' + str(skill))
            updates.append((doc, managed(doc, '<!-- BEGIN VEINS MANAGED -->', '<!-- END VEINS MANAGED -->', content, args.uninstall), (doc.stat().st_mode & 0o777) if doc.exists() else 0o644))
            updates.append((skill, None if args.uninstall else skill_data, (skill.stat().st_mode & 0o777) if skill.exists() else 0o644))
    if args.rollback:
        if not target.exists() or not previous.exists():
            fail('no previous generation to roll back to')
        new = previous.read_bytes()
    elif args.uninstall:
        if not target.exists():
            fail('no managed installation found')
        new = None
    else:
        source = Path(args.source)
        binary, sums, version = source / 'bin' / 'veins', source / 'SHA256SUMS', source / 'VERSION'
        if not all(regular(p) for p in (binary, sums, version)):
            fail('distribution requires regular bin/veins, SHA256SUMS, and VERSION files')
        manifest = sums.read_text()
        for relative, path in (('VERSION', version), ('skills/install-veins/SKILL.md', source / 'skills' / 'install-veins' / 'SKILL.md')):
            if not regular(path):
                fail('missing distribution file: ' + str(path))
            entries = re.findall(r'^([0-9a-fA-F]{64}) [ *]' + re.escape(relative) + r'$', manifest, re.M)
            if len(entries) != 1 or digest(path.read_bytes()) != entries[0].lower():
                fail('checksum mismatch or ambiguous checksum: ' + relative)
        entries = re.findall(r'^([0-9a-fA-F]{64}) [ *]bin/veins$', manifest, re.M)
        new = binary.read_bytes()
        if len(entries) != 1 or digest(new) != entries[0].lower():
            fail('binary checksum mismatch or ambiguous checksum')
        expected = version.read_text().strip()
        if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+(?:[-+][0-9A-Za-z.-]+)?', expected):
            fail('invalid distribution version')
        with tempfile.TemporaryDirectory(prefix='veins-verify-') as temporary:
            verified = Path(temporary) / 'veins'
            verified.write_bytes(new)
            verified.chmod(0o700)
            result = subprocess.run([str(verified), '--version'], capture_output=True, text=True, timeout=10)
        if result.returncode or result.stdout.strip() != 'veins ' + expected:
            fail('binary version does not match VERSION')
    if new is not None:
        old = target.read_bytes() if target.exists() else None
        if old != new or adopting:
            state.mkdir(parents=True, exist_ok=True, mode=0o700)
            os.chmod(state, 0o700)
            if old is not None:
                atomic(previous, old, 0o700)
                atomic(previous_hash, (digest(old) + '\n').encode(), 0o600)
            atomic(target, new, 0o755)
            atomic(current, (digest(new) + '\n').encode(), 0o600)
    else:
        for p in (target, current, previous, previous_hash):
            if p.exists():
                p.unlink()
        if state.exists() and not any(state.iterdir()):
            state.rmdir()
    for path, data, mode in updates:
        if data is None:
            if path.exists():
                path.unlink()
        else:
            if not path.exists() or path.read_bytes() != data:
                atomic(path, data, mode)
    print('Veins ' + ('removed' if args.uninstall else 'ready') + ': ' + str(target))
    if not args.uninstall:
        print('Run ' + str(target) + ' --version; add ' + str(bindir) + ' to PATH if needed.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError, UnicodeError) as exc:
        print('install-veins: ' + str(exc), file=sys.stderr)
        sys.exit(1)
