# Resiliency Checks

Use this file when the task is about redundancy, failover, upgrades under load, failure domains, or recovery design.

## Two Mistakes High

Do not stop at the first failure mode.

Ask:

1. What is the primary failure?
2. What is the recovery action?
3. What can go wrong while that recovery is in progress?
4. Does the system still have room to recover from that second problem?

If the answer is no, the system is not truly resilient.

## Review Questions

### Capacity Under Failure

- What is the minimum number of healthy nodes required at peak load?
- How many nodes can be unavailable before the service degrades?
- Can the system survive one node down during a rolling deploy?
- Can the system survive a correlated failure during maintenance?

### Recovery Integrity

- Is the backup or replica system managed with the same rigor as the primary?
- Can the failover target actually handle production traffic and configuration?
- Is the standby environment drifting away from production?
- Does the recovery plan still work during the incident itself?

### Failure Domains

- Are supposedly redundant systems sharing a rack, power source, network path, region, or control plane?
- Are multiple nodes or services exposed to one hidden shared dependency?
- Are the failures really independent, or just assumed to be?

### Failure Loops

- Does the outage block the tools needed to recover from the outage?
- Does the deployment path depend on the unhealthy service?
- Does monitoring, access control, or configuration management fail alongside the service?
- Can the backup plan be executed while the primary problem is still active?

## Common Anti-Patterns

- Using a standby system as a testing playground
- Counting rolling deploy capacity as if failures never happen during upgrades
- Spreading nodes across data centers without enough total capacity to lose one
- Assuming logical redundancy without checking physical or provider-level shared failure domains
- Treating a backup system as lower-priority production

## Recommended Outputs

- Resilience gap review
- Redundancy sizing note
- Failure-domain checklist
- Recovery-readiness assessment
