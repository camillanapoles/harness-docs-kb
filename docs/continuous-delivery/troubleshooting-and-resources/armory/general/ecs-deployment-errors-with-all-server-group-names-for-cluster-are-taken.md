---
title: "ecs-deployment-errors-with-all-server-group-names-for-cluster-are-taken"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/ecs-deployment-errors-with-all-server-group-names-for-cluster-are-taken.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

A transient issue occurs with the ECS deployment stage, across multiple pipelines within the same application. This issue can occur even across different server group names. The following error is observed: `All server group names for cluster .....are taken.` `All server group names for cluster ...are taken.` The UI shows the following:

### CauseDirect link to heading(cause)

The issue is as a result of hitting a limit on the number of possible server group names in Spinnaker \(e.g. there may be over 1000 versions of a specific serverGroup\), and the `NameBuilder` that is capped at `1000`. [https://github.com/spinnaker/clouddriver/blob/01f415f318a15970729b4415167e64eafeca9593/clouddriver-core/src/main/groovy/com/netflix/spinnaker/clouddriver/helpers/AbstractServerGroupNameResolver.groovy\#L31](https://github.com/spinnaker/clouddriver/blob/01f415f318a15970729b4415167e64eafeca9593/clouddriver-core/src/main/groovy/com/netflix/spinnaker/clouddriver/helpers/AbstractServerGroupNameResolver.groovy#L31) It is very rare to hit this limit of 1000 ECS server groups within a cluster, and it does not impact every v2.24 environment.

| [Previous Echo Sends Duplicate Triggers](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/echo-sends-duplicate-triggers.md) | [Next ECS Deployment fails when using EXTERNAL launch type Task](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ecs-deployment-fails-when-using-external-launch-type-task.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.