---
title: "dinghy-slack-notifications-not-working-java-lang-nosuchmethoderror-void-org-jsoup"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-slack-notifications-not-working-java-lang-nosuchmethoderror-void-org-jsoup.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers may find that after upgrading to 2.27.x cannot get Slack Notifications even though it was working previously. This can occur, for example, after setting up [Slack notifications in Dinghy](https://docs.armory.io/continuous-deployment/armory-admin/dinghy-enable/#slack-notifications) Upon investigating Echo logs, customers may see the following error in Echo: `org.springframework.web.util.NestedServletException: Handler dispatch failed; nested exception is java.lang.NoSuchMethodError: 'void org.jsoup.select.NodeTraversor.(org.jsoup.select.NodeVisitor)'` with a further reference to: `Caused by: java.lang.NoSuchMethodError: 'void org.jsoup.select.NodeTraversor.(org.jsoup.select.NodeVisitor)'`

### CauseDirect link to heading(cause)

The issue was caused by recent upgrades to the `jinjava` package in Spinnaker, which caused an issue with a dependency in jsoup.

| [Previous Dinghy skips updating pipeline when local module is changed](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-skips-updating-pipeline-when-local-module-is-changed.md) | [Next Dinghy webhook shows an HTML response, rather than a JSON response](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-webhook-shows-an-html-response-rather-than-a-json-response.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.