---
title: "smp"
path: /infrastructure-as-code-management/platform/platform-integrations/smp.md
depth: 3
in_degree: 2
out_degree: 5
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Make sure your SMP deployment is installed with the latest version of the Helm chart. Follow the [SMP installation instructions](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/upgrade-helm-chart.md).

You’ll also need:
- A valid IaCM Enterprise or Trial license.
- Access to your Harness deployment values.
- Ability to set feature flags and override container images.

Go to [SMP basic configuration](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-basic-configuration.md) or contact [Harness Support](mailto:support@harness.io) for help retrieving your prerequisites.
* * *

## Enable IaCM in values.yamlDirect link to heading(enable-iacm-in-valuesyaml)

In your `values.yaml`, add the following to enable the IaCM module:

```
global:
 iacm:
  enabled: true
```
**SMP INSTALLATION EXAMPLE**

Go to for an example of a `values.yaml` file.

### Update your licenseDirect link to heading(update-your-license)

Replace your existing license with one that includes IaCM \(Enterprise or Trial\). Update this block in your values.yaml:

You can request a new license from your Harness support representative.

### Add required feature flagsDirect link to heading(add-required-feature-flags)

Include the following feature flags to enable IaCM capabilities. These may become default in future releases.

### Use a custom image for IaCM steps \(Airgapped workaround\)Direct link to heading(use-a-custom-image-for-iacm-steps-airgapped-workaround)

If your environment blocks external network access, the default pipeline step images may fail when trying to download your [OpenTofu](https://opentofu.org/) or Terraform binary.

To resolve this:
1. Build a custom version of the `plugins/harness_terraform` image with the required terraform binary embedded.
2. Follow the steps in [custom images](../../../infrastructure-as-code-management/platform/iacm-pipelines/plugin-images.md) to configure the `iacm-manager` to use your image.

## Next stepsDirect link to heading(next-steps)

Once your SMP deployment is configured, return to the [IaCM Get Started](../../../infrastructure-as-code-management/new-to-iacm/get-started.md) guide to connect a repo, create a workspace, and build your first pipelines.

| [Previous Internal Developer Portal \(IDP\)](../../../infrastructure-as-code-management/platform/platform-integrations/idp-plugin.md) | [Next Terraform provider workspace data sources](../../../infrastructure-as-code-management/platform/platform-integrations/terraform-provider-workspace-data-sources.md) |

Last updated 1 month ago

Was this helpful?
```
global:
 ng: <insert your new license string>
```
```
platform:
 harness-manager:
  featureFlags:
   ADDITIONAL: "IACM_CLONE_SUBMODULES,IACM_WORKSPACE_SHA_CLONE,IACM_ENABLE_DEFAULT_PIPELINES,IACM_ENABLE_MODULE_REGISTRY"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**BETA STATUS**

IaCM is available on the Self-Managed Platform \(SMP\) as a **Beta** feature. While generally available for certain use cases, IaCM on SMP has a few important caveats:
- **Cost estimation is not currently supported**.
- **Airgapped environments may require additional configuration** to access providers and modules.