---
title: "fips-compliant-installation"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/fips-compliant-installation.md
depth: 5
in_degree: 5
out_degree: 4
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Decide whether your environment requires FIPS mode, and confirm you can use Istio as the ingress type, before you enable it.

### Enable FIPS modeDirect link to heading(enabling-fips-mode)

Enable FIPS mode at install time by setting the ingress type to Istio and turning on the `fips` input.

FIPS mode requires **Istio** ingress. Reuse the same Istio scenario files from , and add FIPS in your base `override.yaml`:

```
cluster:
 tfi:
  ingressType: istio
  fips: true
```
FIPS mode requires **Istio** ingress. Reuse the same Istio scenario parameters from , and add `-i fips=true`:

```bash
./clustermgr install-pi \

 --dns <DNS> \

 --email <EMAIL> \

 --password '<PASSWORD>' \

 --version <WORKFLOW_VERSION> \

 -i ingressType=istio \

 -i fips=true
```
When Istio is deployed by the Harness SMP Operator, this sets the `COMPLIANCE_POLICY` environment variable on both `istiod` \(pilot\) and `istio-ingressgateway` pods. The default compliance policy is `fips-140-2`.

#### Override the compliance policyDirect link to heading(overriding-the-compliance-policy)

If your environment requires a standard other than the `fips-140-2` default, set the compliance policy explicitly.

Set a different compliance policy in `values.yaml`:

Pass the desired compliance policy:

Input

Helm value

clustermgr input

Default

Description

`fips`

`cluster.tfi.fips`

`false`

Enable FIPS-compliant mode

`fipsCompliancePolicy`

`cluster.tfi.fipsCompliancePolicy`

`-i fipsCompliancePolicy=<policy>`

`fips-140-2`

FIPS compliance policy for Istio components

Go to [Harness FIPS Overview](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-fips-overview.md) for details on FIPS compliance in Harness.

### TroubleshootingDirect link to heading(troubleshooting)

If FIPS mode does not enable correctly or Istio components fail to start, go to [Troubleshooting and support](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) to diagnose and resolve the issue.

| [Previous Discovery](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/discovery.md) | [Next Post-Installation Checks](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md) |

Last updated 1 month ago

Was this helpful?
```
cluster:
 tfi:
  fipsCompliancePolicy: fips-140-3
```
```bash
-i fipsCompliancePolicy=fips-140-3
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

FIPS-compliant mode configures Istio components to enforce FIPS cryptographic standards. This is required for deployments in regulated environments.

This topic covers how you enable FIPS mode with either helm or clustermgr, and how you override the default compliance policy.

**REVIEW BOTH CONSTRAINTS BEFORE YOU ENABLE FIPS**
- **Istio ingress is mandatory**: FIPS mode requires **Istio** as the ingress type. The default nginx ingress controller does not support FIPS-compliant operation.
- **Enablement is permanent**: Once FIPS mode is enabled \(`fips: true`\), reverting it to `false` is not supported.