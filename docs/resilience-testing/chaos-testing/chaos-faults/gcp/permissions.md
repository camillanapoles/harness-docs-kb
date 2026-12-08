---
title: "permissions"
path: /resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md
depth: 4
in_degree: 6
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Authentication:** You know which Google service account the faults run as. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set it up.
- **IAM access:** You can create custom roles and grant roles in the target project, for example as a Project IAM Admin. You have the Google Cloud CLI installed.
* * *

## Combined roleDirect link to heading(combined-role)

This custom role grants the permissions every GCP fault uses:

chaos-gcp-faults-role.yaml

```
title: Harness Chaos GCP Faults
description: Permissions used by every Harness GCP chaos fault.
stage: GA
includedPermissions:
 - compute.instances.get
 - compute.instances.list
 - compute.instances.start
 - compute.instances.stop
 - compute.instances.attachDisk
 - compute.instances.detachDisk
 - compute.disks.get
 - compute.disks.list
 - cloudsql.instances.get
 - cloudsql.instances.list
 - cloudsql.instances.failover
```
Create the role and grant it to the service account the faults run as:
* * *

## Predefined rolesDirect link to heading(predefined-roles)

If you prefer predefined roles to a custom role, these cover the faults:

Faults

Predefined role

VM instance stop and VM disk loss faults

`roles/compute.instanceAdmin.v1`

SQL instance failover

`roles/cloudsql.admin`

Predefined roles grant more than the faults use. `roles/compute.instanceAdmin.v1`, for example, can also delete instances, and `roles/cloudsql.admin` can delete Cloud SQL instances.
* * *

## Least-privilege rolesDirect link to heading(least-privilege-roles)

The combined role is the quickest way to run every fault, but it grants more than a single fault needs. To follow least privilege:
- **Grant per fault:** Start from the permissions on the fault page you plan to run, and add the permissions of other faults as you adopt them.
- **Separate projects:** Grant the role in each target project. One service account can hold roles in several projects; set `GCP_PROJECT_ID` on each fault to choose the target.
- **Use conditions:** Add an IAM condition that limits the binding to resources with a chaos label or name prefix, so the faults cannot act on other resources in the project.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A GCP fault fails with a 403 error although the combined role is granted

The role is granted to a different service account than the one the fault runs as, or in a different project. IAM changes can also take a few minutes to apply. Check the bindings with `gcloud projects get-iam-policy <PROJECT_ID> --flatten="bindings[].members" --filter="bindings.members:<GSA_EMAIL>"`.

gcloud iam roles create fails because a permission is not valid for custom roles

A permission in the file is misspelled, or the Cloud SQL Admin API is not enabled in the project. Check the spelling against the list above, and enable the API with `gcloud services enable sqladmin.googleapis.com`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to choose how the faults authenticate.
- Go to [GCP](../../../../resilience-testing/chaos-testing/chaos-faults/gcp.md) to find a fault and its own permissions.

| [Previous GCP Fault Authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) | [Next GCP SQL Instance Failover](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-sql-instance-failover.md) |

Last updated 12 days ago

Was this helpful?
```bash
gcloud iam roles create harnessChaosGcpFaults \

 --project <PROJECT_ID> \

 --file chaos-gcp-faults-role.yaml

gcloud projects add-iam-policy-binding <PROJECT_ID> \

 --member "serviceAccount:<GSA_NAME>@<GSA_PROJECT>.iam.gserviceaccount.com" \

 --role "projects/<PROJECT_ID>/roles/harnessChaosGcpFaults"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Every GCP fault calls the Google Cloud APIs as a Google service account: the account whose key is in a Harness file secret, or the account bound to the chaos service account through Workload Identity. That service account needs the IAM permissions the fault uses in the target project. Each fault page lists its own permissions under **Permissions**; this page gives one custom role that covers them all.