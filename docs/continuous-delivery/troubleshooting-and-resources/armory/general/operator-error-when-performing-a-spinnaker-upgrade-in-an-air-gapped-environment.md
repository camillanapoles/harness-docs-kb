---
title: "operator-error-when-performing-a-spinnaker-upgrade-in-an-air-gapped-environment"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/operator-error-when-performing-a-spinnaker-upgrade-in-an-air-gapped-environment.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When upgrading Spinnaker's version in an air-gapped environment using a pull-through repository, a user may come across the following error in the Operator logs:

```
"{"level":"error","ts":1641324429.9751217,"logger":"controller-runtime.controller","msg":"Reconciler error","controller":"spinnakerservice-controller","request":"spinnaker-service/spinnaker","error":"Unable to retrieve profile \"settings.js\": Error reading contents of S3 using AWS SDK. Region: , Bucket: , Object: profiles/deck//settings.js. Check connectivity and permissions to that bucket. Error: com.amazonaws.services.s3.model.AmazonS3Exception: The specified key does not exist. (Service: Amazon S3; Status Code: 404; Error Code: NoSuchKey; Request "
```
### CauseDirect link to heading(cause)

Since the error hints at missing files, the pull-through repository might not be up to date with the latest artifacts from Armory's official repo.

| [Previous Operator cannot connect to Halyard due to a TCP timeout](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/operator-cannot-connect-to-halyard-due-to-a-tcp-timeout.md) | [Next Operator is throwing error message about modified object](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/operator-is-throwing-error-message-about-modified-object.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.