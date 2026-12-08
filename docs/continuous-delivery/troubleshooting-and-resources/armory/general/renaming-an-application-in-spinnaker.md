---
title: "renaming-an-application-in-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/renaming-an-application-in-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Question: Can I Rename An Application in Spinnaker? Answer: No, and yes. Can you, yes. Should you, no. The preferred approach is to create a new application and copy and paste your pipelines over from the other application. A primary reason of why not to rename the application is because Spinnaker names resources based on your application name. For example if you have a deployment stage, it will deploy the resources based on the application name. If you change the application name, there is a chance you could orphan those resources.

| [Previous Renaming a ConfigMap creates a new copy and does not delete the original](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/renaming-a-configmap-creates-a-new-copy-and-does-not-delete-the-original.md) | [Next Render and Validate Dinghy Pipelines with Armory CLI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/render-and-validate-dinghy-pipelines-with-armory-cli.md) |

Last updated 1 month ago

Was this helpful?