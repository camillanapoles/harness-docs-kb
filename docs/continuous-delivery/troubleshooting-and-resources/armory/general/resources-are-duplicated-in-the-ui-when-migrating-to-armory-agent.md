---
title: "resources-are-duplicated-in-the-ui-when-migrating-to-armory-agent"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/resources-are-duplicated-in-the-ui-when-migrating-to-armory-agent.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Admins and users may notice that after deploying Armory Agent, as a part of the process, customers will need to then remove the previous accounts set up in Clouddriver. After removing the accounts from Clouddriver, resources appear duplicated on Deck. The UI would show something similar to the following example:

In this case, nothing was changed on the Kubernetes clusters, and the resources present are the same.

### CauseDirect link to heading(cause)

Spinnaker would normally clean up any caching issues of unknown objects periodically as noted on these [OSS docs](https://spinnaker.io/docs/setup/productionize/persistence/clouddriver-sql/#configure-clouddriver-to-use-mysql)However, this issue is a known symptom where Spinnaker not performing a refresh of its cache. As a result, the previous settings that were in Clouddriver and the cached values will remain even after migrating the Kubernetes accounts from Clouddriver to Agent. The objects are persisted in the both old and the new cache of Clouddriver.

| [Previous Resource requests on custom stages does not work- Error- got "map", expected "string"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/resource-requests-on-custom-stages-does-not-work-error-got-map-expected-string.md) | [Next Restarting Spinnaker Unexpectedly Triggers Many Jenkins Jobs when using Redis](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/restarting-spinnaker-unexpectedly-triggers-many-jenkins-jobs-when-using-redis.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.