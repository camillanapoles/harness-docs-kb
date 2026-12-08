---
title: "prometheus-canary-integration"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/prometheus-canary-integration.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### Enable and Configure Kayenta and Metrics:Direct link to heading(enable-and-configure-kayenta-and-metrics)

hal config canary enable hal config canary edit --default-metrics-store prometheus hal config canary prometheus enable hal config canary prometheus account addprometheus --base-url //base url looks like http://prometheus-operator-prometheus.monitor.svc.cluster.local hal config metric-stores prometheus hal config canary aws enable hal config canary aws account add ACCOUNT --bucket //optionally set aws credentials if kubernetes node has no access to S3 hal config canary aws edit --s3-enabled true

Note it's mandatory to setup the AWS S3 bucket account or similar.Now you need to Create a Canary Config

### Create a Canary Config:Direct link to heading(create-a-canary-config)

Notice the template query where we use `${location}` and `${scope}` and a Pipeline with a Canary Stage.In our queries the Baseline/Canary and Baseline/Canary location values will be replaced in our template for the variables `${location}` and `${scope}`

| [Previous Producing Artifacts in the Webhook Stage](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/producing-artifacts-in-the-webhook-stage.md) | [Next Provide Logs from Pods to Armory Support for Troubleshooting Purposes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/provide-logs-from-pods-to-armory-support-for-troubleshooting-purposes.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In this example we are using the prometheus K8s operator