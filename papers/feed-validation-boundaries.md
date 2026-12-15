# What can 33 passing market-feed tests establish?

Eshaan Kumar · Systems validation note · 15 December 2026

## Finding

In an archived market-data integration run, all 33 local scenarios passed. Two public connectivity checks also ended with successful process exit codes. Neither received a single market update. The logs distinguish a clean shutdown from a successful data connection.

## Evidence and recount

The source is a Linux validation log dated 11 November 2026. This note counts scenarios rather than individual messages. Each local scenario specifies an expected response to a controlled input. The two public checks are separate observations, outside the local pass count.

| Evidence | Count | What the record supports |
|---|---:|---|
| Automated tests | 19 passed | The recorded library, configuration, graph and allocation checks passed |
| Local integration | 9 + 12 + 12 = 33 passed | Three input profiles met their specified local expectations |
| Certificate rejection | 1 passed | The tested client rejected an untrusted certificate |
| Public connectivity | 0 of 2 received data | Neither check established a live stream |

The automated total sums four nonempty groups of 12, 4, 1 and 2 tests. It excludes empty test targets. The negative certificate test is counted separately.

## Two meanings of silence

Of 33 local scenarios, 21 produced no downstream command, nine produced one and three produced three. The count of scenarios with no command was therefore **63.6%**. This reflects the design of the suite. For example, a wrong instrument and a stale input were supposed to suppress action. The absence of a command was meaningful because the local test supplied a known stimulus and checked the expected response.

Both public checks recorded five name-resolution errors apiece, zero received ticks and a zero process exit code. Without a live input, the same absence of downstream activity cannot validate the response to a live message. The ten error records describe retries within two runs. Treating them as ten independent provider outages would misstate the evidence.

## A reporting rule for future runs

Report process completion, connection establishment, receipt of a valid source message and downstream behaviour as separate observations. When the connection never forms, label live parsing and freshness as **unobserved**. A local replay may still test those behaviours under controlled conditions.

This distinction matters for a monitoring dashboard. An exit-code-only rule would label both public runs successful. A rule requiring at least one valid live message would label neither successful. A single message would still be insufficient to assess sustained availability or tail latency.

## Limits

The logs support a finding about this test environment. They cannot identify provider reliability, live message latency, throughput or trading performance. The local scenarios were selected test cases and carry no population weights. This review recounted archived outcomes without rerunning the software or contacting providers.

## Disclosure

Exploratory working paper, without peer review. AI assistance was used in drafting and arithmetic checks. The analysis relies on archived summaries. Source code, raw records, private identifiers and proprietary trading rules remain undisclosed.
