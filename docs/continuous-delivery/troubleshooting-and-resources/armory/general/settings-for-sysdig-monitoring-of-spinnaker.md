---
title: "settings-for-sysdig-monitoring-of-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/settings-for-sysdig-monitoring-of-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

When using SysDig, which is using Prometheus under the hood, for monitoring of Armory Spinnaker, there are a number of settings that need to be set to inform the SysDig agent how to communicate with the metrics endpoints of the services.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

After enabling Prometheus type monitoring \(metrics stores\), add these annotations to **each service** in the **service-settings** section/files: prometheus.io/scrape: 'true' prometheus.io/path: '/prometheus\_metrics' prometheus.io/port: 8008 These annotations should be applied to the pod annotations value in the service-settings for each service to be monitored per [https://spinnaker.io/reference/halyard/custom/\#podannotations-podlabels-and-servicelabels](https://spinnaker.io/docs/reference/halyard/custom/#podannotations-podlabels-and-servicelabels)This would result in a **service-settings** section/file similar to the following: kubernetes: podAnnotations: prometheus.io/scrape: 'true' prometheus.io/path: '/prometheus\_metrics' prometheus.io/port: 8008

| [Previous Setting up Logging without Tokens](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/setting-up-logging-without-tokens.md) | [Next Settings to integrate with Application LoadBalancer \(ALB\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/settings-to-integrate-with-application-loadbalancer-alb.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.