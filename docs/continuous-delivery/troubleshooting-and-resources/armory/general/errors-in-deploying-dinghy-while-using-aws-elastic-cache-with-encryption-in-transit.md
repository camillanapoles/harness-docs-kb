---
title: "errors-in-deploying-dinghy-while-using-aws-elastic-cache-with-encryption-in-transit"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/errors-in-deploying-dinghy-while-using-aws-elastic-cache-with-encryption-in-transit.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When attempting to deploy Dinghy while using AWS elastic cache with ***encryption in transit***, the following error is seen `level=fatal msg="Redis Server at rediss:// could not be contacted: dial tcp: address rediss://: too many colons in address`

### CauseDirect link to heading(cause)

Currently, encryption over transit is not supported. Specifically, SSL secure connection \(rediss://\) is not supported, and as such the redis:// connection may be utilized.

| [Previous Errors don't propagate from child to parent pipelines if they occur in stages configured to "ignore](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/errors-dont-propagate-from-child-to-parent-pipelines.md) | [Next Errors Initializing and Starting Up Policy Engine \(Configuration Hints, Orca/CloudDriver/Front50\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/errors-initializing-and-starting-up-policy-engine-configuration-hints-orca-clouddriver-front50.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.