---
title: "configure-image-tags-for-scs-plugins"
path: /software-supply-chain-assurance/troubleshooting-and-resources/settings-1/configure-image-tags-for-scs-plugins.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
### Harness SCS image pullsDirect link to heading(harness-scs-image-pulls)

By default, when SCS pipeline runs, the Harness Delegate uses a Docker connector to make an anonymous outbound connection to pull the Harness SCS images from the public container registry where they are stored.

#### Configure image pulls from a private registryDirect link to heading(configure-image-pulls-from-a-private-registry)

Harness SCS images are stored in a public container registry. If you do not want to pull the images directly from the public registry, you can pull Harness SCS images from your own private registry.

Below are the supported plugin images and their tags:

```
{

 "sscaOrchestrationTag": "harness/ssca-plugin",
 "sscaEnforcementTag": "harness/ssca-plugin",
 "sscaArtifactSigningTag": "harness/ssca-artifact-signing-plugin",
 "sscaArtifactVerificationTag": "harness/ssca-artifact-signing-plugin",
 "sscaCdxgenOrchestrationTag": "harness/ssca-cdxgen-plugin",
 "slsaVerificationTag": "harness/slsa-plugin",
 "sscaComplianceTag": "harness/ssca-compliane-plugin",
 "provenanceTag": "harness/slsa-plugin"
}
```
#### Curl command to update the plugin versions of SCS stepsDirect link to heading(curl-command-to-update-the-plugin-versions-of-scs-steps)

Use the curl command below to update the plugin version. Make sure to provide the account ID, `x-api-key`, and infrastructure type \(based on whether it is K8s or VM\).

#### Curl command to revert the plugin versions of SCS stepsDirect link to heading(curl-command-to-revert-the-plugin-versions-of-scs-steps)

Use the curl command below to revert the plugin version. Make sure to provide the account ID, `x-api-key`, and infrastructure type \(based on whether it is K8s or VM\).

### Next stepsDirect link to heading(next-steps)
- [Default settings](../../../software-supply-chain-assurance/troubleshooting-and-resources/settings-1/default-settings.md): Configure account, organization, and project level SCS settings.
- [Manage SCS access control with RBAC](../../../software-supply-chain-assurance/troubleshooting-and-resources/settings-1/rbac.md): Configure roles and permissions for SCS resources.

[Previous RBAC](../../../software-supply-chain-assurance/troubleshooting-and-resources/settings-1/rbac.md)

Last updated 1 month ago

Was this helpful?
```bash
curl --location 'https://app.harness.io/gateway/ci/execution-config/update-config?accountIdentifier=<accountId>&infra=K8' \
--header 'X-API-KEY: <x-api-key>' \
--header 'Content-Type: application/json' \
--data '[
  {
    "field": "sscaOrchestrationTag",
    "value": "harness/ssca-plugin:0.49.1"
  },
  {
    "field": "sscaEnforcementTag",
    "value": "harness/ssca-plugin:0.49.1"
  },
  {
    "field": "sscaCdxgenOrchestrationTag",
    "value": "harness/ssca-cdxgen-plugin:0.49.1"
  },
  {
    "field": "provenanceTag",
    "value": "harness/slsa-plugin:0.49.1"
  },
  {
    "field": "slsaVerificationTag",
    "value": "harness/slsa-plugin:0.49.1"
  },
  {
    "field": "sscaComplianceTag",
    "value": "harness/ssca-compliance-plugin:0.49.1"
  },
  {
    "field": "sscaArtifactSigningTag",
    "value": "harness/ssca-artifact-signing-plugin:0.49.1"
  },
  {
    "field": "sscaArtifactVerificationTag",
    "value": "harness/ssca-artifact-signing-plugin:0.49.1"
  }
]'
```
```bash
curl --location 'https://app.harness.io/gateway/ci/execution-config/reset-config?accountIdentifier=accountId&infra=K8' \
--header 'X-API-KEY: pat' \
--header 'Content-Type: application/json' \
--data '[
  {
    "field": "sscaOrchestrationTag"
  },
  {
    "field": "sscaEnforcementTag"
  },
  {
    "field": "sscaCdxgenOrchestrationTag"
  },
  {
    "field": "provenanceTag"
  },
  {
    "field": "slsaVerificationTag"
  },
  {
    "field": "sscaArtifactSigningTag"
  },
  {
    "field": "sscaArtifactVerificationTag"
  },
  {
    "field": "sscaComplianceTag"
  }
]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When a Harness SCS pipeline starts, an **Initialize** step runs automatically before any other steps in the stage. This step sets up the environment and pulls the required Harness SCS images. By default, images are pulled from Docker Hub, but you can configure your pipeline to use images from the [Harness project on Google Artifact Registry](https://console.cloud.google.com/artifacts/docker/gar-prod-setup/us/harness-public?invt=Ab4G7w&inv=1) or the [Harness ECR public gallery](https://gallery.ecr.aws/harness), depending on how you configure your accounts and pipelines to connect to the [Harness container registry](../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/connect-to-harness-container-image-registry-using-docker-connector.md).