# The return and drawdown of defensive ETF momentum

Eshaan Kumar · Historical portfolio study · 2 December 2026

## Abstract

A monthly defensive allocation grew a simulated $100,000 to $299,236 over the audited period. A monthly 60/40 stock–Treasury allocation reached $436,796. The defensive portfolio experienced a shallower peak-to-trough decline, 19.35% versus 30.64%. A separate sequential-execution comparison narrowed the annual return advantage over a risk-matched passive portfolio to 0.33 percentage points. These comparisons answer different questions about risk and execution.

## Portfolio construction

The study begins with a 30 May 2008 cash mark and covers scheduled orders from 2 June 2008 through 13 November 2026. At each month-end, SPY, IEF, GLD and DBC qualify when their 252-to-21-session total return exceeds BIL’s over the same interval and their total-return index exceeds its 200-session average. Up to two qualifiers receive 40% each. BIL receives the residual allocation. The system buys whole shares at later eligible openings with modeled spreads, slippage and commissions. The 60/40 control rebalances SPY and IEF on the same calendar.

Dividend entitlement accrues on the ex-date. A receivable enters spendable cash according to the payment-date convention. That distinction prevents reinvestment before the distribution is available. Reported equity includes holdings, cash and receivables.

## Historical results

| Portfolio, original execution assumptions | Ending equity | CAGR | Maximum drawdown |
|---|---:|---:|---:|
| Defensive momentum | $299,236 | 6.12% | 19.35% |
| 60/40 | $436,796 | 8.32% | 30.64% |

The headline calculations use 4,645 daily marks per portfolio. Annualized growth follows from terminal wealth divided by initial wealth, raised to the reciprocal of elapsed years. Drawdown is the largest fractional loss from a prior equity peak. Recomputing both from the saved daily reconciliation ledger gives the displayed values. The audit’s issuer-date correction changed terminal strategy wealth by $3.15.

## What changes when purchases wait for sales?

The original model could reuse proceeds at the same opening. A conservative settled-cash replay earned 5.93% CAGR. Under conservative sequential execution, strategy CAGR was 6.01%, compared with 5.68% for the risk-matched passive portfolio under the same rules. Both the cost schedule and the timing convention differ from the original headline case. The difference between 6.12% and 6.01% therefore cannot be assigned entirely to settlement.

The historical result supports a specific trade-off. The defensive portfolio had lower realized drawdown than 60/40 over this period and accumulated less wealth. Measured against a passive portfolio with comparable risk, the sequential case offers a smaller return difference. The historical simulation supplies neither actual auction fills nor a confidence interval for that difference. The public figures derive from the QUANTUM AEGIS v1 daily reconciliation ledger and v1.1 execution comparison. These versions are distinct from the Pantheon stock-selection engine.

