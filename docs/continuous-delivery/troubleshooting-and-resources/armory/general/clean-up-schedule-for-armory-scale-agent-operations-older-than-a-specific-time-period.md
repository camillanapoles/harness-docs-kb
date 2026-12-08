---
title: "clean-up-schedule-for-armory-scale-agent-operations-older-than-a-specific-time-period"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/clean-up-schedule-for-armory-scale-agent-operations-older-than-a-specific-time-period.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

As the number of Armory Agent deployments increases, admins will want to consider setting up a purge or clean-up schedule for older operations. This schedule will help avoid tables growing without controls. The historical record of executed operations is kept in the `kubesvc_ops_history` table. As the number of deployments increases and as Agents scale, Admins will notice that the table `kubesvc_ops_history` will continue to grow. A purge schedule will help maintain the size of the table. The Armory Agent plugin automatically handles this through the configuration below

### PrerequisitesDirect link to heading(prerequisites)

Armory Enterprise Spinnaker with Armory Agent for Kubernetes enabled.

### InstructionsDirect link to heading(instructions)

To delete the operations older than a particular period regularly without any manual intervention, admins can use the below configurations. Please note that the below configurations are optional by default, and will not be set unless admins do so.

**Purge the operations older than a Specific \# of Weeks**

Admins can set a clean-up period in `number of weeks` by making the following change in the configuration. Any operation older than the specified weeks in the database table `kubesvc_ops_history` would be purged automatically kubesvc: jobs.operation-history.purge.weeks: 1

**Frequency of the purge process**

Admins can also set a clean-up period based in a `spring cron expression.` A `spring cron expression` can be supplied to the configuration as shown in the example below kubesvc: jobs.operation-history.purge.cron: 0 0 0 \* \* 0 For help defining `cron expressions`, please visit: [https://en.wikipedia.org/wiki/Cron\#CRON\_expression](https://en.wikipedia.org/wiki/Cron#CRON_expression) For the complete list of configurations on the Agent plugin, please refer [https://docs.armory.io/armory-enterprise/armory-agent/advanced-config/agent-plugin-options/](https://docs.armory.io/armory-enterprise/armory-agent/advanced-config/agent-plugin-options/)

| [Previous Changing Timeouts for Spinnaker Services Using okHTTP \(Java Services\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/changing-timeouts-for-spinnaker-services-using-okhttp-java-services.md) | [Next Cloud provider account disappearing from Spinnaker UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/cloud-provider-account-disappearing-from-spinnaker-ui.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.