---
title: "spinnaker-supports-kustomize-up-to-v385"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-supports-kustomize-up-to-v385.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When using `Kustomize` as the declared Render Engine, user may get exceptions as seen below:

`Exception ( Monitor Deploy ) The following required artifacts could not be bound: '[ArtifactKey(type=docker/image, name=250312325083.dkr.ecr.us-east-1.amazonaws.com/hive-won-airings, version=0.1.5, location=null, reference=250312325083.dkr.ecr.us-east-1.amazonaws.com/hive-won-airings:0.1.5)]'. Check that the Docker image name above matches the name used in the image field of your manifest. Failing the stage as this is likely a configuration error.`

### CauseDirect link to heading(cause)

The latest versions of `Kustomize`, for example, v4.5.5, etc., are not supported within in the cluster due to the mismatch with the API version declared.

| [Previous Spinnaker pipelines not displaying in Infrastructure tab](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-pipelines-not-displaying-in-infrastructure-tab.md) | [Next Spinnaker Timeout Issues with Scale Agent- Increasing gRPC Message Size](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-timeout-issues-with-scale-agent-increasing-grpc-message-size.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.