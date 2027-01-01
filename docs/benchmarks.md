# Benchmark evidence

No independently reproducible comparative result for this release is published here yet. The benchmark material described below is a methodology record, not a ranking or a claim about this release's speed or accuracy. A result remains pending until its inputs, program versions, raw samples, and scoring are available for independent review.

## What the benchmark measures

The `code-graphs` plugin for rbench compares codebase-memory-mcp, codegraph, and Veins on questions about source repositories. Its manifest identifies plugin version 1.2.0 and requires rbench 0.39.0 or later. It declares time, CPU, memory, output, tokens, quality, and an additional stored-size measure. A declaration does not establish that every measure was captured in a particular run. Stored size is calculated from file sizes under the configured state paths, expressed in MiB; it is not peak memory or allocated filesystem blocks.

The manifest's public profile selects rust-analyzer at commit `28ea28964d5e8630bceedf6edb1bc86b325add4a` and Rails at commit `3f290b759c8e2ffe7c257951b1255740751355e4`, with one warmup, five samples, and up to nine cases per verb. The full profile also includes TypeScript at commit `050880ce59e30b356b686bd3144efe24f875ebc8` and other subjects. A profile describes intended settings, not proof that every case ran or completed. The corpus contains 1,592 case records across 46 verb identifiers, including cases outside the public profile; 1,472 records contain a `truth` field. These are corpus counts, not sample counts or correctness results.

The interface differs by program: the manifest configures a persistent MCP session for codebase-memory-mcp, and a fresh CLI process per question for codegraph and Veins. Cold indexing, refresh, and post-edit questions therefore do not have identical boundaries. The plugin documentation pairs refresh with the subsequent callers question; both must be considered when comparing total post-edit work. The server mode of codegraph and memory held by an idle server are outside the documented comparison. A comparison must identify the actual binary versions, process boundaries, warm or cold state, timeout, hardware, cache conditions, and completed samples.

## Quality and uncertainty

For set-scored actions, the runner normalizes the returned answer and truth to sets. It excludes optional truth items from the submitted set, then computes precision, recall, and their harmonic mean F1. Both sets empty score 1; a zero precision-plus-recall sum scores 0. The worker parses each program's output into a common representation, so parser omissions and normalization choices can change scores independently of the underlying program. For effect actions, the plugin's custom scorer reports the fraction of known plain-call locations found; extra files are noted but are not penalized. Those scores are not ordinary F1 and should not be compared as if they were.

The plugin describes its references as compiler or parser derived for some code-graph questions and independently constructed searches or history counts for others. Its case builder consumes pre-existing source material; the reviewed plugin alone does not establish that all upstream truth-generation inputs are available or independently reproducible. Static references also have limits: dynamic dispatch and unknown receivers can have multiple plausible targets, and case-specific filtering can exclude results outside the reference's coverage. Some actions have no quality reference and are cost-only. A fast answer without a quality score is not evidence that it is correct.

## Publication gate

A publishable run should include the exact runner and plugin revisions and hashes, all subject revisions and acquisition instructions, case and truth data with provenance, program binaries and versions, configuration, host and isolation details, raw per-sample outputs and exit statuses, exclusions and failures, and reproducible aggregation instructions. Review the output adapters against actual answers, including ambiguous names and truncated output. State which measures include startup, indexing, refresh, and parsing. Report timeouts and missing cells instead of treating them as zero or dropping them. Publish only data and source for which redistribution is authorized, and identify any unavailable inputs and their effect on reproducibility.

Until that evidence accompanies a run, no winner, performance ratio, coverage rate, or cross-version conclusion is asserted here.
