<h1><img src="assets/atlas/veins.svg" width="100%" alt="Veins — follow a call through your code and see who depends on it."></h1>

**A local code graph for your coding agent, written in Blood.** Give your agent a checkout and a question. Veins follows definitions, callers, imports, and paths between functions. The answer comes back with files and lines you can open together.

[Install with your agent](#install-with-your-agent) · [Benchmarks](#benchmarks) · [Follow a bug](#one-client-three-failures) · [Language coverage](docs/languages.md)

> **Ask your agent**
>
> I’m about to change how this function handles an empty result. Use Veins to find a caller that depends on the old behavior. Show me the line I should read before I edit.

## Benchmarks

**24,070 measured calls. Four engines. Five repositories.** In the January rbench run, Veins 0.14.0 took **64 of 102 clear wins** across the four weighted measures. BloodGraph led the combined score on the **22 verbs all four engines ran**. A win counts one verb and one measure. A score also reflects the size of the differences and gives the most weight to answer quality.

[![Shared-verb score out of 100. BloodGraph 63.0, Veins 30.9, codebase-memory-mcp 13.7, and CodeGraph 9.0.](assets/atlas/scores.svg)](benchmarks/comparison.md)

| Engine | Verbs compared out of 46 | Clear wins | Score on its compared verbs | Score on the same 22 |
| --- | ---: | ---: | ---: | ---: |
| BloodGraph 0.1.0 | 22 | 28 | 63.0 | **63.0** |
| **Veins 0.14.0** | 38 | **64** | 45.5 | 30.9 |
| codebase-memory-mcp 0.12.1 | 38 | 8 | 21.1 | 13.7 |
| CodeGraph 1.6.7 | 25 | 2 | 9.8 | 9.0 |

### Who calls this function?

For a refactor, the caller an agent misses can matter more than the first answer it finds. On rbench’s caller questions, Veins had the highest measured answer quality, **0.970**, at **4.70 ms**. BloodGraph returned in **0.68 ms** and scored **0.686**. These are aggregates over the caller cases. The quality score weighs both missing and extra answers.

[![Caller lookup results. Veins 0.970 at 4.70 ms, codebase-memory-mcp 0.831 at 6.67 ms, CodeGraph 0.765 at 76.29 ms, and BloodGraph 0.686 at 0.68 ms.](assets/atlas/callers.svg)](benchmarks/rbench-014.json)

### What if I only need the definition?

We also asked five tools for the defining lines of five Python symbols on two Linux machines. Each tool had its index ready. Each timed lookup included launching its CLI and capturing its answer. All five tools returned the expected location on **all 250 launches** combined. Veins **0.15.0 preview** recorded medians of **1.16 ms** and **1.81 ms**. The public download below is 0.14.0.

[![Median prepared lookup time in milliseconds on machines A and B. Veins 1.16 and 1.81, BloodGraph 3.26 and 3.59, XERJ 4.79 and 4.63, CodeGraph 76.11 and 85.23, and codebase-memory-mcp 719.55 and 972.92.](assets/atlas/lookups.svg)](benchmarks/lookup-015.json)

The lookup pilot measures a small, warm, exact-name workload. The broader rbench run includes indexing, edits, caller queries, and other graph operations. [Read the methods, failures, and full results](benchmarks/comparison.md).

## One client, three failures

Imagine you maintain the Python worker that downloads shipping labels. Yesterday it made one request per label. Today it prepares each request, follows the carrier’s new endpoint, and reads large PDFs as streams. Three small changes in the same code review. Each sends you to a different part of Requests.

The incidents below are illustrative. We checked the source paths with Veins against [Requests 2.32.5](https://github.com/psf/requests/tree/b25c87d7cb8d6a18a37fa12442b5f883f9e41741).

### The label that only fails at work

<img src="assets/atlas/prepare.svg" width="100%" alt="The ordinary request path passes through merge settings before send. A direct send can skip that step.">

The first label downloads on the developer’s laptop. At the warehouse, the worker rejects the carrier’s certificate. The old client on the same machine still succeeds.

> **You** · Both clients use the same session. Use Veins to find where the working request picks up our CA bundle. Does the prepared request take that path?

Veins finds the production call to `merge_environment_settings` inside `Session.request`. That method reads `REQUESTS_CA_BUNDLE` when environment settings are trusted and verification uses its default. The refactor calls `Session.send` directly. Requests documents this exact gap and shows how to pass the merged settings alongside the prepared request. You have a change to review that preserves certificate verification. [Call site](https://github.com/psf/requests/blob/b25c87d7cb8d6a18a37fa12442b5f883f9e41741/src/requests/sessions.py#L575-L589) · [Prepared-request example](https://github.com/psf/requests/blob/b25c87d7cb8d6a18a37fa12442b5f883f9e41741/docs/user/advanced.rst#L188-L207)

### The successful upload with an empty manifest

<img src="assets/atlas/redirect.svg" width="100%" alt="A POST reaches a 302 redirect. Its next hop is a GET.">

The carrier moved its manifest endpoint. The worker sends the day’s shipments and logs a 200. The carrier portal shows yesterday’s manifest. Before anyone resends a batch of orders, the on-call engineer opens the redirect history.

> **You** · The first response was a 302. Follow the next request through the library. Which method and body did the carrier actually receive?

Veins traces the redirect handler to `rebuild_method`. With this POST and a 302, Requests changes the method to GET and clears the body. A 200 at the end of that chain can mean the client successfully *read* the destination. The source explains the client behavior. The carrier’s receipt for the original batch ID tells you whether it’s safe to resend. [Method change](https://github.com/psf/requests/blob/b25c87d7cb8d6a18a37fa12442b5f883f9e41741/src/requests/sessions.py#L333-L353) · [Body handling](https://github.com/psf/requests/blob/b25c87d7cb8d6a18a37fa12442b5f883f9e41741/src/requests/sessions.py#L219-L232)

### The worker that slows down after lunch

<img src="assets/atlas/release.svg" width="100%" alt="A streamed response reaches close and releases its connection. An early return branches off before cleanup.">

The worker checks a label’s first bytes before saving it. When a label already exists, the new fast path returns early. By the afternoon the carrier sees a steady stream of new connections.

> **You** · Follow cleanup on a partially read response. If we return after reading the header, who gives the connection back?

Veins finds `Response.__exit__` calling `Response.close` and flags other calls named `close` whose receivers it cannot identify. The source shows how closing an unread response releases the connection. The change to review is small enough to describe in one sentence. Put the early return inside the response’s context manager so every exit runs cleanup. [Cleanup path](https://github.com/psf/requests/blob/b25c87d7cb8d6a18a37fa12442b5f883f9e41741/src/requests/models.py#L1028-L1039) · [Streaming guidance](https://github.com/psf/requests/blob/b25c87d7cb8d6a18a37fa12442b5f883f9e41741/docs/user/advanced.rst#L322-L336)

## Install with your agent

The [Linux x86-64 release](https://github.com/SteveBenner/veins/releases/tag/v0.14.0) includes setup for **Claude Code** and **Codex**. Paste this into your agent in the project you want to explore.

```text
Install Veins v0.14.0 from https://github.com/SteveBenner/veins.
Read the setup skill at that tag. Check my platform, verify the release,
and ask before changing my project instructions. Then trace one real
call across two files in this checkout. Show me both ends.
```

[Setup skill](skills/install-veins/SKILL.md) · [Manual download](https://github.com/SteveBenner/veins/releases/download/v0.14.0/veins-0.14.0-linux-x86_64.tar.gz) · [Checksums](https://github.com/SteveBenner/veins/releases/download/v0.14.0/veins-0.14.0-linux-x86_64.tar.gz.sha256) · [Build from source](docs/build.md)

## What your agent can see

Veins builds the graph locally and checks for changes on subsequent questions. On its own v0.14.0 source it counted **293 file nodes, 15,535 other symbols, 481,640 directed edges, and 10,567 distinct caller–target pairs**. Eleven large parser files exceeded the indexing limit. Agents can ask which files were skipped, which links are ambiguous, and which reference still needs a human to read it. [Recorded graph counts](benchmarks/veins-0.14.0.md) · [Graph semantics](docs/graph.md)

The graph can contain source snippets. Your coding agent’s provider settings govern what it sends when it reads an answer. [Agent guide](docs/agents.md) · [Local storage and watcher](docs/storage.md) · [Language coverage](docs/languages.md)

[MIT license](LICENSE) · [Third-party notices](THIRD-PARTY.md) · [Contribute](CONTRIBUTING.md)
