---
title: "pipeline-execution-error-service-selector-must-have-no-label-keys-matching-target-workload"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pipeline-execution-error-service-selector-must-have-no-label-keys-matching-target-workload.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After migrating Spinnaker to `2.24.x+` from a previous version, and upon utilizing the migrated pipelines from the previous version, the following error is observed at the Deploy stage: `"Service selector must have no label keys in common with target workload"` The UI shows the following:

### CauseDirect link to heading(cause)

This is resulting from the following caveat \([https://spinnaker.io/docs/guides/user/kubernetes-v2/traffic-management/\#caveats](https://spinnaker.io/docs/guides/user/kubernetes-v2/traffic-management/#caveats)\) and an issue impacting prior versions of Spinnaker \([https://github.com/spinnaker/clouddriver/pull/4504](https://github.com/spinnaker/clouddriver/pull/4504)\).

| [Previous Unable to pick up the CredentialsTypeProperties bean and map it to Customer ArtifactCredentials](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pick-up-credentialstypeproperties.md) | [Next Pipeline Randomly Cancelled](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pipeline-randomly-cancelled.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.