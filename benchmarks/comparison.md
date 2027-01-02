# Two measurements of Veins

## The rbench code-graphs run

Run `pr_mydlnqjpc8a38339` used rbench 0.47.0 and code-graphs 1.5.0. It finished on January 2, 2027 at 00:26 UTC. The Full profile in Smart mode evaluated 1,592 cases across 46 verbs on five repositories, including TypeScript, Rails, and rust-analyzer. The report records 24,070 measured calls, four requested samples per case after one warm-up, slow-program retries, six concurrent lanes, and seed 875404318. The Linux host had a 16-core Ryzen AI Max+ 395. Load averaged 23.32 before the run and 7.9 afterward. Scheduling and machine load affect timings.

| Program | Version | Calls | Failed | Verbs compared | Overall score | Same 22 verbs |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BloodGraph | 0.1.0 | 5,615 | 0 | 22 | 63.0 | 63.0 |
| Veins | 0.14.0 | 6,379 | 0 | 38 | 45.5 | 30.9 |
| codebase-memory-mcp | 0.12.1 | 6,295 | 0 | 38 | 21.1 | 13.7 |
| CodeGraph | 1.6.7 | 5,781 | 991 | 25 | 9.8 | 9.0 |

The report weights answer quality 5, wall time 3, estimated output tokens 2, and peak memory 1. It combines each engine’s share of the best measured value for a verb, then takes a geometric mean over the verbs compared. The shared score restricts that calculation to the same 22 verbs. Output tokens are estimated as bytes divided by four. The runner did not measure model tokens or an agent completing a task.

A clear win counts a verb and a measure where the report’s 95% interval for the lead excludes a tie and enough measurements exist. A clearly poorer answer disqualifies a program from a speed win. The report warns that some wins can occur by chance across 127 comparisons. Counts of wins and weighted scores answer different questions.

| Program | Quality wins | Time wins | Output-token wins | Memory wins | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Veins | 11 | 20 | 9 | 24 | 64 |
| BloodGraph | 0 | 11 | 9 | 8 | 28 |
| codebase-memory-mcp | 1 | 2 | 5 | 0 | 8 |
| CodeGraph | 0 | 0 | 2 | 0 | 2 |

**Check the caller chart.** Open the [rbench data](rbench-014.json) and find the row named `Callers`. Read each engine’s `quality.mid` and `time.mid`. Here, quality measures overlap with the reference caller set. Time is the geometric mean of case medians, in milliseconds. BloodGraph had the lowest observed wall time. In the quality-qualified time comparison, rbench compared Veins with codebase-memory-mcp. The chart shows all four observed values.

The data file includes numerical aggregates for every verb, intervals where supplied, failure counts, binary digests, the report identifier, and checksums for the source results and PDF. The overall and shared scores come from report page 1. The clear-win counts were also recomputed from the result rows. These extracts support checking the charts. Repeating the full run requires the original corpus, truth sets, tool adapters, and runner. Two of the five source repositories are private.

## Five-tool Python lookup pilot

This separate pilot compared **Veins 0.15.0 preview**, **BloodGraph 0.1.0**, **codebase-memory-mcp 0.12.1**, **CodeGraph 1.6.7**, and **XERJ v1.0.0-rc.108**. The two Linux machines each used the same five Python 3.14.4 standard-library files and five symbols. The [sample data](lookup-015.json) includes the source-file digests, expected locations, setup times, individual elapsed times, and hit counts.

| Median prepared lookup, ms | Machine A | Machine B |
| --- | ---: | ---: |
| Veins | 1.16 | 1.81 |
| BloodGraph | 3.26 | 3.59 |
| XERJ | 4.79 | 4.63 |
| CodeGraph | 76.11 | 85.23 |
| codebase-memory-mcp | 719.55 | 972.92 |

Each tool prepared its own local state, and XERJ started its service, before timed queries began. Starting order rotated. The timed interval included the CLI launch, native lookup, and output capture. For each machine and engine, pool the five nanosecond observations for each of five symbols, sort those 25 observations, and divide the 13th value by 1,000,000. Each of the 250 responses included the expected file and line. A hit permits extra matches. Output length, adapter behavior, and process startup contribute to the time.

This pilot answers how quickly each installed CLI retrieved a known definition on these fixtures. The rbench caller questions ask for sets of relationships across larger repositories. The two charts use different versions of Veins, interfaces, and workloads.

[Return to the README](../README.md#benchmarks)
