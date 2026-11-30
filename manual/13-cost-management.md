# 13 — Cost management and scaling

Scale according to measured user needs, not a predicted architecture. Establish a baseline before changing infrastructure or committing to recurring expenditure.

## Measure and decide

1. Identify a representative journey, current workload, observed latency and errors, and the environment measured. Use existing telemetry or a controlled test; record sampling and gaps.
2. Map the likely bottleneck and cost drivers, such as compute, storage, network transfer, third-party calls, or AI usage. Attribute costs only where the data supports it; label estimates and assumptions.
3. Set an objective with the product owner, for example a target for a specific journey under a specified workload. Define a budget boundary, observation period, and stop conditions before experimenting.
4. Test one change at a time in a suitable environment. Compare against the same baseline, include failure and recovery behavior, and document trade-offs. Load tests must be authorized and must not overwhelm shared systems or third-party services.
5. Review the projected recurring cost and operational complexity with the owner. Obtain explicit human approval before changing production capacity, spending limits, contracts, or architecture.

### Example experiment record

| Field | Example entry |
| --- | --- |
| Question | Does caching reduce repeated read latency for a representative test? |
| Baseline and conditions | Record measured value, workload, date, and environment; do not invent them |
| Risks | Stale or cross-user data, memory use, invalidation complexity |
| Decision | Owner compares measured result, cost, and correctness before approving production use |

> Agent prompt: Analyze these sanitized measurements and billing categories. Propose up to three hypotheses and safe experiments, including expected trade-offs, uncertainty, data needed, and rollback considerations. Do not make production changes, initiate load tests, or assume an architecture or prices.

## Exit criteria

- Baseline, experiment conditions, results, and limitations are recorded.
- The owner understands correctness, operational, and cost trade-offs and approves any consequential change.
- A post-change observation plan and responsible person are assigned; unmet goals remain visible as follow-up work.
