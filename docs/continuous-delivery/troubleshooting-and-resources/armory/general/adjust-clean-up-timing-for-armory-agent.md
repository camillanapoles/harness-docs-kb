---
title: "adjust-clean-up-timing-for-armory-agent"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/adjust-clean-up-timing-for-armory-agent.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

After a set amount of time, if CloudDriver is unable to reach an Agent, it is deemed to be marked for cleanup. The cleanup timing may need to be adjusted Settings on CloudDriver can be adjusted to clean up missing / unreachable agents.

### PrerequisitesDirect link to heading(prerequisites)

Armory Agent should be [installed and configured](https://docs.armory.io/docs/armory-agent/)

### InstructionsDirect link to heading(instructions)

To make adjustments on the cleanup timing, the adjustment should be made to the `kubesvc.cache.accountCleanupFrequencySeconds` value in the Plugin adjustments. By default, the clean up frequency is set to 600 seconds \(10 minutes\)For further information on adjusting the value on the plugin, please refer to: [https://docs.armory.io/docs/armory-agent/agent-plugin-options/](https://docs.armory.io/docs/armory-agent/agent-plugin-options/)

| [Previous Adding Target Groups to the Deployment Pipeline in AWS by Using CloudFormation](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/adding-target-groups-to-the-deployment-pipeline-in-aws-by-using-cloudformation.md) | [Next Agent Deployment Error- exceptions.OperationTimedOutException- Timeout exceeded for operation](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/agent-deployment-error-exceptions-operationtimedoutexception-timeout-exceeded-for-operation.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.