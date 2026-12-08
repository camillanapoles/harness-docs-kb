---
title: "unable-to-retrigger-a-an-existing-pipeline-from-spinnaker-ui"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-retrigger-a-an-existing-pipeline-from-spinnaker-ui.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Users may run into a situation where they may be unable to re-trigger a pipeline through the Spinnaker UI. It is noticed that the UI is not responsive when such pipelines are triggered.

### CauseDirect link to heading(cause)

An application in Armory Enterprise Spinnaker is created through one of the following methods
- Using Spinnaker UI where they create the application using the Deck web console.\* Invoke the Front50 API directly.\* Use Armory's Pipeline As Code feature \(Dinghy\). The ***Application names are generally expected to be with lowercase***. Even if they are to be created with uppercase through the UI, the Deck and the Gate Spinnaker services convert them to lowercase before they are persisted by Front50. However if the applications with their names in uppercase are created using Front50 API or Dinghy, they get persisted as they are without any validations or conversions. When pipelines belonging to such applications are triggered through the Spinnaker UI, it ***fails to find the application*** as the original application created is with uppercase.

| [Previous Unable to list kubernetes Endpoints in namespace when running clouddriver with Agent](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-list-kubernetes-endpoints-in-namespace-when-running-clouddriver-with-agent.md) | [Next Unable to see the accounts listed when using the App Engine plugin in a pipeline](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-see-the-accounts-listed-when-using-the-app-engine-plugin-in-a-pipeline.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.