---
title: "Snippet from sample helm values.yaml"
path: /web-application-and-api-protection/installation/platform-agent/kubernetes/custom-labels-annotations-and-fields.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
# Snippet from sample helm values.yaml
# -------------------------------
#
# inject if the pod meets any of the characteristics below. (i.e OR)
# - it contains the labels app=nginxapp, service_app=true and foo=baz AND
#   it's in the namespace traceable and restartPolicy is set to Always
# OR
# - it contains the label injector=hackgoapp
# OR
# - it contains the annotation app.kubernetes.io/name=myapp
injector:
proxy:
matchSelectors:
   - label_selectors:
     - "app=nginxapp,service_app=true"
     - "foo=baz"
field_selectors:
     - "metadata.namespace=traceable,spec.restartPolicy=Always"
   - label_selectors:
     - "injector=hackgoapp"
   - annotation_selectors:
     - "app.kubernetes.io/name=myapp"
```
```
daemonSetMirroring:
matchSelectors:
  - field_selectors:
   - "metadata.namespace=hackgoapp"
matchSelectorsEgress:
  - field_selectors:
   - "app=foo"
```
```
injector:
proxy:
matchSelectors:
   - field_selectors:
     - "metadata.namespace=hackgoapp"
```
```
injector:
proxy:
matchSelectors:
   - field_selectors:
     - "metadata.namespace=hackgoapp"
label_selectors:
     - "app notin (foo,baz)"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The option to use custom or existing label is available in Traceable agent 1.13.2 and later. If you are using a Helm chart or Terraform template to install the Traceable agent, you have the option to use a custom or existing namespace, pod labels, annotations, or field values. The topic provides a few examples of how to use label selectors, field selectors, annotations, and so on.
* * *

## Before you beginDirect link to heading(before-you-begin)

Make sure that you have an understanding of:
- Labels and Selectors
- Field Selectors
- Understand the equality-based and set-based requirements and other label operators, like, `in`, `notin`, and so on.
* * *

## ExamplesDirect link to heading(examples)

The section provides a few examples of using selectors and annotations.

### Example 1 - Label selectorDirect link to heading(example-1-label-selector)

Following is an example of a label selector:

```
app in (istio,ambassador,hackgoapp),service_app
```
In the above example, a pod will match if the app label is one of the three \(istio, ambassador, hackgoapp\) in the array and also contains a label key `service_app`.

### Example 2 - Field selectorDirect link to heading(example-2-field-selector)

Following is an example of a field selector:

In the above example, a pod will match if it is in the traceable namespace. In line with Kubernetes API, only a subset of fields are allowed for selection:
- `metadata.name`
- `metadata.namespace`
- `spec.nodeName`
- `spec.restartPolicy`
- `spec.scheduleName`
- `spec.serviceAccountName`

### Example 3 - Labels and annotationsDirect link to heading(example-3-labels-and-annotations)

If you have a deployment YAML, then for labels and annotations the fields are considered for matching are under spec.template.metadata, for example, as shown in the YAML below.

### Example 4Direct link to heading(example-4)

The following example shows the proxy injectee. Currently the following four are supported:
- Proxy
- Java
- Traceable module extension \(tme\)
- Mirror

### Example 5 - Custom label for DaemonSet mirroringDirect link to heading(example-5-custom-label-for-daemonset-mirroring)

The following example shows custom label for DaemonSet mirroring. The example:
- Captures mirroring traffic for namespace hackgoapp
- Captures egress traffic for the foo app in hackgoapp namespace
* * *

## Common use casesDirect link to heading(common-use-cases)

### Inject all pods in a namespaceDirect link to heading(inject-all-pods-in-a-namespace)

Injecting a pod in a specific namespace is a common use case. For example, to inject a proxy into all the deployments in the namespace `hackgoapp`.

### Inject all pods in a namespace except someDirect link to heading(inject-all-pods-in-a-namespace-except-some)

You can inject pods in a particular namespace except one. For example, if you want to inject all pods in a namespace `hackgoapp` with the exception of those whose app label value is `foo` or `baz`, then you can have a YAML like shown below:

| [Previous Annotations and labels](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/annotations-and-labels.md) | [Next Uninstall](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/uninstall.md) |

Last updated 1 month ago

Was this helpful?
```
metadata.namespace=traceable
```
```
apiVersion: apps/v1
kind: Deployment
metadata:
name: hackgoapp
namespace: hackgoapp
labels:
app: hackgoapp
spec:
replicas: 1
selector:
matchLabels:
app: hackgoapp
template:
metadata:
labels: # This
app: hackgoapp
annotations: # And this
foo: bar
spec:
containers:
#
```
```