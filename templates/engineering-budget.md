# Engineering budget

> Operational template; not a tested implementation or spending authorization. Use sanitized estimates, not real credentials or customer data.

## Inputs and ownership
- Initiative, budget owner, currency, period, and estimate date: `[values]`
- Scope, staffing assumptions, rates, usage forecasts, vendor terms, and constraints: `[describe / references]`
- Funding source, approval limits, and cost baseline: `[values]`

## Steps
1. Define scope and estimate work, staffing, infrastructure, tools, and external services for the period.
2. Record quantities, unit rates, timing, assumptions, and sources; avoid double counting.
3. Calculate line totals, subtotal, contingency, and total; compare with available funding.
4. Review scenarios and uncertainty, obtain approval, and track actuals and forecast at a defined cadence.

## Outputs
| Cost item | Quantity × unit rate | Period | Estimated total | Owner / evidence |
|---|---|---|---|---|
| `[item]` | `[quantity × rate]` | `[dates]` | `[amount]` | `[role / sanitized reference]` |

- Subtotal: `[sum of line totals]` · Contingency: `[amount and rationale]`
- Total requested: `[subtotal + contingency]` · Available funding: `[amount]` · Gap: `[total - funding]`
- Actual spend / forecast to complete / variance and review date: `[values]`

## Evidence and uncertainty
- Dated sanitized estimates, quotes, usage history, and calculation basis: `[references]`
- Assumptions, exclusions, confidence range, cost drivers, and low/base/high scenarios: `[describe]`
- Risks, dependencies, and actions if costs exceed thresholds: `[list]`

## Human approval gates
- Engineering and finance/budget owners approve estimates and funding: `[role / decision / date]`
- Procurement, security, or other applicable owners approve commitments and exceptions: `[role / decision / date]`
- Reapproval threshold and authorized decision-maker: `[values]`
