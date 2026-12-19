---
name: cloud-infrastructure-engineering
description: Design and operate cloud infrastructure with secure configuration, observable services, resilient deployments, and controlled cost.
version: 1.0.0
---

# Cloud Infrastructure Engineering

## Use when
Planning or changing cloud environments, compute, networking, managed services, secrets, deployment topology, reliability, or infrastructure-as-code.

## Workflow
1. Establish workload shape, data classification, regions, availability needs, latency targets, recovery objectives, compliance constraints, and budget.
2. Inspect provider, account/project, regions, services, network boundaries, deployment model, and existing infrastructure-as-code. Avoid duplicate resources by default.
3. Design least privilege: separate workload identities, narrow permissions, rotate credentials, and prefer workload identity over long-lived keys.
4. Separate development, staging, and production. Prevent test credentials and data from crossing environments.
5. Define ingress and egress explicitly. Keep databases and internal services private; expose only required endpoints.
6. Choose managed services when they reduce operational burden without unacceptable lock-in, cost, or data-residency risk.
7. Store infrastructure as code, review plans and diffs, pin provider versions, and detect drift. Never apply destructive plans without approval.
8. Define health checks, logs, metrics, traces, alerts, backups, restore tests, and incident runbooks.
9. Set budgets, usage alerts, quotas, autoscaling bounds, retention policies, and ownership tags. Estimate cost from stated workload assumptions.
10. Roll out incrementally with health gates and rollback. Verify deployed revision and live behavior.

## Reliability and security
- Define SLOs and error budgets for critical services.
- Backups are not proven until restore has been tested.
- Autoscaling needs maximum bounds and capacity awareness.
- Avoid public storage, unrestricted security groups, wildcard IAM, and secrets embedded in images or repositories.
- Confirm target account, project, region, and environment before changes.
- Require explicit approval for resource deletion, production cutover, permission expansion, and changes that can cause material cost.

## Output
Provide architecture, resource inventory, security boundaries, recovery design, cost assumptions, deployment/rollback plan, and verified state. Clearly label planned versus provisioned resources.