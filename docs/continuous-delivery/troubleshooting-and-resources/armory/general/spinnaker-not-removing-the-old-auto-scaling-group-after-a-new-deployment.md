---
title: "spinnaker-not-removing-the-old-auto-scaling-group-after-a-new-deployment"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-not-removing-the-old-auto-scaling-group-after-a-new-deployment.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers may find that there is a significant increase of the EC2 instances in some accounts. Upon further investigation, this can be attributed to Spinnaker not removing the old Auto Scaling Group after a new deployment. This results in the retention of a lot of versions for each service, and generates an increase in costs, greater pressure on services, and hitting API rate limits. In this example, the deployment timeout per pipeline is set for 30 minutes. In the UI in the Deploy Configurations for the Red/Black strategy, the option for "Rollback to previous server group if deployment fails" has been set as well:

### CauseDirect link to heading(cause)

What occurs is that the new server group fails to pass the health check. As a result, no rollback happens to a previous version, and the new version does not get deleted either. Spinnaker tries to restart the failing server\(s\) repeatedly. If the deployment is repeated again, with yet another failing version, server groups continue to be created. The environment then has numerous instances in AWS that are in a failing state. The Health checks for these instances show that the deployed ones fail, and are also restarted by Spinnaker. The logs show the following: `2021-09-14 14:20:52.665 WARN 1 --- [ handlers-15] c.n.s.o.c.t.i.WaitForUpInstancesTask : [integration.spinnaker@...... Short circuiting initial target capacity determination after 10 minutes (serverGroup: aws:....._orders-main-stage-v030, executionId: .......)` `Stage Deploy in ....... timed out after 30 minutes 6 seconds` After that the server is left unhealthy in the server group and does not get removed.

| [Previous Spinnaker Kubernetes V2 FAQs](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-kubernetes-v2-faqs.md) | [Next Spinnaker only supports unique account names across both AWS and ECS](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-only-supports-unique-account-names-across-both-aws-and-ecs.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.