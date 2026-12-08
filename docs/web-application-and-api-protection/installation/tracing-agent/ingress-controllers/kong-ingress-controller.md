---
title: "kong-ingress-controller"
path: /web-application-and-api-protection/installation/tracing-agent/ingress-controllers/kong-ingress-controller.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## SetupDirect link to heading(setup)

Install the Traceable Platform Agent. Go to [Kubernetes](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes.md) for details.
* * *

## InstallDirect link to heading(install)

### Label the kong namespaceDirect link to heading(label-the-kong-namespace)

```
kubectl label ns kong traceableai-inject-tme=enabled
```
### Patch the kong deploymentDirect link to heading(patch-the-kong-deployment)

```bash
kubectl patch deployment.apps/ingress-kong -p '{"spec": {"template": {"metadata": {"annotations": {"tme.traceable.ai/inject": "true"}}}}}' -n kong
```
* * *

## Next stepsDirect link to heading(next-steps)

Go to [Gloo Edge](../../../../web-application-and-api-protection/installation/tracing-agent/ingress-controllers/gloo-edge.md) for details.

Go to [HAProxy Ingress Controller](../../../../web-application-and-api-protection/installation/tracing-agent/ingress-controllers/haproxy-ingress-controller.md) for details.

Go to [NGINX Ingress Controller](../../../../web-application-and-api-protection/installation/tracing-agent/ingress-controllers/nginx-ingress-controller.md) for details.

| [Previous HAProxy Ingress Controller](../../../../web-application-and-api-protection/installation/tracing-agent/ingress-controllers/haproxy-ingress-controller.md) | [Next NGINX Ingress Controller](../../../../web-application-and-api-protection/installation/tracing-agent/ingress-controllers/nginx-ingress-controller.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.