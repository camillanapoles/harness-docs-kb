---
title: "monitored-deploy-rollout"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/monitored-deploy-rollout.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Monitored deploy strategy operated like **RollingRedBlack** with the addition that it allows for 3rd party service \(**DeploymentMonitor**\) to provide input into the progress of the deploy. After every step, Spinnaker will call into the DeploymentMonitor specified in the stage \(and configured in `orca.yml`\).The DeploymentMonitor can then perform analysis on the newly deployed instances and provide input on whether the deployment should continue or not.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

In order to use this feature, admins must have the config flag enabled as well as manually craft json for the deploy stage. Here is a link from OSS 1.17 when the strategy was introduced that references more of the code. [https://github.com/spinnaker/orca/commit/a1fb5283840caaee01a1bec8824053fcb70e6205](https://github.com/spinnaker/orca/commit/a1fb5283840caaee01a1bec8824053fcb70e6205)

| [Previous Missing Run As User field for triggers in Spinnaker UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/missing-run-as-user-field-for-triggers-in-spinnaker-ui.md) | [Next MySQL communication failure when using TLS1.1](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/mysql-communication-failure-when-using-tls1-1.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.