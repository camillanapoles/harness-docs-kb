---
title: "gcp-exception-wait-for-server-group-disabled-error-while-querying-target-pool-instance-health"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/gcp-exception-wait-for-server-group-disabled-error-while-querying-target-pool-instance-health.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When creating a cluster in GKE within a pipeline , users may look to deploy an image and then Destroy it to Disable it. When trying to run the stage `Destroy Server Group` with a GCP cluster, a time out is hit after `30 min` in the `Wait For Server Group Disabled` task. The following exception can be seen within the Spinnaker UI: Exception \( Wait For Server Group Disabled \) WaitForDisabledServerGroupTask of stage disableServerGroup timed out after 30 minutes 5 seconds. pausedDuration: 0 seconds, elapsedTime: 30 minutes 5 seconds, timeoutValue: 30 minutes

The `Task Status` shows that the `Wait for Server Group Disabled` takes the most time when taking a look at the individual task progression:

Admins will also see the following error in Clouddriver logs: `{"@timestamp":"2021-065-23T19:46:24.349+00:00","@version":1,"message":"Error while querying target pool instance health: The resource 'projects/.....' was not found",...":"com.netflix.spinnaker.clouddriver.google.provider.agent.GoogleNetworkLoadBalancerCachingAgent","thread_name":......","level":"ERROR","level_value":40000}`

### CauseDirect link to heading(cause)

Destroying server groups within GCP is not a supported workflow for Clouddriver.

| [Previous GCP error- code = PermissionDenied desc = Forbidden- HTTP status code 403; transport-](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/gcp-error-code-permissiondenied-desc-forbidden-http-status-code-403-transport.md) | [Next General Spinnaker Optimization Suggestions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/general-spinnaker-optimization-suggestions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.