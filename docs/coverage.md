# Can I rely on an empty answer?

In a checkout, run `veins status` to check the tree and see how many files contributed symbols. Use `veins status main.blood` to check one file. For a whole-project parser review, run `veins status --deep`. The deeper check reads cached parser information for each code file and notebook. It can do considerably more I/O.

| Signal | How to use it |
|---|---|
| Syntax recovery | Read the affected source at the call site. Recovery can preserve a declaration while losing a link. |
| Missing parser facts | Treat parser coverage as unknown for those paths. |
| Skipped path | Check the language, file size, ignore rules, and checkout root. A path outside the graph can also be absent on disk. |
| Unreadable path | Restore legitimate read access and repeat the command. Preserve the exit code. |
| Text extraction | Use text search. The file contributes text without a code parser. |
| No linked callers | Search the spelling, check alternate entry points, and inspect references in other checkouts. |

The short summary caps its path examples. Use a specific path to investigate a file outside the sample. A graph with zero parse errors can still miss dynamic calls. [Graph semantics](graph.md) covers candidate links and compiler evidence.
