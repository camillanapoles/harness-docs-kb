---
title: "dinghy-crashing-for-customers-using-2-24-plus-when-customers-are-using-a-custom-endpoint"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-crashing-for-customers-using-2-24-plus-when-customers-are-using-a-custom-endpoint.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers using a Custom Endpoint are seeing crashes occur using 2.24\+. Upon observing the Dinghy logs, there is a notification that the service is attempting to reach out to `api.github.com` instead of the set custom endpoint. Below is an example of such an error `2021/05/09 04:51:01 POST https://api.github.com/repos/armory-test/dinghy-test/commits/9999xx999x9xx9xxx9xx99x99x99xx99x9x99xx9/comments: 401 Bad credentials []`

### CauseDirect link to heading(cause)

As of 2.24.x, a change was made to push comments on Dinghy outputs back into the comment of the PR. This is a part of the notifications setting that was added to Dinghy to allow for more robust and detailed information about the results from a PR commit. Currently, the notification only supports using Github Cloud, using the `api.github.com` endpoint, and does not account for custom endpoints

| [Previous Dinghy cannot self-reference Pipelines created in the same Dinghyfile using PipelineID](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-cannot-self-reference-pipelines-created-in-the-same-dinghyfile-using-pipelineid.md) | [Next Dinghy Crashloop When Using Redis \(Loss of connectivity/Loss of relationship\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-crashloop-when-using-redis-loss-of-connectivity-loss-of-relationship.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.