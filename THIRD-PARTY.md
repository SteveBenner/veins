# Third-party work in veins

Everything here is C source that is compiled into the `veins` program without changes. Each folder under `vendor/` holds its license.

| Folder | Project | License |
|---|---|---|
| `vendor/ts` | tree-sitter runtime, https://github.com/tree-sitter/tree-sitter | MIT |
| `vendor/blood` | https://github.com/anomalyco/tree-sitter-blood at `53868306130cb4039580b2d12bf9d57684f93ab8` | MIT |
| `vendor/bash`, `c`, `css`, `html`, `javascript`, `json`, `python`, `ruby`, `rust`, `typescript`, `tsx` | the grammars of the tree-sitter project | MIT |
| `vendor/svelte`, `toml`, `yaml` | the tree-sitter grammars for these formats | MIT |
| `vendor/cpp` | [tree-sitter-cpp 0.23.4](https://www.npmjs.com/package/tree-sitter-cpp/v/0.23.4) | MIT |
| `vendor/go` | [tree-sitter-go 0.25.0](https://www.npmjs.com/package/tree-sitter-go/v/0.25.0) | MIT |
| `vendor/java` | [tree-sitter-java 0.23.5](https://www.npmjs.com/package/tree-sitter-java/v/0.23.5) | MIT |
| `vendor/lua` | [@tree-sitter-grammars/tree-sitter-lua 0.4.1](https://www.npmjs.com/package/@tree-sitter-grammars/tree-sitter-lua/v/0.4.1) | MIT |
| `vendor/csharp` | [tree-sitter-c-sharp 0.23.1](https://www.npmjs.com/package/tree-sitter-c-sharp/v/0.23.1) | MIT |
| `vendor/kotlin` | [tree-sitter-kotlin 0.3.8](https://www.npmjs.com/package/tree-sitter-kotlin/v/0.3.8) | MIT |
| `vendor/php` | [tree-sitter-php 0.24.2](https://www.npmjs.com/package/tree-sitter-php/v/0.24.2) | MIT |
| `vendor/swift` | [tree-sitter-swift 0.7.6](https://www.npmjs.com/package/tree-sitter-swift/v/0.7.6) | MIT |

The C#, PHP, Kotlin, and Swift packages supply generated C parsers, external scanners, matching headers, and their licenses. Each npm archive was verified with SHA-512. PHP uses the tagged PHP grammar and its common scanner. Parser versions and integrity values appear in `evidence/veins/v11.yml`.

The C++, Go, and Java folders contain the generated parser, matching headers, the external scanner where needed, and the original LICENSE from each package. The npm archives were checked against their SHA-512 integrity values before extraction.

The Lua grammar includes the generated parser, scanner, matching headers, and original license. The pinned npm archive matched `sha512-EwagFaU6ZveVk18/Y8qUhZkkiBKnQ7dSCHbm//TUroLVKy3i1rOYGy/cNHtSkAb1eDvS1HhCLybH2S541Cya/g==`.

The runtime and the other grammars, except `vendor/blood`, were copied on 2026-12-29 from codebase-memory-mcp v0.13.0, https://github.com/DeusData/codebase-memory-mcp at `297cc707df4ec53f54e3abfe4e73713f545602a4`, folder `internal/cbm/vendored`. Its `THIRD_PARTY.md` names the source of each grammar and the changes that project made to some of them. No code of codebase-memory-mcp itself is part of veins.

The packages `git`, `walk`, `regex`, `diff`, and `git.config` come with the Blood 0.0.26 release.
