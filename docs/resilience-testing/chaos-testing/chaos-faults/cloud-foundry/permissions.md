---
title: "permissions"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md
depth: 4
in_degree: 15
out_degree: 3
images_b64: 0
---
## Cloud Foundry rolesDirect link to heading(cloud-foundry-roles)

Every fault signs in as `CF_USERNAME`. The user needs one role from each row that applies to the faults you run.

Action

Role \(any\)

OAuth scope \(any\)

Faults

List apps and routes the user can access

`SpaceDeveloper`, `SpaceAuditor`, `OrgManager`, or `OrgAuditor`

`cloud_controller.read`, `cloud_controller.global_auditor`, or `cloud_controller.admin`

Every fault

Stop and start the target app

`SpaceDeveloper` in the app's space

`cloud_controller.write` or `cloud_controller.admin`

CF app stop

Unmap and map the route

CF app route unmap

`SpaceDeveloper` in the space of each target app covers every row, so it is the least-privilege role that runs all Cloud Foundry faults.
* * *

## BOSH scopesDirect link to heading(bosh-scopes)

App instance faults and JVM faults find the Diego cell that runs the target instance through BOSH. The BOSH client set in `BOSH_CLIENT` needs these scopes.

Scope

List BOSH deployments

`bosh.read`

CF app container kill, the CF app network faults, the CF app JVM faults

Open a BOSH SSH session to a Diego cell

`bosh.ssh` or `bosh.admin`

CF app stop and CF app route unmap use the Cloud Foundry API only and need no BOSH access.
* * *

## Host privilegesDirect link to heading(host-privileges)

App instance faults and JVM faults act inside the container of the target instance, so they need elevated rights on the Diego cell.

Privilege on the Diego cell

Find and terminate the target container

SSH access and `sudo`

CF app container kill

Apply traffic-shaping rules inside the container's network namespace

`sudo` or root

CF app network latency, loss, corruption, and duplication

Attach the JVM agent to the target container

CF app JVM faults
* * *

## Deployment model requirementsDirect link to heading(deployment-model-requirements)

Each needs different network access and install rights.

Requirement

Cell model \(`model-1`\)

Sidecar model

Jumpbox model \(`model-2`\)

Where the chaos infrastructure runs

A `systemd` service on each Diego cell

A Cloud Foundry app, with a chaos sidecar in each target app container

A `systemd` service on the Tanzu Ops Manager \(jumpbox\) VM

Outbound access from the chaos infrastructure

Port 443 to Harness; the app health endpoints that probes check

Other network access

None. The app and the chaos infrastructure run on the same VM.

Inbound on port 8081 to the chaos infrastructure app from the target apps. Add a Cloud Foundry network policy that allows it.

Inbound on port 22 \(BOSH SSH\) to the Diego cells from the Tanzu Ops Manager VM

Install

As root

As a Cloud Foundry `SpaceDeveloper`. The app and the sidecar run as a non-root user.

Run basic faults

As a non-root user

Run advanced faults

The lists of basic and advanced faults for each model are maintained with the deployment guides:
- [Basic faults with a non-root chaos infrastructure on a Diego cell](https://github.com/hce-docs/platform-wise-chaos-info/blob/main/PCF/basic-faults-supported-by-linux-pcf-infra-running-as-non-root-in-diego-cell.md)
- [Basic and advanced faults with a root chaos infrastructure on a Diego cell](https://github.com/hce-docs/platform-wise-chaos-info/blob/main/PCF/all-supported-chaos-faults-by-linux-pcf-infra-running-as-root-in-diego-cell.md)
- [Faults supported by the sidecar model](https://github.com/hce-docs/platform-wise-chaos-info/blob/main/PCF/all-supported-faults-by-pcf-app-based-chaos-infra-running-sidecars-in-app-containers-as-non-root.md)

Go to the [Cloud Foundry chaos FAQ](https://hce-docs.github.io/platform-wise-chaos-info/PCF/pcf-chaos-faqs.md) to compare the models and to read why the cell model runs as root.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A Cloud Foundry fault fails with a 403 from the Cloud Controller

The user in `CF_USERNAME` lacks a role in the target space. Run `cf space-users <organization> <space>` to list the roles, and grant `SpaceDeveloper` with `cf set-space-role <user> <organization> <space> SpaceDeveloper`.

An app instance or JVM fault fails to open a BOSH SSH session

The BOSH client in `BOSH_CLIENT` needs the `bosh.ssh` or `bosh.admin` scope, and the Tanzu Ops Manager VM needs to reach the Diego cells on port 22. Run `bosh -d <deployment> ssh <instance-group>/<index>` from the chaos infrastructure host with the same credentials to check both.

A network or JVM fault fails with a permission denied error on the Diego cell

The following faults need `sudo` or root on the Diego cell. With the cell model or the jumpbox model, install the Linux chaos infrastructure as root to run them.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to configure the credentials these permissions apply to.
- Go to [Cloud Foundry](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry.md) to choose a fault.

| [Previous Cloud Foundry Fault Authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) | [Next CF App Container Kill](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-container-kill.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Cloud Foundry faults act through three layers: the Cloud Foundry user that calls the Cloud Controller API, the BOSH client that reaches the Diego cells, and the user the Linux chaos infrastructure runs as on the host. This page lists what each layer needs, and the network access each deployment model needs.