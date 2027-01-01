# Operating Veins locally

## How it stays current

- **The first question checks the full tree.** Veins records file sizes, times, inodes, and content IDs. For a table of at least 1 MiB on local Linux storage, it starts a copy of itself to watch the checkout. Small checkouts keep the parallel scan.
- **Later questions check the affected folders.** Each command sends a fresh request through the same inotify queue as the file changes. The watcher first validates the saved tree with the watches in place. The command rechecks every file in the reported folders, plus Git state and ignore rules. Folders with hard links and tracked files outside the walk stay on the list. A layout change, a lost watch, an overflow, more than 64 affected folders, or a missing reply sends the command back to a full scan.
- **The watcher is temporary.** It exits after 60 seconds without requests or five minutes total. Its lock and request files live in the private graph cache. It opens no network port. Startup overlaps later commands, which may still run full checks until it is ready.
- **Use `VEINS_WATCH=0 veins find NAME` for a full scan.** Leave `VEINS_WITHIN_MS` unset. This is useful for writers that change files through shared memory mappings or for changing mount layouts, which Linux inotify can miss. Automatic watching is limited to ext2/3/4, XFS, Btrfs, F2FS, and tmpfs. Set `VEINS_WATCH=0` in your environment to keep every invocation independent. An existing helper will expire on its own.
- **A change costs what changed.** While linking, veins records what each file looked up, also what it did not find. After an edit it relinks the changed files and the files whose lookups the change meets, and keeps the result as a small layer over the unchanged graph. The answer is the one a full link gives. Where that cannot be proven, veins links in full: when a Rust file is added, removed, or moved, when a package file changes, or when the change reaches more than 5% of the files.
- **Search reads only what can match.** An index of three-byte sequences names the files that can contain the text, and every hit is checked against the file as it is now.
- **`VEINS_WITHIN_MS=N`** skips the check when another check finished less than N milliseconds ago. An answer can then miss an edit that is younger than that. Without it, every question checks.

Set `VEINS_PROFILE=1` for edit diagnostics on stderr. The report gives the number of files and linking rounds, plus the reason for any full rebuild. When all link inputs match, Veins can update byte offsets and body fingerprints using the previous links. It still checks source freshness.

## Where it keeps its data

In `$VEINS_HOME`, else `$XDG_CACHE_HOME/veins`, else `~/.cache/veins`: for each checkout a graph, the table of its files, a layer for recent edits, and a text index. Veins also caches file links, approximate-name candidates, and facts-folder summaries. Missing or damaged summaries fall back to enumeration. Cleaning enumerates facts directly. Private graph checkpoints and the most recent compiler result live alongside the graph. Removing the cache loses saved checkpoint history. Veins rebuilds its indexes on demand. `veins size` shows how large it is, and `veins size --clean` deletes what no existing checkout uses. Where that folder cannot be written, as in some sandboxes, veins still answers but reads all files for every question. A file content is parsed once, whichever repository or worktree it is in.

## Shared checkouts

Choose a cache directory only your account can read. Indexes may contain snippets, paths, and symbol names. Use a separate writable `VEINS_HOME` for isolated jobs. For an independent check after a branch switch or unusual editor write, run `veins status`, then repeat the question with the watch helper disabled and the reuse window unset. Inspect unreadable paths before relying on new results.
