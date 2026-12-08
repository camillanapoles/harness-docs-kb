---
title: "cluster-vs-karpenter"
path: /cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/cluster-vs-karpenter.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1. Spot node orchestrationDirect link to heading(id-1-spot-node-orchestration)

Feature

Karpenter

Cluster Orchestrator

**Setup Complexity**

Requires manual SQS Queue setup and maintenance

Works out-of-the-box with zero configuration

**Interruption Handling**

Basic SQS-based monitoring

Sophisticated interruption handling

**Node Selection**

Limited strategy options

Configurable strategies \(cost-optimized, least-interrupted\)

**Fallback & Reverse Fallback**

Basic fallback: moves pods to On-Demand once Spot is interrupted; no automatic return

Intelligent fallback automatically launches an On-Demand instance when Spot capacity gets unavailable. If market is unavailable, it creates an On Demand instance. And **reverse fallback** moves workloads back to Spot when capacity is healthy.

## 2. Cost visibility and savings analysisDirect link to heading(id-2-cost-visibility-and-savings-analysis)

**Cost Savings Visibility**

No visibility into cost savings achieved through Spot usage

Real-Time Savings Insights: Track actual cost savings from Spot node utilization

**Cluster Cost Insights**

Lacks insights into cluster cost optimization potential

Comprehensive Cost Analysis: Perspectives provide deep cluster cost visibility

## 3. Intelligent bin packingDirect link to heading(id-3-intelligent-bin-packing)

**Granular Thresholds**

Fixed consolidation logic; cannot tune under-utilisation levels

Customisable CPU & Memory thresholds that drive extra bin-packing on top of Karpenter’s consolidation

**Pod Evictions**

Basic eviction

Evicts pods intelligently while honoring **Pod Disruption Budgets**

**Resulting Utilisation**

Moderate

Maximised node utilisation and lower waste

## 4. Dynamic spot/on-demand split configurationDirect link to heading(id-4-dynamic-spoton-demand-split-configuration)

Capability

**Percentage-based Spot/On-Demand mix**

Not available

Specify exact Spot vs On-Demand percentages via `WorkloadDistributionRules`

**Base capacity safeguards**

Ensure minimum On-Demand replicas for critical workloads

## 5. Commitment utilization guaranteeDirect link to heading(id-5-commitment-utilization-guarantee)

**RI / Savings Plan awareness**

Limited; manual tracking required

Fully integrated with [Harness Commitment Orchestrator](../../../docs/category/commitment-orchestrator.md)

**Automatic node type selection**

Not supported

Launches nodes that consume idle commitments first

**Over-provisioning risk**

High if data outdated

Minimized by commitment-aware scheduling

## 6. Replacement windowsDirect link to heading(id-6-replacement-windows)

**Time-window control for disruptive ops**

Available \(NodePool Disruption Budgets\)

**Replacement Windows** let you pre-schedule disruptive operations such as Bin Packing, Harness pod eviction, consolidation, and reverse fallback so that they run outside critical business periods

| [Previous Cluster Orchestrator Components](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/cluster-orchestrator-components.md) | [Next Co-exist with Karpenter](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/co-exist-with-karpenter.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.