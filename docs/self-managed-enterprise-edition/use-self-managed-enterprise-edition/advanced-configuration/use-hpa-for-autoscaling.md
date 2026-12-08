---
title: "use-hpa-for-autoscaling"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/use-hpa-for-autoscaling.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Confirm you are running Harness Helm Chart version 0.23.0 or later before you configure autoscaling.

### Configure autoscaling for all servicesDirect link to heading(configure-autoscaling-for-all-services)

You can configure autoscaling for all services using the global override of helm chart.

```
global:
 autoscaling:
  enabled: true   # Enables autoscaling for all services
  minReplicas: 1   # Set minimum replicas for all services
  maxReplicas: 5   # Set maximum replicas for all services
  targetCPU: 80   # Set target CPU for all services
  targetMemory: 80  # Set target Memory for all services
```
### Configure autoscaling for selective servicesDirect link to heading(configure-autoscaling-for-selective-services)

If you want to change the autoscaling spec such as `minReplicas` for selective services, you can configure it like below.

The same applies for other spec fields `maxReplicas`, `targetCPU` and `targetMemory`.

### Configure autoscaling behaviour of selective servicesDirect link to heading(configure-autoscaling-behaviour-of-selective-services)

You can set autoscaling behaviour of services through their individual overrides. For eg., to set the scaleDown policy of ng-manager, you can configure it like below.

For details about the HPA behavior, go to its [official documentation](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/#configurable-scaling-behavior).

| [Previous Use external secrets for license values](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/use-external-secrets-for-license-values.md) | [Next Configure Image Digest](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/configure-image-digest.md) |

Last updated 1 month ago

Was this helpful?
```
global:
 autoscaling:
  enabled: true   # Disables autoscaling for all services
  minReplicas: 1   # Set minimum replicas for all services
  maxReplicas: 5   # Set maximum replicas for all services
  targetCPU: 80   # Set target CPU for all services
  targetMemory: 80  # Set target Memory for all services

platform:
 ng-manager:
  autoscaling:
   minReplicas: 3  # Takes precedence over global minReplicas
```
```
platform:
 ng-manager:
  autoscaling:
   behavior:
    scaleDown:
     policies:
     - type: Pods
      value: 4
      periodSeconds: 60
     - type: Percent
      value: 10
      periodSeconds: 60
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**NOTE**

This feature is available from Harness Helm Chart version 0.23.0.

By default, autoscaling is enabled for all services in Harness Helm Chart now.

You can set up autoscaling for harness workloads using [HorizontalPodAutoscaler](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/). Harness helm chart supports configuring HPA for either all services at once or for selective services.