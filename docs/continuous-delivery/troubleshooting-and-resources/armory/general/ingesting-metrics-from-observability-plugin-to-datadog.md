---
title: "ingesting-metrics-from-observability-plugin-to-datadog"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/ingesting-metrics-from-observability-plugin-to-datadog.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

With Spinnaker's changes in 2.20.x and above, the support for the existing monitoring sidecar for Spinnaker has decreased. Instead, Armory recommends installing the Observability Plugin in the environment to pull metrics directly from Spinnaker microservices. By negating the need for a sidecar, this change increases performance, reduces system load, and provides additional features such as metric filtering. While previous to v1.4.1, the Observability Plugin only natively supported NewRelic, and Prometheus metric formats, this has changed in v1.4.1. As of v1.4.1, customers can now connect Datadog directly to the Observability Plugin without needing to route data through Prometheus for ingestion.

### PrerequisitesDirect link to heading(prerequisites)

Admins should install the Observability Plugin >= v1.4.1 along with Datadog.[https://docs.armory.io/armory-enterprise/armory-admin/observe/observability-configure/](https://docs.armory.io/continuous-deployment/armory-admin/observe/observability-configure/)

### InstructionsDirect link to heading(instructions)

Administrators can now ingest metric information directly into Datadog. They can set up the observability plugin per the example shown in the Observability PlugIn `read.me` file. [https://github.com/armory-plugins/armory-observability-plugin\#condensed-datadog-example](https://github.com/armory-plugins/armory-observability-plugin#condensed-datadog-example)

| [Previous Ingesting AWS CloudFormation Templates Larger than 51200 Bytes as an Artifact](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ingesting-aws-cloudformation-templates-larger-than-51200-bytes-as-an-artifact.md) | [Next Initiated Login Does Not Work With SAML 2.0](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/initiated-login-does-not-work-with-saml-2-0.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.