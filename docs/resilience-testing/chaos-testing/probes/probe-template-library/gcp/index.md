---
title: "index"
path: /resilience-testing/chaos-testing/probes/probe-template-library/gcp/index.md
depth: 5
in_degree: 1
out_degree: 3
images_b64: 0
---
## GCP SQL instance status checkDirect link to heading(gcp-sql-instance-status-check)

**Key environment variables:**
- `SQL_INSTANCE_NAME`: Name of the Cloud SQL instance to check
- `GCP_PROJECT_ID`: GCP Project ID where the instance is located

Use cases
- Verify Cloud SQL instances remain available during chaos experiments
- Validate database failover behavior and recovery
- Monitor database health during network disruptions
- Ensure database availability during infrastructure changes

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/gcp/gcp-sql-instance-status-check.md)

## GCP VM disk status checkDirect link to heading(gcp-vm-disk-status-check)
- `DISK_VOLUME_NAMES`: Comma-separated list of persistent disk names \(one of this or `DISK_VOLUME_LABEL` required\)
- `DISK_VOLUME_LABEL`: Label of the persistent disk \(one of this or `DISK_VOLUME_NAMES` required\)
- `GCP_PROJECT_ID`: GCP Project ID where the disk is located
- `ZONES`: Comma-separated list of GCP zones where the disk is deployed

Use cases
- Verify persistent disks remain attached and ready during chaos experiments
- Validate disk availability after VM failures or restarts
- Monitor storage health during infrastructure chaos
- Ensure data persistence during compute disruptions

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/gcp/gcp-vm-disk-status-check.md)

## GCP VM instance status checkDirect link to heading(gcp-vm-instance-status-check)
- `VM_INSTANCE_NAMES`: Comma-separated list of VM instance names \(one of this or `INSTANCE_LABEL` required\)
- `INSTANCE_LABEL`: Label of the VM instance \(one of this or `VM_INSTANCE_NAMES` required\)
- `GCP_PROJECT_ID`: GCP Project ID where the VM is located
- `ZONES`: Comma-separated list of GCP zones where the VM is deployed

Use cases
- Verify VM instances remain running during chaos experiments
- Validate instance recovery after failures or restarts
- Monitor VM health in multi-zone deployments
- Ensure compute availability during infrastructure chaos

[View details](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/gcp/gcp-vm-instance-status-check.md)

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pre-built Command Probe templates for validating Google Cloud Platform infrastructure health and status during chaos experiments. These templates help you quickly set up probes to monitor GCP resources like Cloud SQL instances, Compute Engine VMs, and persistent disks.

Here are GCP probe templates that you can use in your chaos experiments.

**GCP SQL Instance Status Check**

Validates if a GCP Cloud SQL instance is in Running state.

sql database cloud-sql status-check

**GCP VM Disk Status Check**

Validates if a GCP Compute Engine persistent disk is in ready to use state.

disk storage persistent-disk compute-engine

**GCP VM Instance Status Check**

Validates if a GCP Compute Engine VM instance is in Running state.

vm instance compute-engine virtual-machine