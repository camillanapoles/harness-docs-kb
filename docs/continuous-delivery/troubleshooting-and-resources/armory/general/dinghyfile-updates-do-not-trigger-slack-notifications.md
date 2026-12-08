---
title: "dinghyfile-updates-do-not-trigger-slack-notifications"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghyfile-updates-do-not-trigger-slack-notifications.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Dinghy has been configured to send pipeline update results to a Slack channel, but while updating the `dinghyfile` successfully creates pipeline changes - no notifications are being sent to the Slack channel.

### CauseDirect link to heading(cause)

Dinghy's Slack notifications do not send if Dinghy's notifications are not explicitly enabled. This was a result of some changes made to code once Github Notifications became an option for Dinghy. As a result, customers will need to ensure that Dinghy notifications are enabled before setting Slack notifications. Once enabled, customers will want to also consider if they want to explicitly turn off GitHub Notifications as by default, they will be enabled. For some customers, depending on the size of Dinghy's repository, it may be desirable to keep Github notifications turned off, as per [the possible High number of GitHub emails generated after every Dinghyfile update](https://support.armory.io/support?id=kb_article_view&sysparm_article=KB0010558).

| [Previous Dinghy will fail to start after configuration](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-will-fail-to-start-after-configuration.md) | [Next Dinghyfiles with defined Application Permissions fails to create/update pipelines \(Forbidden Error\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghyfiles-with-defined-application-permissions-fails-to-create-update-pipelines-forbidden-error.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.