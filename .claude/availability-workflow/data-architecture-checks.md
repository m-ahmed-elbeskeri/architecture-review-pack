# Data Architecture Checks

Use this file when the task is about stateless versus stateful services, service-owned data, functional partitioning, key-based partitioning, or how data placement affects scaling and availability.

## What To Assess

Ask:

1. Can this service be stateless?
2. If state is required, is the data localized to the service that actually needs it?
3. Is the service boundary real, or is data still shared behind the scenes?
4. Is partitioning actually necessary yet?
5. If partitioning is necessary, is the key stable and evenly distributed enough to avoid hot partitions?

## Statelessness Heuristics

Prefer stateless services when:

- The full request context can be passed in or referenced
- Horizontal scaling flexibility matters
- Frontend or edge caching can help
- There is no strong reason to persist local service state

Beware of fake statelessness where hidden session or cache state still controls behavior.

## Stateful Service Rules

When a service must be stateful:

- Keep only the data it needs
- Store that data near the service that owns and uses it
- Expose access through the service API, not direct database access
- Choose the datastore that matches the access pattern

Do not centralize unrelated data just to reduce the number of databases.

## Service-Owned Data

Good boundaries:

- One service owns one dataset or bounded subset
- Other services call APIs for access
- Schema changes can happen behind the API contract

Bad boundaries:

- Multiple services reading or writing the same tables directly
- "Service" boundaries with shared database joins across teams
- Data ownership that is unclear during incidents or migrations

## Partitioning Guidance

Avoid key-based partitioning unless simpler approaches are no longer enough.

Partition only when:

- One database cannot handle the size or traffic
- Functional separation alone is insufficient
- There is a clear operational plan for growth and rebalancing

Partitioning risks:

- More application complexity
- Cross-partition query pain
- Hot partitions from bad keys
- Dangerous or difficult repartitioning

## Partition-Key Heuristics

Avoid keys where one tenant or account can grow far larger than the rest.

Prefer keys that:

- Produce many small elements
- Spread load evenly
- Grow independently
- Can be remapped gradually if rebalancing is needed

## Recommended Outputs

- Stateless/stateful design review
- Service-owned data review
- Partitioning risk review
- Data-boundary migration proposal
- "Do not partition yet" recommendation with reasons
