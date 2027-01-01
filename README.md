![Veins • a thread of light through a branching glass graph](assets/veins.png)

# Veins

**What breaks if I change this function?**

Start at a definition. Follow its callers across files. Give your coding agent just enough source to check the answer.

```sh
veins open_session
veins impact open_session
veins pack open_session --tokens 600
```

Veins builds a local graph on the first question and checks for edits on each new one. Run it from your checkout. The same CLI works in a terminal, Codex, and Claude Code.

**[Install Veins](INSTALL.md)** · [Connect an agent](docs/agents.md) · [Read the graph](docs/graph.md) · [Benchmarks](docs/benchmarks.md)

## Try it on Veins

```sh
veins status main.blood
veins ask find open_session -- impact open_session -- pack open_session --tokens 600
```

If two definitions share a name, pick the file and line Veins prints. When a call is ambiguous, read the candidate source. Before removing code on the strength of a quiet graph, check [what the parser saw](docs/coverage.md).

## For agents

Start with the [installation skill](skills/install-veins/SKILL.md). Follow [the setup guide](docs/agents.md) through a real lookup in the target repository. Use the [CLI contract](specs/cli.yml) for command behavior, evidence, and exit codes.

[Commands](docs/commands.md) · [Languages](docs/languages.md) · [Storage and freshness](docs/storage.md) · [Source build](docs/build.md) · [License](LICENSE)
