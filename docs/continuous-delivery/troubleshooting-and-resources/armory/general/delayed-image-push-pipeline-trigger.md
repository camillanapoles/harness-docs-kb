---
title: "delayed-image-push-pipeline-trigger"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/delayed-image-push-pipeline-trigger.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When pushing an image to a repository \(Artifactory, Docker, etc,\) to trigger a pipeline, the pipeline doesn't start until some time later.

### CauseDirect link to heading(cause)

There are too many images in the registry that Spinnaker is not able to cache.Essentially what happens is Spinnaker will need to take time to cache all of the images before determining if a particular image was pushed for the pipeline to trigger.

| [Previous Define Application attributes using Dinghy](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/define-application-attributes-using-dinghy.md) | [Next Delete Pipeline Executions in Redis](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/delete-pipeline-executions-in-redis.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.