# Veins reading its own source

On January 1, 2027, the [Linux x86-64 release](https://github.com/SteveBenner/veins/releases/tag/v0.14.0) read [this exact tree](https://github.com/SteveBenner/veins/tree/e19733daddbf03ddc4adb27139a5d89390bf4775) in an offline environment with a fresh cache and watching disabled. Its Git tree ID was `f97c1c803b4140f13391de330167c3958ef08a31`. The input includes the vendored grammars. The README and illustrations added after that tag are outside the measurement.

## Reproduce the run

Install the [release binary](../INSTALL.md), then run the following in Bash from a new working directory. The temporary cache contains source-derived data. Keep it private and discard it when finished.

```sh
git clone --depth 1 --branch v0.14.0 https://github.com/SteveBenner/veins.git veins-example
cd veins-example
git rev-parse HEAD
veins --version
export VEINS_HOME="$(mktemp -d)"
export VEINS_WATCH=0
unset VEINS_WITHIN_MS
veins ask find open_session -- impact open_session -- pack open_session --tokens 600
veins size --graph
veins trace cmd_find open_session
veins status main.blood
```

Check that the commit is `e19733daddbf03ddc4adb27139a5d89390bf4775` and the program reports `veins 0.14.0`. Running against a different revision or editing the checkout changes the counts.

## Observed graph

| Measure | Count |
| --- | ---: |
| Lines of indexed input | 657,427 |
| File nodes | 293 |
| Other symbols | 15,535 |
| All nodes | 15,828 |
| Directed edges | 481,640 |
| Call edges | 285,463 |
| Construct edges | 711 |
| Import edges | 199 |
| Inheritance edges | 0 |
| Type-use edges | 8,128 |
| Value-use edges | 187,103 |
| Mention edges | 36 |
| Unique directed call pairs | 10,567 |
| Ambiguous candidate edges | 15 |
| Loose references | 247,377 |

A file node records a path even when its contents cannot be indexed. Eleven files exceeded 4 MB, one image had no parser, and one lockfile was excluded. Call edges count sites. Unique pairs collapse repeated calls from the same caller to the same target. Both include ambiguous candidates. Loose references have no resolved destination. [How to read the graph](../docs/graph.md)

## Check a result by hand

The [definition](https://github.com/SteveBenner/veins/blob/e19733daddbf03ddc4adb27139a5d89390bf4775/state/refresh.blood#L347-L353) has 20 direct callers at 21 sites. Compare [line 671](https://github.com/SteveBenner/veins/blob/e19733daddbf03ddc4adb27139a5d89390bf4775/surface/search.blood#L671) with [line 680](https://github.com/SteveBenner/veins/blob/e19733daddbf03ddc4adb27139a5d89390bf4775/surface/search.blood#L680). Both are inside the same function. The impact query found another two symbols beyond the direct callers, for 22 symbols in 21 files.

The pack reported 542 estimated tokens against a budget of 600, omitting 18 callers and some other evidence. Its [byte-based estimate](https://github.com/SteveBenner/veins/blob/e19733daddbf03ddc4adb27139a5d89390bf4775/surface/pack.blood#L13) does not measure a specific model’s billed tokens.

This is a single structural observation. No competitor, latency, or accuracy was measured in this run. See the [comparison protocol](../docs/benchmarks.md) for the evidence a performance claim would need.
