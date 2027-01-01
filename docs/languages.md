# Language coverage

## What it reads

- **Calls resolved with types:** Rust, TypeScript, Ruby, and Blood.
- **Also parsed:** JavaScript, TSX, Svelte, Python, Starlark, Bash, Lua, C, C++, Go, Java, C#, PHP, Kotlin, Swift, CSS, HTML, YAML, TOML, and JSON.
- **Documents:** Markdown, plain text, docx, pptx, xlsx, PDF, and Jupyter notebooks.

Agent session logs in `.tellem/` and `.specstory/` are not part of the graph; `veins search TEXT --in .specstory` reads them.

A link that is not proven is marked `(inferred)` or `(ambiguous, N candidates)`. A file that could not be read is named with the reason; it is never left out in silence.

### C#, PHP, Kotlin, and Swift

| Language | Files | Example from an upstream checkout |
|---|---|---|
| C# | `.cs`, `.csx` | Dapper · `veins find SqlMapper.GetColumnHash` |
| PHP | `.php`, `.phtml`, `.php8` | Monolog · `veins find Logger.addRecord` |
| Kotlin | `.kt`, `.kts` | kotlinx.coroutines · `veins find JobSupport.joinInternal` |
| Swift | `.swift` | swift-argument-parser · `veins find CommandParser.parseCurrent` |

Use `veins outline FILE` to see the enclosing namespace or type, `veins find NAME` to see call sites, and `veins impact NAME` to follow callers. When several languages use the same name, qualify it with its owner. The first query after upgrading refreshes the file inventory automatically.

The bundled parsers read source without loading the project. PHP requires opening tags. C# includes named types, properties, and local functions. Kotlin includes classes, objects, companion objects, and named functions. Swift can join an extension to a unique top-level type in the same file and recognize a simple local initialized directly from a named constructor.

Calls in these four languages are inferred from syntax. Overloads, dynamic dispatch, partial classes in separate files, and extensions across modules can leave ambiguous or unresolved targets. The index does not evaluate project files, run scanned code, or ask a package manager to locate dependencies.

### Lua

Try `veins outline lua/telescope/init.lua`, `veins find telescope.setup`, and `veins links`. A function stored on a table belongs to that table. For a literal `require("a.b")`, Veins looks for `a/b.lua` and `a/b/init.lua` under the checkout root and its `lua/` directory. A unique match creates one file edge per importing file. If the module returns a named table, Veins also links to that table and can follow calls through a local alias or directly through `require("a.b").run()`.

Computed names, conflicting paths, and external packages stay unresolved. The lookup uses checkout files only. It never runs a module or reads Lua's runtime search path.

### TypeScript callers

Calls inside a named callback or an object method appear under that function in `veins find`. A name used only inside a callback stays local. For example, an unrelated object with a property of the same name contributes no evidence about that callback. A call in a variable initializer belongs to the surrounding function or the file.

### Starlark and Bazel

Run `veins outline BUILD.bazel` for rules with literal names, `veins find NAME` for definitions and callers, and `veins links` for local loads. Veins recognizes `.bzl`, `.bazel`, `.star`, `.sky`, `BUILD`, and `WORKSPACE`. It reads the Python-compatible syntax and keeps Starlark symbols separate from Python. A static `load` can point to both its source file and the imported symbol, including a renamed binding. Labels beginning with `//` use the checkout root. Labels beginning with `:` use the nearest package with a BUILD file, falling back to the source directory for standalone scripts. External repositories and dynamically generated names stay unresolved.

### Python, Bash, and Blood

- **Python** follows parenthesized functions and methods. For example, `((repo).checkout)(branch)` contributes a call to the method.
- **Bash** recognizes a literal function name in `trap -- 'cleanup' EXIT`. Calls through `command` and `builtin` bypass a same-named function. An expanded trap string can still hide a call.
- **Blood** exposes the package in `veins outline package.blood` and `veins find NAME`. Dependency names inside the manifest stay separate. Namespace members and cross-file callers remain searchable.

### Go, Java, and C++

Run the same commands you use with other source languages. For example, in a Go checkout, use `veins outline decode.go` and `veins find Decoder.Decode`. A Java method can be found as `JsonParser.parseString`, and a C++ definition as `leveldb.Status.ToString`.

- **Go** reads `.go` files. Methods include the receiver type, including pointers and receivers declared in a different file. Veins limits unqualified call candidates to files in the same directory. A package-qualified call can link to a unique exported function when the import path matches a checked-out directory. Package matches are inferred. Veins does not run the Go build system.
- **Java** reads `.java` files, including nested types, records, methods, constructors, and fields. Explicit class imports use matching local paths. Overloads with the same arity can remain ambiguous. Wildcard and static imports are outside this resolver.
- **C++** reads `.cc`, `.cpp`, `.cxx`, `.c++`, `.hh`, `.hpp`, `.hxx`, `.h++`, `.ipp`, `.tpp`, `.cppm`, and `.ixx`. It tracks namespaces, member definitions, calls, and quoted includes. Plain `.h` stays with C. Macros, template specializations, and compiler include paths can affect results.

The first lookup after upgrading refreshes the file list to pick up previously skipped extensions. Parsing runs locally with the included grammars.
