---
title: "echo-sends-duplicate-triggers"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/echo-sends-duplicate-triggers.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Echo may send out multiple triggers. This can lead to doubling the size of logs, or doubling alerts and can cause unnecessary slow downs as a result Applies to:Kubernetes V2Spinnaker with HA mode

### CauseDirect link to heading(cause)

Echo with replicas of more than 1 will have issues with duplicate triggers. Especially for CRON. This will happen with multiple replicas of Echo that haven't been configured with HA Mode to split them. This can cause further issues if other microservices aren't set up for HA mode as well.

| [Previous Dynamics Accounts with GitHub Cannot Use Token](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dynamics-accounts-with-github-cannot-use-token.md) | [Next ECS Deployment errors with "All server group names for cluster....are taken"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ecs-deployment-errors-with-all-server-group-names-for-cluster-are-taken.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.