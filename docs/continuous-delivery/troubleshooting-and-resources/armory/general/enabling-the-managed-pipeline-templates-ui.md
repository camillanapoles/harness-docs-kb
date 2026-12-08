---
title: "enabling-the-managed-pipeline-templates-ui"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/enabling-the-managed-pipeline-templates-ui.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Armory Spinnaker 2.19\+ contains the latest version of Managed Pipeline Templates v2 \(MPTv2\), which is the default pipeline templating solution offered in OSS Spinnaker.Armory recommends using Armory’s Pipeline as Code feature instead of MPTv2 because it offers the following benefits:
- Integration with GitHub, GitLab and BitBucket enabling teams to store pipelines with application code\* Templates and access to the templates can be stored and managed separately from pipelines\* The ability to compose complex templates and pipelines from modules Note that Armory’s Pipeline as Code and the open source Managed Pipeline Templates are not integrated and do not work together.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

By default, the Managed Pipeline Template UI is disabled in Armory Spinnaker 2.19.5. Leaving the UI disabled maintains the same experience users had with Armory Spinnaker 2.18.x \(OSS 1.18.x\).If users want to enable the Managed Pipeline Templates UI, add the following to the Operator config:

apiVersion: spinnaker.armory.io/v1alpha2 kind: SpinnakerService metadata: name: spinnaker spec: spinnakerConfig: config: features: pipelineTemplates: true profiles: deck: settings-local.js: \| window.spinnakerSettings.feature.pipelineTemplates = true; window.spinnakerSettings.feature.managedPipelineTemplatesV2UI = true;

| [Previous Enabling Caching on Git Repos and Clearing Clouddriver Caching to Resolve Caching Issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enabling-caching-on-git-repos-and-clearing-clouddriver-caching-to-resolve-caching-issues.md) | [Next Error- Algorithm HmacPBESHA256 not available when Inserting TLS Certificates into Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/error-algorithm-hmacpbesha256-not-available-when-inserting-tls-certificates-into-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.