---
title: "facing-400-error-while-saving-canary-configuration"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/facing-400-error-while-saving-canary-configuration.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After enabling the **Kayenta** service in Armory, users face an issue where if adding a Canary config, it cannot be saved, as the following error message appears: `The was an error saving your config: 400` As seen in the following screenshot:

### CauseDirect link to heading(cause)

Currently, Armory Spinnaker supports Canary service integration including **AWS, Google, New Relic, Prometheus, Datadog, and SignalFX**. Before using the Canary analysis service in Armory, at least *one metrics service must be configured, along with at least one storage service*. The most common setup is to have one metrics service configured and one storage service \(e.g. S3, GCS, etc\) configured.

| [Previous External Accounts Plugin will not recover after a failure.](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/external-accounts-plugin-will-not-recover-after-a-failure.md) | [Next Facing Throttling Issues when Deploying Cloud Services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/facing-throttling-issues-when-deploying-cloud-services.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.