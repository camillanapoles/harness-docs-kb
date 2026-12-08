---
title: "ec2-scheduled-stopping-tf"
path: /cloud-cost-management/references/patterns/ec2-scheduled-stopping-tf.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
## OverviewDirect link to heading(overview)

When creating autostopping rules by hand in the Harness UI, scale can be a real problem. With many AWS accounts and many instances to manage we need to lean on infrastructure as code to create these rules and schedules automatically.

To do this we can leverage the AWS and Harness Terraform providers to query for instances to stop and create the rules/schedules accordingly.

### SetupDirect link to heading(setup)

First initialize both the AWS and Harness Terraform providers.

```
terraform {
 required_providers {
  aws = {
   source = "hashicorp/aws"
  }
  harness = {
   source = "harness/harness"
  }
 }
}
```
You can read the [AWS provider documentation](https://registry.terraform.io/providers/hashicorp/aws/latest/docs) for all the ways to set up authentication.

For the Harness provider, you can set the following environment variables:
- `HARNESS_ACCOUNT_ID`: your harness account identifier
- `HARNESS_PLATFORM_API_KEY`: a harness api key, with ccm:autostopping-rule:create

We will need to set a variable for the Harness CACM AWS connector ID that corresponds to the AWS account we are checking for instances in:

### Data sourcesDirect link to heading(data-sources)

Next we can use the AWS provider and data resources to get instances that have a specific tag. In this case I am looking for instances which engineers have tagged with `Schedule` equal to `us-work-hours`.

For EC2:

For RDS:

### Rule creationDirect link to heading(creating-rules)

Once we have our instances we can loop over the results and create autostopping rules for each using the Harness provider.

EC2:

RDS:

## Schedule creationDirect link to heading(creating-schedules)

Now that we have all the rules created, we can make a schedule and attach it to each rule.

When creating autostopping rules for instances that do not have a way to measure traffic \(ALB/Proxy\) Harness will assume the instance is always idle, and thus always want to shut it down. Because of this, we set an uptime schedule for the hours we want the instance to be online, and any times outside that window Harness will shut the instance down.

## ConclusionDirect link to heading(conclusion)

With the above we have autostopping rules and a schedule created for each instance that has our target tag and value. You can repeat this for every schedule type you want to support, across all accounts and regions.

If instances are deleted, or the tags removed, rerunning the terraform will result in the rule being deleted and the instance no longer being stopped by Harness. Because of this it is suggested that you set this Terraform ro tun on a schedule.

| [Previous Harness Modules Code Repo \+ IaCM for Automatic Creation of CACM Cloud Connectors](../../../cloud-cost-management/references/patterns/ccm-connectors-via-code-repo-and-iacm.md) | [Next Ingesting China Region Cost](../../../cloud-cost-management/references/patterns/ingesting-china-region-costs.md) |

Last updated 1 month ago

Was this helpful?
```
variable "cloud_connector_id" {
  type  = string
  default = "<your_connector_id_here>"
}
```
```
data "aws_instances" "this" {
 instance_tags = {
  Schedule = "us-work-hours"
 }
}
```
```
data "aws_db_instances" "this" {
 tags = {
  Schedule = "us-work-hours"
 }
}
```
```
resource "harness_autostopping_rule_vm" "this" {
 for_each      = toset(data.aws_instances.this.ids)
 name        = "${each.key} us-work-hours"
 cloud_connector_id = var.cloud_connector_id
 idle_time_mins   = 5
 filter {
  vm_ids = [
   each.key
  ]
  regions = [
   data.aws_instances.this.id
  ]
 }
}
```
```
resource "harness_autostopping_rule_rds" "this" {
 for_each      = toset(data.aws_db_instances.this.instance_identifiers)
 name        = "${each.key} us-work-hours"
 cloud_connector_id = var.cloud_connector_id
 idle_time_mins   = 5
 database {
  id   = each.key
  region = data.aws_db_instances.this.id
 }
}
```
```
resource "harness_autostopping_schedule" "this" {
 name     = "usworkhours"
 schedule_type = "uptime"
 time_zone   = "EST"

 repeats {
  days    = ["MON", "TUE", "WED", "THU", "FRI"]
  start_time = "11:00"
  end_time  = "17:00"
 }

 rules = concat([
  for rule in harness_autostopping_rule_vm.this : rule.id
  ], [
  for rule in harness_autostopping_rule_rds.this : rule.id
 ])
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.