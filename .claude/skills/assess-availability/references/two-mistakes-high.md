# Two Mistakes High

## Contents

- Core idea
- Scenario patterns
- Review heuristics
- Key takeaway

## Core Idea

"Two mistakes high" means leaving enough room to recover from a mistake even if another mistake happens during the recovery.

In application terms:

- A recovery plan is not good enough if it fails under stress.
- Redundancy is not real if one failure plus one correlated problem still causes outage.
- Backup systems must be treated like production because they exist to absorb production failure.

## Scenario Patterns

### 1. Node Capacity And Single Failure

If a service needs 1,000 requests per second and each node can handle 300, the minimum healthy capacity is:

- `ceil(1000 / 300) = 4` working nodes

But 4 nodes is not enough to survive one node loss at peak load:

- `1000 / 3 = 333.33` requests per second per remaining node

To survive one unavailable node, provision 5 total nodes so 4 can still carry the peak load.

### 2. Upgrades During Normal Operation

Five total nodes can handle:

- One node unavailable for maintenance
- Or one node failed

But not both at once.

To survive one node failure while another node is down for a rolling deploy, provision 6 total nodes.

Lesson: maintenance and failure are often correlated rather than independent.

### 3. Data Center Redundancy

Let:

- `min_working_nodes = ceil(total_requests / requests_per_node)`
- `nodes_per_data_center = ceil(min_working_nodes / (data_centers - failed_data_centers_to_survive))`
- `total_nodes = nodes_per_data_center * data_centers`

For 10,000 requests per second, 300 requests per second per node, and 4 data centers:

- `min_working_nodes = 34`
- `nodes_per_data_center = ceil(34 / 3) = 12`
- `total_nodes = 48`

Forty nodes across four data centers sounds redundant, but it is not enough to survive the loss of one full data center.

### 4. Hidden Shared Failure Types

Redundant nodes can still fail together if they share:

- Rack
- Power supply
- Network path
- Region
- Control plane
- Stateful dependency

Always inspect physical and logical failure domains.

### 5. Failure Loops

A backup plan can fail if the outage blocks the path required to use the backup.

Example pattern:

- The system is down
- The recovery process depends on the same failed system or a closely related one
- Recovery cannot start, or starting it worsens the outage

## Review Heuristics

- Treat backup and replica systems as production.
- Check whether recovery mechanisms themselves have drifted.
- Look for correlated failures during deploys and maintenance.
- Verify that redundancy assumptions hold under realistic traffic.
- Verify that shared dependencies do not collapse supposedly independent backups.
- Ask whether the outage disables the very tools required to fix it.

## Key Takeaway

Do not stop at "we have a backup" or "we have multiple nodes."

Ask:

1. Can we recover from the first problem?
2. Can we still recover if something else goes wrong during that recovery?

If not, the system is not two mistakes high.
