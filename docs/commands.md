# A change from discovery to review

Suppose you want to change how a checkout opens. First see which paths need review.

```sh
veins outline state/refresh.blood
veins find open_session
veins impact open_session
veins pack open_session --tokens 600
```

A definition with the right spelling may belong to another type. Use the exact `FILE:LINE` selector shown for a collision. If two choices start on the same line, inspect the file directly. Keep the path quoted when it contains spaces. An invalid location returns no source.

## Several questions about one edit

```sh
veins ask find open_session -- impact open_session -- trace main open_session -- pack open_session --tokens 600
veins changes
```

Separate up to 64 questions with `--`. Each section reports its own exit status. The command returns the highest status and prints repeated source lines from the same file once. `search --first` uses path and line order. Ordinary search ranks every hit. The first result can differ.

Copy the 16-character ID after `checkpoint`. After saving, run `veins changes --since ID --limit 25`. A save that redirects one call can show a lost caller and an added caller even when the number of calls stays the same. The comparison covers symbol signatures, callers, imports, unresolved references, and changes in certainty. Moving a site to another line updates the evidence. Only the checkout where you captured the ID can use it. Veins keeps up to eight snapshots per checkout. An unknown, expired, or damaged ID requires a new capture. Checkpoints can contain private paths and names. They are saved only on request and expire when evicted or when the store is removed.

## Command map

- `veins find NAME ...` — definition, signature, callers, and callees
- `veins ask find NAME -- impact NAME -- trace A B -- pack NAME` — up to 64 questions on the same checkout snapshot
- `veins changes [--since ID | A B]` — changes to callers, imports, and certainty since a saved graph, or between two checkpoints or checkouts
- `veins outline FILE` — the symbols of a file with line numbers
- `veins links [FOLDER or FILE]` — which files call or import which others, strongest first; `--groups` shows the parts of the checkout
- `veins query KIND [FIELD=VALUE ...]` — symbols or edges that fit every condition; `veins query --schema` lists kinds and fields
- `veins context TASK` — code files and symbols that share words with a task
- `veins cycles [FOLDER]` — files that import each other in a circle
- `veins hot` — the functions with the most distinct callers
- `veins search TEXT` — text in code and documents, with the enclosing function or section
- `veins impact [NAME]` — what reaches NAME; without NAME, what reaches the symbols you changed since HEAD
- `veins tests [FILE or NAME]` — test files that reach it; without a name, those that reach what you changed since HEAD
- `veins trace A B` — how A reaches B through calls
- `veins resolve FILE LINE COLUMN` — ask the trusted local TypeScript compiler about an uncertain target
- `veins pack NAME or pack FILE:LINE` — source and adjacent signatures for one definition
- `veins status [FILE] [--deep]` — check source coverage, graph freshness, and skipped files
- `veins size` — bytes and lines by folder and file type, and the size of the veins store; `--clean CHECKOUT` deletes one store
- `veins repos` — the checkouts that have a veins store
- `veins clash` — functions that two or more worktrees changed, and changes in one that break callers in another
- `veins dedupe` — the same function in several places, even when names or layout differ
- `veins break` — calls to missing members, wrong argument counts, imports of missing files, and code that nothing calls
- `veins drift` — documents that name missing code, copied modules that fell behind, and functions that changed on main
- `veins forgot` — files that usually change together with the ones you changed
- `veins risk [--commits]` — files that change most often; advice only
- `veins reads [WHAT]` — code that reads files or data
- `veins writes [WHAT]` — code that writes files or data
- `veins sends [WHAT]` — code that sends requests
- `veins deletes [WHAT]` — code that deletes files or data
- `veins spawns [WHAT]` — code that starts programs
- `veins raises [WHAT]` — code that raises errors

`reads`, `writes`, `sends`, `deletes`, `spawns`, and `raises` group equal operands. Add `--places` to name every place.

Use `veins help VERB` for command-specific options. Use [coverage](coverage.md) when a result looks unexpectedly small.

## Exit status

| Status | Meaning |
|---|---|
| 0 | answered |
| 1 | nothing found |
| 2 | wrong usage |
| 3 | something that was needed could not be read or written |
