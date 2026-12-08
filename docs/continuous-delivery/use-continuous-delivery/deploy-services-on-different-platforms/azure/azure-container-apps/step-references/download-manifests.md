---
title: "download-manifests"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/download-manifests.md
depth: 6
in_degree: 6
out_degree: 4
images_b64: 0
---
### Download ManifestsDirect link to heading(download-manifests)

The **Download Manifests** step downloads all manifest files specified in your service configuration and makes them available for subsequent deployment steps.

### What this step doesDirect link to heading(what-this-step-does)

The Download Manifests step performs the following operations:
- Fetches all manifest files configured in your service definition
- Downloads Azure Container Apps manifest from your configured manifest store \(Inline, Harness File Store, or Git\)
- Validates the YAML/JSON structure of the manifest
- Stages the manifest files in a temporary directory for use by subsequent deployment steps
- Makes manifests available at the path: `/harness/m1/`

This step is a prerequisite for all Azure Container Apps deployment steps, as it ensures that the deployment steps have access to the required configuration files.

### Step parametersDirect link to heading(step-parameters)

Parameter

Description

Required

**Name**

Display name for the step \(default: **DownloadManifests**\)

No

**Timeout**

Maximum time allowed for downloading manifests \(default: `10m`\)

There are no additional configuration parameters required for this step. The step automatically downloads all manifests configured in your service definition.

### OutputDirect link to heading(output)

The step creates manifest files in the `/harness/m1/` directory, which subsequent steps use to access the Azure Container Apps configuration.

**Example output:**

The `acaManifest` file contains your Azure Container Apps manifest content and is referenced by subsequent deployment steps.

### Usage in pipelineDirect link to heading(usage-in-pipeline)

The Download Manifests step should be the first step in your Azure Container Apps deployment step group. It must execute before any other Azure Container Apps steps that require access to the manifest configuration.

### YAML exampleDirect link to heading(yaml-example)

### Related resourcesDirect link to heading(related-resources)
- [Configure Service and Environment](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/configure-service-environment.md)
- [Harness File Store](../../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/add-inline-manifests-using-file-store.md)

| [Previous Step References](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references.md) | [Next Azure Container Apps Prepare Rollback Data](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/prepare-rollback-data.md) |

Last updated 1 month ago

Was this helpful?
```
Download Path:  /harness/m1

Creating file : /harness/m1/acaManifest
```
```
- step:
  type: DownloadManifests
  name: DownloadManifests
  identifier: DownloadManifests
  spec: {}
  timeout: 10m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.