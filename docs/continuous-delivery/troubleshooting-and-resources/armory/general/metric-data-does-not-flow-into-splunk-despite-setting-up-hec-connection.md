---
title: "metric-data-does-not-flow-into-splunk-despite-setting-up-hec-connection"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/metric-data-does-not-flow-into-splunk-despite-setting-up-hec-connection.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers setting up an HEC connection [https://docs.splunk.com/Documentation/Splunk/8.2.4/Data/UsetheHTTPEventCollector](https://docs.splunk.com/Documentation/Splunk/8.2.4/Data/UsetheHTTPEventCollector) with Spinnaker Logging may encounter an issue where data is not being pushed to the connector

### CauseDirect link to heading(cause)

HEC connector with default ports uses 8088 or 8089 depending on the Splunk version by default. This will happen if you do not configure a TCP listener, and can cause issues in Splunk with attaining data if the port is already in use

| [Previous Maximum Call Stack Size Exceeded Error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/maximum-call-stack-size-exceeded-error.md) | [Next Migrate Clouddriver's Redis To Its Own Instance](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/migrate-clouddrivers-redis-to-its-own-instance.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.