# Architecture review

> Reusable operational prompt; not a tested implementation or a final architecture decision.

## Inputs
- Business goals, quality attributes and measurable targets, constraints, and review scope: `[fill in]`
- System diagrams, interfaces, deployment topology, data flows, and current revision: `[fill in]`
- Expected scale, failure assumptions, dependencies, costs, and relevant decisions: `[fill in]`

## Steps
1. Map components, ownership, interfaces, data stores, deployment boundaries, and external dependencies.
2. Trace critical workflows and evaluate availability, security, performance, operability, resilience, and evolvability against stated targets.
3. Identify bottlenecks, single points of failure, coupling, and mismatch between diagrams and observed implementation.
4. Compare feasible alternatives and trade-offs, including migration, operational complexity, and cost; avoid assuming targets are met without evidence.
5. Recommend prioritized decisions, experiments, and migration or rollback considerations.

## Output and evidence
Provide a concise system map, findings with impact and confidence, alternatives and trade-offs, decision proposals, and validation plan. Cite sanitized designs, code locations, measurements, or dated artifacts; do not include credentials or customer data.

## Uncertainty and approvals
List assumptions, missing measurements, unreviewed components, and decisions requiring further exploration. Architecture owners and affected security, operations, product, and budget stakeholders approve consequential decisions and exceptions before implementation.
