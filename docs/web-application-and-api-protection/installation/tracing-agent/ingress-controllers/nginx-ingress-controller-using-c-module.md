---
title: "nginx-ingress-controller-using-c-module"
path: /web-application-and-api-protection/installation/tracing-agent/ingress-controllers/nginx-ingress-controller-using-c-module.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## What is this about?Direct link to heading(what-is-this-about)

This topic explains how to instrument the Ingress-NGINX controller using Traceable’s native C\+\+ module. The module enables API observability and protection by injecting the required C\+\+ module into the Ingress-NGINX controller pods. This solution is designed for environments where Lua-based plugins are no longer supported.
* * *

## What problem does this solve?Direct link to heading(what-problem-does-this-solve)

The deprecation of Lua plugin support in recent Ingress-NGINX versions \(≥ 1.12.0\) breaks compatibility with older Traceable instrumentation methods. This module-based injection approach resolves that by:
- Ensuring instrumentation continues to work with updated NGINX versions.
- Supporting fine-grained resource and behavior control through Helm or Terraform values.
- Providing full observability via the Traceable Platform.
* * *

## Before you beginDirect link to heading(before-you-begin)

Ensure the following prerequisites are met before proceeding:

**Important:** The configuration options listed in this topic are part of the Traceable Platform Agent \(TPA\) Helm chart and Terraform module.

You must ensure that TPA is installed using one of the following methods:
- [Install via Helm](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm.md)
- [Install via Terraform](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/terraform.md)

Go to [Helm and Terraform values](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm-and-terraform-values.md) topic to learn about different Helm and Terraform values.
- **Ingress-NGINX version ≥ 1.12.0**.
- You have `kubectl` access with permissions to:
 - Label namespaces.
 - Patch deployments.
 - Restart deployments.
- Your deployment environment supports **init containers** and **ConfigMap-based configuration**.
- You have either:
 - Helm access to modify `values.yaml`, or
 - Terraform configuration control for deployment.
* * *

## Configuration stepsDirect link to heading(configuration-steps)

### Step 1: Label the namespace \(optional but recommended\)Direct link to heading(step-1-label-the-namespace-optional-but-recommended)

Apply a label to the namespace where Ingress-NGINX is deployed. This label signals Traceable’s injection mechanism to automatically inject the C\+\+ module into any matching pods within this namespace.

**What this does:**
This command adds a label named `traceableai-inject-nginx-cpp=enabled` to the `ingress-nginx` namespace. When this label is present, Traceable’s injection logic knows to target this namespace for instrumentation.

**Note**

If you prefer to control injection based on pod annotations or labels instead of namespace-wide injection, you can skip this step and configure the `matchSelectors` parameter \(see config table\).
* * *

### Step 2: Patch the ingress controller deploymentDirect link to heading(step-2-patch-the-ingress-controller-deployment)

Add a pod-level annotation to the Ingress-NGINX controller deployment to explicitly request injection of the Traceable C\+\+ module.

**Before proceeding to the next step:** Ensure that the Traceable Platform Agent \(TPA\) has been installed using one of the supported methods:

**What this does:**
This command adds an annotation to the pod template within the `ingress-nginx-controller` deployment. The annotation is:

This instructs the Traceable agent injector to inject the C\+\+ module into the pod during its next restart.

**Why patch instead of editing directly?**
Patching is a safer and quicker way to update specific parts of a Kubernetes object, especially in automated environments or CI/CD pipelines.
* * *

### Step 3: Restart the ingress controllerDirect link to heading(step-3-restart-the-ingress-controller)

Restart the Ingress-NGINX deployment to apply the annotation changes and trigger injection of the Traceable module.

**What this does:**
This command safely restarts all pods in the `ingress-nginx` deployment by triggering a rolling restart. Kubernetes will recreate the pods using the updated configuration \(which now includes the annotation and injection logic\).

A restart is required because changes to pod templates \(like annotations\) only apply to new pods. Existing pods must be restarted for changes to take effect.
* * *

## Helm and Terraform configuration optionsDirect link to heading(helm-and-terraform-configuration-options)

The following table lists configuration parameters for Helm \(`values.yaml`\) and Terraform \(`snake_case`\) to customize C\+\+ module behavior:

Helm Key

Terraform Key

Description

`injector.nginx_cpp.agent_version`

Version of the agent to be injected.

`injector.nginx_cpp.image_version`

Custom image version \(if not using the default\).

`injector.nginx_cpp.image_name`

`init` container image name.

`injector.nginx_cpp.config_map_name`

Name of the injector ConfigMap \(optional if using default\).

`injector.nginx_cpp.container_name`

Name of the container \(optional if using default\).

`injector.nginxCpp.initContainerResources.limits.cpu`

`injector.nginx_cpp.init_container_limits_cpu`

CPU limit for the `init` container.

`injector.nginxCpp.initContainerResources.limits.memory`

`injector.nginx_cpp.init_container_limits_memory`

Memory limit for the `init` container.

`injector.nginxCpp.initContainerResources.requests.cpu`

`injector.nginx_cpp.init_container_requests_cpu`

CPU request for the `init` container.

`injector.nginxCpp.initContainerResources.requests.memory`

`injector.nginx_cpp.init_container_requests_memory`

Memory request for the `init` container.

`injector.nginx_cpp.match_selectors`

List of match selectors if not using namespace labels.

`injector.nginx_cpp.config_service_name`

Name of the service for Traceable registration.

`injector.nginxCpp.config.configPollPeriodSeconds`

`injector.nginx_cpp.config_poll_period_seconds`

Configuration polling interval in seconds.

`injector.nginx_cpp.config_blocking`

Enable or disable request blocking. **Allowed values:** `on`, `off`.

`injector.nginx_cpp.config_blocking_status_code`

HTTP status code to return on blocked requests.

`injector.nginx_cpp.config_blocking_skip_internal_request`

Skip blocking internal requests. **Allowed values:** `on`, `off`.

`injector.nginx_cpp.config_sampling`

Enable or disable traffic sampling. **Allowed values:** `on`, `off`.

`injector.nginx_cpp.config_log_level`

Log level: `LOG_LEVEL_TRACE`, `LOG_LEVEL_DEBUG`, `LOG_LEVEL_INFO`, `LOG_LEVEL_WARN`, `LOG_LEVEL_ERROR`.

`injector.nginx_cpp.config_metrics`

Enable or disable metrics collection. **Allowed values:** `on`, `off`.

`injector.nginx_cpp.config_metrics_log`

Enable or disable metrics logging. **Allowed values:** `on`, `off`.

`injector.nginx_cpp.config_metrics_log_frequency`

Frequency of metrics log output.

`injector.nginx_cpp.config_endpoint_metrics`

Enable or disable endpoint-level metrics. **Allowed values:** `on`, `off`.

`injector.nginx_cpp.config_endpoint_metrics_log`

Enable or disable endpoint metrics logging. **Allowed values:** `on`, `off`.

`injector.nginx_cpp.config_endpoint_metrics_log_frequency`

Log frequency for endpoint metrics.

`injector.nginx_cpp.config_endpoint_metrics_max_endpoints`

Max number of endpoints to track for metrics.
* * *

## UpgradeDirect link to heading(upgrade)

To upgrade the Traceable instrumentation:

### Step 1: Upgrade the Traceable Platform Agent \(TPA\)Direct link to heading(step-1-upgrade-the-traceable-platform-agent-tpa)

Update your TPA installation with the required configuration changes using your preferred method \(Helm or Terraform\).

### Step 2: Clean up Traceable-specific directivesDirect link to heading(step-2-clean-up-traceable-specific-directives)

Manually remove the following directives from the Ingress-NGINX ConfigMap:
- `traceableai`
- `opentracing`
- `opentracing_trace_locations`
- `opentracing_propagate_context`

### Step 3: Restart the Ingress-NGINX deploymentDirect link to heading(step-3-restart-the-ingress-nginx-deployment)

This command triggers a rolling restart of all pods in the `ingress-nginx` deployment. It ensures any changes to the ConfigMap or injected configuration take effect. triggers a rolling restart of all pods in the `ingress-nginx` deployment. It ensures any changes to the ConfigMap or injected configuration take effect.
* * *

## UninstallDirect link to heading(uninstall)

To completely remove the Traceable instrumentation from your Ingress-NGINX setup:

### Step 1: Remove the namespace label \(if configured\)Direct link to heading(step-1-remove-the-namespace-label-if-configured)

### Step 2: Remove the deployment annotation \(if configured\)Direct link to heading(step-2-remove-the-deployment-annotation-if-configured)

### Step 3: Remove Traceable directives from the Ingress-NGINX ConfigMapDirect link to heading(step-3-remove-traceable-directives-from-the-ingress-nginx-configmap)

Manually delete the following directives:

### Step 4: Uninstall the Traceable Platform Agent \(TPA\)Direct link to heading(step-4-uninstall-the-traceable-platform-agent-tpa)

Uninstall the TPA from your cluster using the same method you used for installation \(Helm or Terraform\).

| [Previous NGINX Ingress Controller](../../../../web-application-and-api-protection/installation/tracing-agent/ingress-controllers/nginx-ingress-controller.md) | [Next Language Agents](../../../../web-application-and-api-protection/installation/tracing-agent/language-agents.md) |

Last updated 1 month ago

Was this helpful?
```
kubectl label ns ingress-nginx traceableai-inject-nginx-cpp=enabled
```
```bash
kubectl patch deployment.apps/ingress-nginx-controller \

  -p '{"spec": {"template": {"metadata": {"annotations": {"nginx.cpp.traceable.ai/inject": "true"}}}}}' \

  -n ingress-nginx
```
```
nginx.cpp.traceable.ai/inject: "true"
```
```bash
kubectl rollout restart deployment ingress-nginx -n ingress-nginx
```
```
kubectl label ns ingress-nginx traceableai-inject-nginx-cpp-
```
-p '{"spec": {"template": {"metadata": {"annotations": {"nginx.cpp.traceable.ai/inject": null}}}}}' \

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Starting with version `1.12.0`, the Ingress-NGINX controller removed support for custom Lua plugins, which were previously used for instrumentation. Traceable now supports injecting a C\+\+ module into the Ingress-NGINX controller to continue supporting Ingress traffic monitoring and protection. This approach ensures compatibility with the latest controller versions and offers a reliable alternative to Lua-based instrumentation.

This document guides you through enabling Traceable’s C\+\+ module injection for Ingress-NGINX using namespace labels or custom match selectors.