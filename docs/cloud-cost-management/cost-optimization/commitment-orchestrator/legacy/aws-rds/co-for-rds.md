---
title: "co-for-rds"
path: /cloud-cost-management/cost-optimization/commitment-orchestrator/legacy/aws-rds/co-for-rds.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## Key featuresDirect link to heading(key-features)
- **Automated RI Management**: Automatically purchases and exchanges RDS Reserved Instances based on your usage patterns
- **Multi-Account Support**: Manages RDS commitments across all your AWS accounts from a single master account
- **Smart Coverage Optimization**: Intelligently determines the optimal coverage percentage for your RDS instances
- **Flexible Instance Family Support**: Supports various RDS instance families and database engines

## PrerequisitesDirect link to heading(prerequisites)

Before setting up Commitment Orchestrator for RDS, ensure you have:
1. A Harness account with CACM module enabled
2. AWS master account with appropriate permissions

## Steps to configureDirect link to heading(steps-to-configure)

### Permissions for visibilityDirect link to heading(permissions-for-visibility)

```
"ec2:DescribeReservedInstancesOfferings",
"ce:GetSavingsPlansUtilization",
"ce:GetReservationUtilization",
"ec2:DescribeInstanceTypeOfferings",
"ce:GetDimensionValues",
"ce:GetSavingsPlansUtilizationDetails",
"ec2:DescribeReservedInstances",
"ce:GetReservationCoverage",
"ce:GetSavingsPlansCoverage",
"savingsplans:DescribeSavingsPlans",
"organizations:DescribeOrganization"
"ce:GetCostAndUsage"
```
### Permissions for orchestrationDirect link to heading(permissions-for-orchestration)

### Permissions for RDSDirect link to heading(permissions-for-rds)

| [Previous AWS RDS](../../../../../cloud-cost-management/cost-optimization/commitment-orchestrator/legacy/aws-rds.md) | [Next Get Started](../../../../../cloud-cost-management/cost-optimization/commitment-orchestrator/legacy/aws-rds/getting-started.md) |

Last updated 2 months ago

Was this helpful?
```
"ec2:PurchaseReservedInstancesOffering",
"ec2:GetReservedInstancesExchangeQuote",
"ec2:DescribeInstanceTypeOfferings",
"ec2:AcceptReservedInstancesExchangeQuote",
"ec2:DescribeReservedInstancesModifications",
"ec2:ModifyReservedInstances",
"ce:GetCostAndUsage",
"savingsplans:DescribeSavingsPlansOfferings",
"savingsplans:CreateSavingsPlan"
```
```
"rds:PurchaseReservedDBInstancesOffering",
"rds:DescribeReservedDBInstancesOfferings",
"pricing:GetProducts"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Commitment Orchestrator for RDS helps you optimize your Amazon RDS \(Relational Database Service\) costs by automatically managing your Reserved Instance \(RI\) commitments. It analyzes your RDS usage patterns and recommends the most cost-effective combination of Reserved Instances.