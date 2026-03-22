# Service Architecture Checks

Use this file when the task is about monoliths, service boundaries, ownership, data separation, API contracts, or deciding whether a system should be split into services.

## What To Assess

Ask:

1. Is the current architecture slowing delivery, scaling, or availability?
2. Are ownership boundaries clear?
3. Is data naturally separable?
4. Do service candidates have clear capabilities and consumers?
5. Would splitting reduce local complexity without making the whole system worse?

## Signals A Split May Help

- Many teams collide in the same code paths
- Different parts of the system have very different scaling needs
- A capability has clear ownership and a stable API surface
- A domain has distinct legal, regulatory, or security requirements
- A subset of data is naturally owned and served by one business capability
- One area of the monolith changes much faster than the rest

## Signals A Split May Hurt

- The proposed service is too tiny to justify the operational overhead
- The new boundary would create chatty cross-service calls on a hot path
- The data is deeply entangled and cannot be cleanly separated
- The team ownership model is still unclear
- The split would create more dependencies than it removes
- The motivation is novelty rather than a real scaling, ownership, or risk problem

## Boundary Heuristics

Prioritize these in order:

1. Business or regulatory requirements
2. Distinct team ownership
3. Naturally separable data
4. Shared capabilities or shared data that many consumers need

## What Good Services Look Like

A service should:

- Own its code base
- Own its data
- Provide capabilities through an API
- Consume other capabilities only through supported APIs
- Have a single owning team

## Contract Review

When one service depends on another, the dependency should only need:

- The capability provided
- How to call it
- What the call means
- What responsiveness and reliability to expect

The dependency should not need to know:

- Internal implementation details
- Internal data layout
- Internal subservice structure
- Language or infrastructure choices

## Anti-Patterns

- Shared database access between services
- Multiple teams jointly owning one service
- Splitting into trivial microservices with no meaningful boundary
- Service boundaries that follow code modules instead of business capability
- Hidden coupling through data or operational dependencies

## Recommended Outputs

- Monolith-to-services assessment
- Service boundary proposal
- Candidate service map
- Service split risk review
- "Do not split yet" recommendation with reasons
