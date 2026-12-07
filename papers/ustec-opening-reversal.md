# An opening reversal that failed to replicate in USTEC

Eshaan Kumar · Historical quote-replay study · 2 December 2026

## Abstract

Does the previous US cash session’s direction help choose whether to buy or sell USTEC the following morning? Across 109 eligible sessions in 2025, a reversal rule gained 1,460.41 index points over buying at the same times. Across 65 sessions in January–May 2026, it lost 698.20 points relative to that control. Both period averages have wide uncertainty intervals that include zero. Two months accounted for more than the entire 2025 advantage, and a single month outweighed the other four months of 2026 combined.

## Rule and matched control

At 08:30 New York time, before the regular US equity open, take the opposite sign of the immediately preceding cash session’s open-to-close log return. The replay requires complete minute coverage for that prior session and the preceding hour of inputs. Entry is scheduled for 08:31 and exit for 90 minutes after entry. The study uses the fixed rule without a model-selection overlay.

For every closed rule trade, simulate a long position with the identical entry and exit timestamps. Both policies buy at the observed ask, sell at the observed bid and incur an additional modeled 0.50 index points per round trip. The primary outcome is the paired difference in net points per unit. On long-signal days it is zero by construction. On short-signal days it measures the effect of switching from long to short. These are summed quote-replay points, not percentage returns on an account.

## Period comparison

| Eligible sessions | Long / short | Rule net points | Matched long net points | Paired difference | Mean difference per trade |
|---|---:|---:|---:|---:|---:|
| 4 Feb–31 Dec 2025 (109) | 48 / 61 | +1,667.33 | +206.92 | +1,460.41 | +13.40 |
| 2 Jan–29 May 2026 (65) | 27 / 38 | −743.80 | −45.60 | −698.20 | −10.74 |

The 2025 rule gained on its own and exceeded the control. In the later window both policies lost points, with the larger loss on the reversal rule. Only sessions that generated closed ledger entries contribute to these totals.

## Monthly contributions

| Month | Rule minus matched long, points |
|---|---:|
| 2025 Feb | −297.64 |
| Mar | +881.60 |
| Apr | −22.85 |
| May | −243.95 |
| Jun | −59.55 |
| Jul | +113.80 |
| Aug | No closed rule trade |
| Sep | −199.90 |
| Oct | +237.60 |
| Nov | +943.60 |
| Dec | +107.70 |
| 2026 Jan | −24.20 |
| Feb | +508.20 |
| Mar | −313.70 |
| Apr | +362.70 |
| May | −1,231.20 |

March and November 2025 together contributed +1,825.20 points. The other 2025 months summed to −364.79. January–April 2026 contributed +533.00 before May reversed the sign. These retrospective exclusions describe concentration. They supply no advance rule for choosing months.

## Timing sensitivity and uncertainty

On 22 September 2025 the exit arrived 492.964 seconds after its scheduled time, for a total holding period of 98.216 minutes. That trade contributed −222.10 paired points. Removing it raises the primary advantage to +1,682.51 points on 108 trades. All 65 later exits met the replay’s on-time criterion. The delayed exit therefore worked against the positive primary result.

For each period separately, order the paired differences by session and resample contiguous blocks of five observed trading sessions. Draw block starts uniformly with replacement, allow circular wraparound, and truncate each resample to its original length. Using 20,000 replicates and NumPy’s default generator initialized with seed 20261202 separately for each period, the 2.5th and 97.5th percentiles of the mean difference were **[−13.99, +41.59]** points per trade in 2025 and **[−46.17, +28.09]** in 2026. These descriptive intervals depend on the block length and observed-session coverage. A reversal in the sign of the sample average alone cannot establish a structural break.

## Evidence and scope

The analysis joined the fixed-rule rows from the native trade ledger and matched-control ledger by unique opportunity ID. All 174 entry and exit timestamp pairs agreed. Recomputing both policies from the stored bid, ask, side and extra-cost fields reproduced the ledger values. This reconciliation begins at the archived quotes chosen for each fill. It does not independently reconstruct tick selection or establish that a live order would have filled there.

The same-time comparison isolates direction conditional on eligible entries. It cannot identify the value of the entry schedule, the effect of missing sessions or performance on another broker’s instrument. The replication window contains five months. A prospective test would preserve the rule, record every eligible and skipped date, and evaluate the paired outcome on a new window.

