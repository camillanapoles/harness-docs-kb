---
title: "infinite-ui-loop-save-changes-config-in-the-spinnaker-ui"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/infinite-ui-loop-save-changes-config-in-the-spinnaker-ui.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When trying to save a Canary Config JSON via the Spinnaker UI, the `Save Changes` button gets stuck in a loop after it is clicked.

### CauseDirect link to heading(cause)

The error occurs because the UI interface expects the `isNew: true` setting in the JSON file, Spinnaker cannot find it.

| [Previous Infinite Authentication Loop - User Initially Authenticate WIthout Issue, but Loops upon Timeout](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/infinite-authentication-loop-user-initially-authenticate-without-issue-but-loops-upon-timeout.md) | [Next Infrastructure Tab not Showing Correct Deployment Details](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/infrastructure-tab-not-showing-correct-deployment-details.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.