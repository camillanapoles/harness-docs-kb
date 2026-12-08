---
title: "rosco-bakescompleted-seconds-count-metric-unavailable-in-prometheus"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/rosco-bakescompleted-seconds-count-metric-unavailable-in-prometheus.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After installing the Observability Plugin, the `bakesCompleted` metric set \(count, max & sum\) from Rosco is not displayed in Prometheus even though the Prometheus Targets screen shows that all pods being up and being scraped regularly. Port forwarding the Rosco pod and hitting the `/aop-prometheus` endpoint shows metrics are registered but not the `bakesCompleted` metrics set. The metrics are also not visible in Grafana.

### CauseDirect link to heading(cause)

For `Observability Plugin version v1.2.1` - A successful bake is required after plugin installation for the metric to be registered.

If `Observability plugin v1.2.0` is being used there is a [bug \(resolved in v1.2.1\)](https://github.com/armory-plugins/armory-observability-plugin/issues/26) that will prevent some metrics being displayed in Prometheus as well as the above.

| [Previous Restricting the user into specific namespace in EKS cluster](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/restricting-the-user-into-specific-namespace-in-eks-cluster.md) | [Next Rosco cannot set environment variables in Packer bakes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/rosco-cannot-set-environment-variables-in-packer-bakes.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.