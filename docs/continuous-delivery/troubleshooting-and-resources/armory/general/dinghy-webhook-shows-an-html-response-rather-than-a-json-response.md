---
title: "dinghy-webhook-shows-an-html-response-rather-than-a-json-response"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-webhook-shows-an-html-response-rather-than-a-json-response.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

A webhook set up in an organization to push events. A completion on a pull request for Github does not result in a Dinghy Event in the Armory Spinnaker UI as seen below:

It is expected that a JSON response would be provided, but instead, an HTML response is provided, like the example below:

### CauseDirect link to heading(cause)

This can be due to `webhook-auth` being active. Further information on utilizing Webhooks in Spinnaker Pipelines is available at: [https://docs.armory.io/docs/spinnaker-user-guides/webhooks/](https://docs.armory.io/continuous-deployment/spinnaker-user-guides/webhooks/)

| [Previous Dinghy Slack Notifications not working - java.lang.NoSuchMethodError- void org.jsoup](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-slack-notifications-not-working-java-lang-nosuchmethoderror-void-org-jsoup.md) | [Next Dinghy will fail to start after configuration](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-will-fail-to-start-after-configuration.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.