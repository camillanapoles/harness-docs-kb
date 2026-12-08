---
title: "opa-policies-not-working-after-spinnaker-upgrade"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/opa-policies-not-working-after-spinnaker-upgrade.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization may have issues after upgrading Spinnaker where Pipelines with OPA policies attached will fail to deploy. Below is an example of the sequence of events:
- An organization creates a policy and attaches it to a pipeline.Example - `"Every pipeline must have a XXXXXX component UUID".`\* The organization tries to modify this pipeline, but an error arises even if the change is valid on a previous version of Spinnaker.Example - Successful tests in 2.26.x may not succeed in 2.27.x\* After hitting the Save Changes button, Spinnaker shows a banner with:`"There was an error saving your pipeline: policy Every pipeline must have a XXXXXX component UUID.". Please refer to the attached file XXXXXX.rego to see the policy definition.` An organization may also see Gate logs containing an error message with: `com.netflix.spinnaker.gate.controllers.PipelineController$PipelineException.`

### CauseDirect link to heading(cause)

This error is caused by changes to the RegoScript data structure within OPA. For example, within Spinnaker 2.26.x, the `input.pipeline.expectedArtifacts` hierarchy was updated to exist under: `input.pipeline.any.expectedArtifacts` As a result, existing RegoScripts would need to be updated. Depending on the policies defined, customers may need to account for these changes with version upgrades.

| [Previous Obscuring Last Names in Public Articles and Cases - Internal Users](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/obscuring-last-names-in-public-articles-and-cases-internal-users.md) | [Next Opa Policy Deployment Error- Failed to shutdown server gracefully](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/opa-policy-deployment-error-failed-to-shutdown-server-gracefully.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.