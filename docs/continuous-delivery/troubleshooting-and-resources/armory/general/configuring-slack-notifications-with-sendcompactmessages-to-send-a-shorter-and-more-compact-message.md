---
title: "configuring-slack-notifications-with-sendcompactmessages-to-send-a-shorter-and-more-compact-message"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/configuring-slack-notifications-with-sendcompactmessages-to-send-a-shorter-and-more-compact-message.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

By default, Slack notifications are sent with a verbose message including details about the stage it was triggered from. This message can be unnecessarily detailed, especially if using a custom message. By enabling `sendCompactMessages` , a less verbose Slack message will be sent with only necessary information.

#### Without sendCompactMessages enabled:Direct link to heading(without-sendcompactmessages-enabled)
* * *

#### with sendCompactMessages enabled:Direct link to heading(with-sendcompactmessages-enabled)

### PrerequisitesDirect link to heading(prerequisites)

Slack notifications enabled: [https://docs.armory.io/armory-enterprise/armory-admin/notifications-slack-configure/](https://docs.armory.io/armory-enterprise/armory-admin/notifications-slack-configure/)

### InstructionsDirect link to heading(instructions)

In addition to the above Slack notifications configuration in `spec.spinnakerConfig.config.notifications.slack`, add the following to the Echo profile: apiVersion: spinnaker.armory.io/v1alpha2 kind: SpinnakerService metadata: name: spinnaker
spec: spinnakerConfig: profiles: echo: \# equivalent of echo-local.yml slack: sendCompactMessages: true

| [Previous Configuring Azure Named profiles with Terraformer](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/configuring-azure-named-profiles-with-terraformer.md) | [Next Configuring Spinnaker services to connect to Redis over mTLS](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/configuring-spinnaker-services-to-connect-to-redis-over-mtls.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.