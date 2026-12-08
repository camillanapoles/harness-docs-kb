---
title: "migrate-clouddrivers-redis-to-its-own-instance"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/migrate-clouddrivers-redis-to-its-own-instance.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

- Take a snapshot of your existing Redis cluster\* Create a new cluster with the snapshot from the previous step. This will include all the keys from the previous cluster that you can clear out later.Configure Clouddriver to use the new cluster. In your `/opt/spinnaker/config/clouddriver-local.yml` add the following:

```
redis:
 connection: redis://${YOUR_REDIS_HOST}:6379​
```
- Redeploy your Spinnaker instance

| [Previous Metric data does not flow into Splunk despite setting up HEC Connection](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/metric-data-does-not-flow-into-splunk-despite-setting-up-hec-connection.md) | [Next Migrating from one cluster to another](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/migrating-from-one-cluster-to-another.md) |

Last updated 1 month ago

Was this helpful?