---
title: "dinghy-will-fail-to-start-after-configuration"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-will-fail-to-start-after-configuration.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Dinghy will fail to start after a change in configuration fields. The Dinghy module will fail to load, and not provide an error which can lead to downtime.

### CauseDirect link to heading(cause)

Armory Engineering has uncovered an issue with config loading in Dinghy on versions >= 2.24.0. If an organization misconfigures Dinghy in an incompatible way \(e.g. providing a number value to a string config field\), the Dinghy Container will crash for an unexpected reason.

| [Previous Dinghy webhook shows an HTML response, rather than a JSON response](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-webhook-shows-an-html-response-rather-than-a-json-response.md) | [Next Dinghyfile updates do not trigger Slack notifications](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghyfile-updates-do-not-trigger-slack-notifications.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.