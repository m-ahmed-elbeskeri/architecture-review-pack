---
name: service-contract
description: Reviewing and defining a service contract that makes ownership, consumers, criticality, on-call/support responsibilities, and internal service commitments explicit. Use when the assistant needs to answer who owns a service, who depends on it, what it promises, how it is operated, and where the contract is weak or missing.
---
<objective>
Define or review the full service contract for a service or customer-critical path.

Use this skill when the real question is not just "who owns this?" or "what SLA should it have?" but "what is the operating contract between this service, its consumers, and its owners?"
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Load these references for deeper guidance:
- `./references/service-ownership-stosa.md`
- `./references/service-level-agreements.md`

When generating project artifacts, also load the shared templates you need:
- `../../templates/service-contract.yaml`
- `../../templates/service-contract-report.md`
- `../../templates/service-contract-matrix.md` for multi-service work

Save or update reusable contract artifacts under `.architecture/` when the result should remain live.

Default output shape:
1. Project-ready `service-contract.yaml` draft in fenced YAML when the scope is one service or one critical path
2. Narrative contract report summary suitable for `service-contract-report.md`
3. Owners, consumers, support partners, and criticality assumptions
4. Contract gaps and operating risks
5. Unknowns to confirm
6. Recommended contract updates by now / next / track
7. Best saved artifact pair

A service contract is not just an SLA. It includes ownership, consumers, support model, escalation path, and the commitments that make the relationship real.

Separate direct evidence from inference when the source material is incomplete. If ownership, support, or commitments have to be inferred, say so plainly and lower confidence instead of implying certainty.

For single-service work, prefer a real contract artifact plus report over prose-only output. For cross-service reviews, prefer `service-contract-matrix.md` plus a report.

When producing `service-contract.yaml`, mirror the project template shape closely:
- `apiVersion`
- `kind`
- `metadata`
- `spec`
- `evidence`
- `unknowns`
- `actions`
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Prefer one accountable owner, explicit consumers, measurable commitments, and known escalation paths over decorative targets or split responsibility, and ask focused questions when contract-critical context is still unclear.
</process>
