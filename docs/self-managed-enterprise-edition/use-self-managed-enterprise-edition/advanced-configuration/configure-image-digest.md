---
title: "configure-image-digest"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/configure-image-digest.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
#### OverviewDirect link to heading(overview)

Container image digests are cryptographic hashes of an image's content, providing an immutable identifier for a specific version of an image. Unlike tags which can be moved or overwritten, digests ensure you are always deploying the exact same image content.

#### Configure image digest for all servicesDirect link to heading(configure-image-digest-for-all-services)

You can enable image digest for all services using the global override of helm chart.

```
global:
 preferDigest: true
```
#### Important noteDirect link to heading(important-note)

This feature will only work if default registry used is same as in helm charts. Mismatched digests will cause pull failures when `preferDigest: true` is enabled.

| [Previous Configure Autoscaling](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/use-hpa-for-autoscaling.md) | [Next Increase PV size for StatefulSets](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/increase-pv-size-statefulsets.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**NOTE:**

This feature is available from Harness Helm Chart version 0.27.0 By default, Harness Helm Chart uses image tags for all services. If an image digest is not available, the system automatically falls back to using image tags.

This topic describes how to configure Harness services to use image digests instead of tags for container images.