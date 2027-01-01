# Install Veins 0.14.0

Use a trusted Linux x86-64 distribution. The installer needs Bash, Python 3.9 or newer, and a writable personal prefix. A source checkout needs a build first. See [the source instructions](docs/build.md).

## Verify and install

Compare the archive digest against a trusted copy of the adjacent checksum before extraction. Checksums inside the same download can detect damage. The person supplying the download also controls them.

```sh
sha256sum -c veins-0.14.0-linux-x86_64.tar.gz.sha256
tar -xzf veins-0.14.0-linux-x86_64.tar.gz
cd veins-0.14.0-linux-x86_64
sha256sum -c SHA256SUMS
./install.sh
export PATH="$HOME/.local/bin:$PATH"
veins --version
```

Expect `veins 0.14.0`. If a new shell cannot find the command, add the PATH line to your shell's startup file. `type -a veins` shows whether another copy takes precedence.

## Add project guidance

Run from the extracted directory, with a trusted absolute project path. Choose `codex`, `claude`, or `both`. Review the resulting local changes before sharing them. Managed instructions reference a machine-specific binary path.

```sh
./install.sh --agents both --project /absolute/project/path
```

Start a fresh session in that checkout. Follow [the agent guide](docs/agents.md) to verify an actual tool call.

## Upgrade and remove

Run the new installer with the same prefix. An unchanged installation preserves the rollback copy. To manage a known pre-installer binary, verify its provenance, then pass `--adopt-sha256` with its exact trusted digest. Otherwise choose a different prefix. A modified binary or a conflicting skill stops installation.

```sh
./install.sh --prefix "$HOME/.local" --rollback
./install.sh --prefix "$HOME/.local" --uninstall --agents both --project /absolute/project/path
```

Rollback swaps the last two binaries. Uninstall removes the owned binary, previous copy, and ownership hashes. Include the original project options to remove the matching skill and managed instruction block. Keep the distribution for recovery. If a write was interrupted, compare the installed hash with the current and previous ownership records under `PREFIX/share/veins-installer`. Preserve edited files and use a new prefix if ownership cannot be established.

The installer leaves the graph cache in place. Check [local storage](docs/storage.md) before discarding saved comparisons. The optional watcher expires on its own.
