# What the graph can tell you

A parser finds definitions and references in each file. The linker follows scopes and imports to connect references to declarations. The result is a directed graph. A word can occur in a comment, a declaration, and a call, with three very different implications for a proposed edit.

Try this in the source checkout.

```sh
veins find open_session
veins trace main open_session
veins impact open_session
veins size --graph
```

A trace is a possible route through the indexed code. A result can miss dynamic dispatch, generated code, calls made by other programs, and unparsed input. Keep a link's path, source line, and certainty together. When the caller has a different receiver than the definition you selected, inspect its declaration before changing it.

## Reading the graph

`veins size` reports the size of the checkout and its cache. Add `--graph` to count the live graph, including recent edits. Each indexed file has a node. Its functions, classes, and other symbols have their own nodes. Each directed call pair counts once even when the caller calls the same target on several lines. Both call counts include ambiguous candidates. A loose reference has no resolved target and counts separately. Counting pairs needs space proportional to the number of distinct pairs. Ordinary `size` skips that scan. Run `--clean` separately.

A TypeScript import can answer two questions. Which module did the author name? Which file declares the imported symbol? Veins keeps one import edge for each ordered pair of files, with the first location, and keeps declaration edges through re-exports. `links` counts both kinds of import evidence. The graph totals list imports ending at file nodes separately.

## Checking a TypeScript call

```sh
VEINS_TS_NODE=/absolute/path/to/node VEINS_TYPESCRIPT=/absolute/path/to/typescript/lib/typescript.js \
  veins resolve src/harness/fourslashImpl.ts 202 30
```

Use a trusted Node installation with the permission model and a trusted TypeScript compiler API file. Replace the example with the file, line, and column of an uncertain callee. Both coordinates start at one. The column counts UTF-16 units. `--refresh` skips the last cached result. Only `resolve` starts Node.

The compiler receives a private snapshot of at most 256 indexed files and 8 MiB of source. For larger projects, Veins selects import paths toward matching declarations, up to five hops. It can fall back to just the selected file. The compiler reads that snapshot through an in-memory host, with selected local options, no library files, no emit, and no project plugins. It has five seconds. The answer names the declaration and the context used. The evidence is partial. A mismatch, an ambiguous declaration, or an unavailable compiler leaves the ordinary graph answer in place. No graph edge is promoted by this command.


## Why a call count can change

A file, a definition, a reference site, and a caller–callee pair answer different questions. One caller can invoke the same function ten times. Resolving an additional ambiguous candidate can expand the pair count without adding any call sites. Compare same-file and cross-file links separately, count false positives and misses independently, and keep unresolved references visible. See [the measurement protocol](benchmarks.md).
