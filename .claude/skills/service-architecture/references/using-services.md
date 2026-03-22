# Using Services

## Contents

- Why services help
- What a service is
- When to split
- How to choose boundaries
- When not to split
- Practical review questions

## Why Services Help

Service-based architectures can improve organizational scalability and system scalability by:

- Allowing teams to work more independently
- Letting scaling decisions happen at the service level instead of for the whole app
- Localizing complexity behind APIs
- Making testing easier than in a large monolith

The tradeoff is that poor boundaries can increase whole-system complexity and hurt availability.

## What A Service Is

A service should:

- Maintain its own code base
- Manage its own data
- Expose capabilities through an API
- Consume other capabilities through APIs
- Have a single owning team

If data is shared by bypassing the service API, the boundary is not real.

## When To Split

Good reasons to split include:

- Clear business or regulatory boundaries such as payments or sensitive data
- Clear team ownership boundaries
- Naturally separable data
- Shared capabilities that many other parts of the app need
- Different scaling profiles across domains

## How To Choose Boundaries

Use these guidelines in order:

1. Specific business requirements
2. Distinct and separable team ownership
3. Naturally separable data
4. Shared capabilities or data

Questions to ask:

- Does this capability have one clear owner?
- Can its data be owned and accessed only through its API?
- Would consumers benefit from treating it as a black box?
- Does it have distinct scaling, security, or operational needs?

## When Not To Split

Do not split just because microservices are fashionable.

Going too far creates:

- Harder big-picture reasoning
- More dependencies
- More failure opportunities
- More cross-service coordination
- More consumers to avoid breaking

Examples of oversplitting:

- A separate service for each tiny field or preference
- Services with trivial logic and no meaningful ownership or scaling distinction

## Practical Review Questions

For an existing app:

- Where are teams stepping on each other?
- Which domains change together and which do not?
- Which capabilities have clearly different scale or security requirements?
- Where is data ownership muddy?
- Which proposed service cuts would reduce complexity locally but increase it globally?

For a proposed split:

- What is the capability?
- Who owns it?
- What data does it own?
- What API contract will consumers depend on?
- What new dependencies or failure modes does the split introduce?

## Key Judgment

Too few services recreates monolith pain.

Too many services creates system-level complexity.

The right answer depends on the application, team structure, and business constraints. The point is not "more services." The point is cleaner ownership, safer scaling, and better availability.
