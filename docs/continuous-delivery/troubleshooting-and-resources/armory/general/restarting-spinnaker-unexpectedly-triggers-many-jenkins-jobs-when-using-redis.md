---
title: "restarting-spinnaker-unexpectedly-triggers-many-jenkins-jobs-when-using-redis"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/restarting-spinnaker-unexpectedly-triggers-many-jenkins-jobs-when-using-redis.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When restarting Spinnaker, many unexpected Jenkins jobs are triggered. This process can cause a lot of unintended consequences for the environment. This issue occurs when the default Spinnaker Redis service and the Redis database and service are not persistent. \(e.g., The environment is not using an external Redis or RDS MySQL\)

### CauseDirect link to heading(cause)

If we use the default `spin-redis` service in SpinnakerService Custom Resource \(CR\), and the Redis service is not persisted. The Redis service will restart when Spinnaker restarts. As a consequence, the Jenkins jobs will be triggered, and this is by design. Restarting a setup with Redis configured in this way will also cause the loss of the execution data.

| [Previous Resources are duplicated in the UI when Migrating to Armory Agent](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/resources-are-duplicated-in-the-ui-when-migrating-to-armory-agent.md) | [Next Restrict Application Creation](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/restrict-application-creation.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.