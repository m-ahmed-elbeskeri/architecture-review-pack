# Services And Data

## Contents

- Stateless services
- Stateful services
- Localizing data
- Functional partitioning
- Key-based partitioning
- Practical review questions

## Stateless Services

Stateless services keep no owned state needed to process a request. The required state is passed in or referenced externally.

Benefits:

- Easier horizontal and vertical scaling
- Easier capacity expansion
- Better compatibility with caching
- Fewer operational constraints around local state

Use statelessness where possible, but do not pretend a service is stateless if hidden session or cache state controls behavior.

## Stateful Services

Some services must own data. When that happens, localize the data to the service that actually needs it.

Benefits of localized data:

- Smaller individual datasets
- Reduced unnecessary data access
- Better fit between datastore type and workload
- Easier scaling and management within each bounded domain

Do not centralize unrelated data into one giant store just to minimize the number of systems.

## Functional Partitioning

Functional partitioning means splitting data by business function, not by raw size alone.

Examples:

- User identity data owned by one service
- Search preferences owned by a search-related service
- Payment data isolated for legal, security, or operational reasons

This usually improves locality, autonomy, and datastore choice.

## Key-Based Partitioning

Key-based partitioning means splitting one data type across multiple databases using some key or mapping.

Use it carefully. It adds:

- Application routing complexity
- Cross-partition query limitations
- Risk of skewed usage
- Repartitioning pain

Bad partition keys often include account-level identifiers when one account can grow much larger than others.

Better keys tend to:

- Produce many smaller shards or elements
- Distribute growth more evenly
- Allow remapping smaller units rather than migrating giant partitions

## Practical Review Questions

For a service:

- Can this capability be stateless?
- If not, what exact data must it own?
- Is that data accessed only through the service API?
- Is the chosen datastore appropriate for the access pattern?

For a proposed partition:

- Why is partitioning needed now?
- What is the partition key?
- What happens if one partition grows much faster than others?
- How would rebalancing work?
- What queries become harder after the split?

## Key Judgment

Localize data by function whenever possible.

Avoid heavy partitioning until it is truly needed.

If you do partition, choose keys and mapping strategies that leave room for growth, rebalance, and operational safety.
