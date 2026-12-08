---
title: "authentication"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md
depth: 4
in_degree: 17
out_degree: 6
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **vCenter user:** A vCenter user mapped to the chaos role. Go to for the privileges.
- **Guest user for Linux VM faults:** A user on each target guest with the rights the fault needs. Go to for each fault.
- **Secret access:** You can create secrets in the Harness project that runs the experiments.
* * *

## Credentials each fault usesDirect link to heading(credentials-each-fault-uses)

Faults

vCenter

Guest OS

[Linux VM faults](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux.md)

`GOVC_URL`, `GOVC_USERNAME`, `GOVC_PASSWORD`, and optionally `GOVC_INSECURE`

`VM_USER_NAME` and `VM_PASSWORD`

[VMware VM power off by name](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff-by-name.md)

None

[VMware VM power off](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff.md)

`VCENTER_SERVER`, `VCENTER_USERNAME`, and `VCENTER_PASSWORD`
* * *

## Credential setupDirect link to heading(credential-setup)

1

**Create the text secrets**

In Harness, go to **Project Settings** > **Secrets** > **New Secret** > **Text**, and create a secret for each password: the vCenter password, and for Linux VM faults the guest password. Go to [Add and reference text secrets](../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) for the details.

2

**Reference the secrets on the fault**

When you add the fault to an experiment in Chaos Studio, set the password tunables \(`GOVC_PASSWORD`, `VCENTER_PASSWORD`, or `VM_PASSWORD`\) to the secret identifiers. Set the URL and user name tunables directly, or as secrets if your policy requires it.

3

**Trust the vCenter certificate**

The faults verify the vCenter TLS certificate. If vCenter uses a self-signed certificate, set `GOVC_INSECURE` to `true` on faults that support it, until the certificate is trusted. Do not leave it set in production.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A VMware fault fails with "Cannot complete login due to an incorrect user name or password"

vCenter rejected the credentials. Check that the secret holds the current password, and that the user name includes its domain, for example `chaos-user@vsphere.local`.

A Linux VM fault fails with InvalidGuestLogin

The guest rejected `VM_USER_NAME` or `VM_PASSWORD`. Check that the user exists on the guest and that the secret holds its current password. Guest Operations need password authentication; SSH keys are not used.

A VMware fault fails with an x509 certificate error

The vCenter certificate is self-signed or issued by a CA the chaos infrastructure does not trust. Add the CA to the trust store, or set `GOVC_INSECURE` to `true` on faults that support it.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [VMware fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) to set up the vCenter role.
- Go to [VMware](../../../../resilience-testing/chaos-testing/chaos-faults/vmware.md) to choose a fault.

| [Previous VMware](../../../../resilience-testing/chaos-testing/chaos-faults/vmware.md) | [Next VMware Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware faults sign in to vCenter, and Linux VM faults also sign in to the guest OS. Store each password as a Harness text secret and reference it on the fault, so no password is written into the experiment. The vCenter user needs the role in [VMware fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).