---
title: "authentication"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md
depth: 4
in_degree: 14
out_degree: 2
images_b64: 0
---
## CredentialsDirect link to heading(credentials)

The credentials each fault needs depend on what it acts on.

Credentials

Faults that need them

Keys

Cloud Foundry API

Every fault

`CF_API_ENDPOINT`, `CF_USERNAME`, `CF_PASSWORD`, `UAA_SERVER_ENDPOINT`

BOSH director

CF app container kill, the CF app network faults, and the CF app JVM faults

`BOSH_CLIENT`, `BOSH_CLIENT_SECRET`, `BOSH_CA_CERT`, `BOSH_ENVIRONMENT`

vSphere

Any fault with `faultInjectorLocation` set to `vSphere`

`GOVC_URL`, `GOVC_USERNAME`, `GOVC_PASSWORD`, `GOVC_INSECURE`, `VM_NAME`, `VM_USERNAME`, `VM_PASSWORD`

The following are the Cloud Foundry and BOSH keys:

Key

Description

Example

`CF_API_ENDPOINT`

API endpoint of the Cloud Foundry deployment

`https://api.system.cf-setup.com`

`CF_USERNAME`

Cloud Foundry user

`username`

`CF_PASSWORD`

Password of the Cloud Foundry user

`password`

`UAA_SERVER_ENDPOINT`

Endpoint of the UAA server of the Cloud Foundry deployment

`https://uaa.system.cf-setup.com`

`BOSH_CLIENT`

BOSH client that the `bosh` CLI signs in as

`admin`

Secret of the BOSH client

`<bosh-client-secret>`

`BOSH_CA_CERT`

Path to the BOSH CA certificate on the host

`/root/root_ca_certificate`

`BOSH_ENVIRONMENT`

BOSH director environment

`bosh.corp.local`

Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) for the roles and scopes these users need.
* * *

## MethodsDirect link to heading(methods)

The fault injector reads Cloud Foundry and BOSH credentials from one of three places on the chaos infrastructure host.

Method

When to use it

How to configure

Credentials file \(recommended\)

Most setups. One file holds every key, and it takes precedence over the other methods.

Write the keys to `/etc/linux-chaos-infrastructure/cf.env`

Environment variables

The host already sets Cloud Foundry variables for other tools

Export the variables in the environment of the chaos infrastructure service

Configuration file

You manage host configuration as YAML

Write the keys to `/etc/linux-chaos-infrastructure/cf-fault-injector.yaml`

When a key is set in more than one place, the fault injector uses the first it finds, in this order:
1. `/etc/linux-chaos-infrastructure/cf.env`
2. Environment variables
3. `/etc/linux-chaos-infrastructure/cf-fault-injector.yaml`

Create `/etc/linux-chaos-infrastructure/cf.env` on the chaos infrastructure host. Leave out the `BOSH_*` lines when you run only CF app stop and CF app route unmap.

Set these variables in the environment of the chaos infrastructure service. Two names differ from the credentials file: the user and password are `USERNAME` and `PASSWORD`, without the `CF_` prefix.

Credentials file key

Environment variable

Create `/etc/linux-chaos-infrastructure/cf-fault-injector.yaml` on the chaos infrastructure host. Leave out the `bosh-*` keys when you run only CF app stop and CF app route unmap.
* * *

## vSphere credentialsDirect link to heading(vsphere-credentials)

Set these only when Cloud Foundry runs on vSphere and a fault sets `faultInjectorLocation` to `vSphere`, so the fault injector runs on a vSphere VM. Write them to `/etc/linux-chaos-infrastructure/vsphere.env` on the chaos infrastructure host.

`GOVC_URL`

vSphere endpoint

`192.168.214.244`

`GOVC_USERNAME`

vSphere user

`GOVC_PASSWORD`

Password of the vSphere user

`GOVC_INSECURE`

Skip SSL validation for `govc` commands

`true`

`VM_NAME`

Name of the vSphere VM where the fault injector is installed

`cf-vm`

`VM_USERNAME`

Guest user on that VM

`root`

`VM_PASSWORD`

Password of the guest user
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A Cloud Foundry fault ignores the credentials I exported

`/etc/linux-chaos-infrastructure/cf.env` takes precedence over environment variables. Remove the key from the file, or set the right value there. When you use environment variables, set `USERNAME` and `PASSWORD`, not `CF_USERNAME` and `CF_PASSWORD`.

A Cloud Foundry fault fails with a UAA token error

Check that `UAA_SERVER_ENDPOINT` points at the UAA server of the same deployment as `CF_API_ENDPOINT`. Run `cf api <cf-api-endpoint>` and then `cf login -u <cf-username>` on the chaos infrastructure host to confirm the credentials work.

A fault with faultInjectorLocation set to vSphere cannot reach the fault injector VM

Check that `/etc/linux-chaos-infrastructure/vsphere.env` exists, that `VM_NAME` matches the VM name in vCenter, and that `GOVC_URL` is reachable from the chaos infrastructure host. Set `GOVC_INSECURE` to `true` when vCenter uses a self-signed certificate.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) to grant the roles and scopes these users need.
- Go to [Cloud Foundry](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry.md) to choose a fault.

| [Previous Cloud Foundry](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry.md) | [Next Cloud Foundry Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) |

Last updated 12 days ago

Was this helpful?
/etc/linux-chaos-infrastructure/cf.env

```
CF_API_ENDPOINT=<cf-api-endpoint>
CF_USERNAME=<cf-username>
CF_PASSWORD=<cf-password>
UAA_SERVER_ENDPOINT=<uaa-server-endpoint>
BOSH_CLIENT=<bosh-client>
BOSH_CLIENT_SECRET=<bosh-client-secret>
BOSH_CA_CERT=<path-to-bosh-ca-cert>
BOSH_ENVIRONMENT=<bosh-environment>
```
/etc/linux-chaos-infrastructure/cf-fault-injector.yaml

```
cf-api-endpoint: <cf-api-endpoint>
username: <cf-username>
password: <cf-password>
uaa-server-endpoint: <uaa-server-endpoint>
bosh-client: <bosh-client>
bosh-client-secret: <bosh-client-secret>
bosh-ca-cert: <path-to-bosh-ca-cert>
bosh-environment: <bosh-environment>
```
/etc/linux-chaos-infrastructure/vsphere.env

```html
GOVC_URL=<vcenter-endpoint>
GOVC_USERNAME=<vsphere-username>
GOVC_PASSWORD=<vsphere-password>
GOVC_INSECURE=<true-or-false>
VM_NAME=<fault-injector-vm>
VM_USERNAME=<guest-username>
VM_PASSWORD=<guest-password>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Cloud Foundry faults read their credentials on the host where the Linux chaos infrastructure runs, not from Harness secrets. The fault injector signs in to the Cloud Foundry API with these credentials, to the BOSH director for app instance and JVM faults, and to vSphere when the fault injector runs on a vSphere VM.