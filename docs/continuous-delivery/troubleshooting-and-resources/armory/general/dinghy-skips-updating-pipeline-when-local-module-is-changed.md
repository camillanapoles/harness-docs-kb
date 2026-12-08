---
title: "dinghy-skips-updating-pipeline-when-local-module-is-changed"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-skips-updating-pipeline-when-local-module-is-changed.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When making a change to a local module on a repository, *but not the dingyfile itself* - Dinghy skips updating the pipeline because the dinghyfile was not changed.

### CauseDirect link to heading(cause)

This functionality is working as intended, as local\_modules are not expected to have parity with first-class modules.

| [Previous Dinghy 'roles' entry is not getting passed to actual Spinnaker Pipeline JSON](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-roles-entry-is-not-getting-passed-to-actual-spinnaker-pipeline-json.md) | [Next Dinghy Slack Notifications not working - java.lang.NoSuchMethodError- void org.jsoup](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-slack-notifications-not-working-java-lang-nosuchmethoderror-void-org-jsoup.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.