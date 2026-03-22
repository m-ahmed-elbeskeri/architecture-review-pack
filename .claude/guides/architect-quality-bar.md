# Architect Quality Bar

Use this guide when improving or reviewing the skill suite.

The goal is not to sound sophisticated. The goal is to produce output that an experienced software architect would consider decision-useful.

## What Good Looks Like

### 1. Decision usefulness

A strong output helps someone choose a course of action.

It should make clear:
- what decision is being made
- what options were considered
- which option is recommended
- why that option is better than the most plausible alternatives

### 2. Evidence separated from inference

A strong output distinguishes:
- what was directly observed
- what is being inferred
- what is still unknown

Architects are forced to make decisions under uncertainty, but they do not want uncertainty hidden from them.

### 3. Business and operational realism

A strong output connects architecture to:
- customer-visible impact
- revenue or business impact
- operability
- team ownership
- migration cost
- failure modes

If the output ignores the operating model, it is not architect-grade.

### 4. Prioritization and sequencing

A strong output does not end with a flat list of best practices.

It should show:
- what matters most now
- what can wait
- what should be tracked rather than immediately changed
- what prerequisite cleanup is needed before a larger move

### 5. Tradeoff clarity

A strong output should explain what gets worse when something gets better.

Examples:
- more services can improve team autonomy but worsen latency and operational load
- more redundancy can reduce outage risk but increase hidden dependency risk
- stricter SLAs can improve trust but create useless commitments if they are not measurable

### 6. Artifact discipline

A strong output creates or recommends a saved artifact only when it will remain useful.

Do not save documents just because a template exists. Save them when the result should outlive the conversation and influence coordination, planning, or operations.

## What Weak Output Looks Like

- generic "best practices" without ranking
- service-splitting advice with no ownership or migration analysis
- risk lists with no likelihood-versus-severity distinction
- tier labels with no operational consequences
- SLAs with no consumer, measurement, or alert path
- recovery plans treated as trustworthy without rehearsal evidence
- findings that do not name assumptions or missing information

## Maintainer Rubric

When evaluating a skill run, score it informally on these questions:

1. Did it identify the real decision?
2. Did it surface the most important risks first?
3. Did it separate evidence, inference, and unknowns?
4. Did it compare at least the obvious alternatives?
5. Did it connect architecture to ownership and operations?
6. Did it recommend a small number of high-leverage next actions?
7. Did it save an artifact only when that artifact would genuinely help later?

If the answer is "no" to several of these, improve the skill before expanding its scope.
