---
title: "docker-binding-to-matching-repositories-breaking-pipelines"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/docker-binding-to-matching-repositories-breaking-pipelines.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

A pipeline may break due to Spinnaker ignoring any matching image artifacts available in the pipeline. Spinnaker instead uses the tag specified in the manifest image.

### CauseDirect link to heading(cause)

Since the merge of [PR \#4874](https://github.com/spinnaker/clouddriver/pull/4874), Clouddriver will now bind all Docker artifacts based on ***repo name***, not ***repo\+image***. This may break any non-trivial Kubernetes pipelines, especially anything with a Canary deployment. The current behavior is that Spinnaker will end up binding a random assortment of Docker images, depending on an unknown precedence order.

| [Previous Disabling TLS 1.1 in Spinnaker and Specifying the Protocols to be used](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/disabling-tls-1-1-in-spinnaker-and-specifying-the-protocols-to-be-used.md) | [Next Dynamics Accounts with GitHub Cannot Use Token](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dynamics-accounts-with-github-cannot-use-token.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.