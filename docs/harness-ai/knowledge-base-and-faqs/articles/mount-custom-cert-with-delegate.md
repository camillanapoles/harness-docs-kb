---
title: "mount-custom-cert-with-delegate"
path: /harness-ai/knowledge-base-and-faqs/articles/mount-custom-cert-with-delegate.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Mount custom cert in Delegate through ConfigMapDirect link to heading(mount-custom-cert-in-delegate-through-configmap)

This knowledge base article walks you through how you can mount the custom cert with delegate through ConfigMap.

### Steps to performDirect link to heading(steps-to-perform)
1. Cert file as base 64 encoded or decoded .pem or .crt
Example: test-cer.pem

```
  -----BEGIN CERTIFICATE-----
XXXXXXXXXXXXXXXXXXXXXXXXXXX
-----END CERTIFICATE-----
```
1. Create ConfigMap through Cert file

```bash
kubectl create configmap my-config --from-file=path/test-cer.pem
```
1. Now need to configure the volumes & volumeMount in the Deployment spec of Delegate Yaml

```
apiVersion: apps/v1
kind: Deployment
metadata:
 labels:
  harness.io/name: cert-test
 name: cert-test
 namespace: test-ng
spec:
 replicas: 1
 minReadySeconds: 120
 selector:
  matchLabels:
   harness.io/name: cert-test
 template:
  metadata:
   labels:
    harness.io/name: cert-test
   annotations:
    prometheus.io/scrape: "true"
    prometheus.io/port: "3460"
    prometheus.io/path: "/api/metrics"
  spec:
   terminationGracePeriodSeconds: 600
   restartPolicy: Always
   volumes:
   - name: my-config
    configMap:
     name: my-config
   containers:
   - image: harness/delegate:23.06.79503
    volumeMounts:
    - name: config
     mountPath: /opt/test/test-cer.pem
```
1. Now Apply the delegate yaml again

| [Previous How to extract Harness Feature Flags](../../../harness-ai/knowledge-base-and-faqs/articles/get-feature-flag-list-for-a-specific-account.md) | [Next Harness ServiceNow connector using OIDC Refresh Token](../../../harness-ai/knowledge-base-and-faqs/articles/snow-connector-oidc-refresh-token.md) |

Last updated 1 month ago

Was this helpful?
```bash
kubectl apply -f delegate.yaml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.