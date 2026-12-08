---
title: "facing-throttling-issues-when-deploying-cloud-services"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/facing-throttling-issues-when-deploying-cloud-services.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers can be facing throttling issues when deploying services to AWS Cloud. Throttling exception errors can be found in Spinnaker logs.Error example: `ERROR: Exception ( Monitor Deploy ) Rate exceeded (Service: AmazonElasticLoadBalancing; Status Code: 400; Error Code: Throttling; Request ID: 723d8890-d134-4744-b2ea-36dd5537e428)`

### CauseDirect link to heading(cause)

The polling can cause cloud providers, such as AWS, to throttle the requests on the account.If the environment has a large number of Auto-Scaling Groups and Elastic Load Balancers in the account or other services commonly querying the same APIs then it is expected to see throttling exceptions in the Spinnaker logs.

| [Previous Facing 400 Error while Saving Canary Configuration](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/facing-400-error-while-saving-canary-configuration.md) | [Next Failed to read manifest- "Exception \(Wait for Manifest to Stabilize. Unexpected Task Failure\)"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/failed-to-read-manifest-exception-wait-for-manifest-to-stabilize-unexpected-task-failure.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.