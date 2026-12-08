---
title: "using-find-artifacts-from-resource-manifest-overwrites-rendered-artifacts"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/using-find-artifacts-from-resource-manifest-overwrites-rendered-artifacts.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

This occurs when there is a pipeline that uses `Find Artifacts From Resource (Manifest)` to find details of the currently running deployment.However, when using the `Find Artifacts From Resource (Manifest)` stage, it overrides any pod images with the one that is currently in production. Example issue: [https://github.com/spinnaker/spinnaker/issues/6506](https://github.com/spinnaker/spinnaker/issues/6506)

### CauseDirect link to heading(cause)

There was no specification available to opt-out of this artifact binding. Without this, it will always bind the artifact by `default`.

| [Previous Using external artifacts as pipeline parameters](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/using-external-artifacts-as-pipeline-parameters.md) | [Next Using Openshift with Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/using-openshift-with-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.