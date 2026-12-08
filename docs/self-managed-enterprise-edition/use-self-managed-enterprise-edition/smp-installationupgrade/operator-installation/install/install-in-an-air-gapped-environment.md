---
title: "1. Platform installer"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-in-an-air-gapped-environment.md
depth: 5
in_degree: 4
out_degree: 2
images_b64: 0
---
# 1. Platform installer
docker pull docker.io/harnesssecure/platform-installer-min:$OPERATOR_VERSION
docker tag docker.io/harnesssecure/platform-installer-min:$OPERATOR_VERSION $REGISTRY/$PREFIX/platform-installer-min:$OPERATOR_VERSION
docker push $REGISTRY/$PREFIX/platform-installer-min:$OPERATOR_VERSION

# 2. Workflow bundle image
docker pull docker.io/harnesssecure/tiw-airgap:$WORKFLOW_VERSION
docker tag docker.io/harnesssecure/tiw-airgap:$WORKFLOW_VERSION $REGISTRY/$PREFIX/tiw-airgap:$WORKFLOW_VERSION
docker push $REGISTRY/$PREFIX/tiw-airgap:$WORKFLOW_VERSION
```
```php
# 3. Nginx controller
docker pull registry.k8s.io/ingress-nginx/controller:v1.15.1
docker tag registry.k8s.io/ingress-nginx/controller:v1.15.1 $REGISTRY/$PREFIX/controller:v1.15.1
docker push $REGISTRY/$PREFIX/controller:v1.15.1

# 4. Webhook cert generator
docker pull registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.6.9
docker tag registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.6.9 $REGISTRY/$PREFIX/kube-webhook-certgen:v1.6.9
docker push $REGISTRY/$PREFIX/kube-webhook-certgen:v1.6.9
```
```php
ISTIO_VERSION="1.30.3"

# 5. istiod (pilot)
docker pull docker.io/istio/pilot:$ISTIO_VERSION
docker tag docker.io/istio/pilot:$ISTIO_VERSION $REGISTRY/$PREFIX/pilot:$ISTIO_VERSION
docker push $REGISTRY/$PREFIX/pilot:$ISTIO_VERSION

# 6. Istio proxy (ingress gateway)
docker pull docker.io/istio/proxyv2:$ISTIO_VERSION
docker tag docker.io/istio/proxyv2:$ISTIO_VERSION $REGISTRY/$PREFIX/proxyv2:$ISTIO_VERSION
docker push $REGISTRY/$PREFIX/proxyv2:$ISTIO_VERSION
```
```bash
./clustermgr install-pi \

--dns platform.internal.example.com \

--namespace harness \

--registry-host harbor.internal.example.com \

--registry-prefix harness-platform \

--registry-user admin \

--registry-password 'Harbor@123' \

--email admin@example.com \

--password 'SecurePass123!' \

--version 0.43.0 \

--pi-set cluster.triggerInstall=false \

--pi-set cluster.tfi.storageClass=local-path \

--pi-set cluster.profile=medium \

-i airgap=true
```
 -i ingressType=istio \

 -i istioInstall=true \

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

## Air-gapped installationDirect link to heading(air-gapped-installation)

This topic covers installing the Harness Platform Installer in air-gapped \(offline\) environments.

In air-gapped mode, all container images are pre-loaded into a private registry. The installer pulls images from your private registry.
* * *

## Step 1: Download required artifactsDirect link to heading(step-1-download-required-artifacts)

Download from a machine with internet access via GitHub Releases:

**Clustermgr CLI:**

```bash
curl -L -o harness-clustermgr.tgz \

"https://github.com/harness/helm-charts/releases/download/harness-<VERSION>/harness-clustermgr-<VERSION>-linux-amd64.tgz"
```
**Workflow Bundle \(needed during platform upgrade\):**

```bash
curl -L -o workflow-<VERSION>.tgz \

"https://github.com/harness/helm-charts/releases/download/harness-<VERSION>/workflow-<VERSION>.tgz"
```
**WORKFLOW VERSION**

The workflow version mirrors the Harness SMP version.
* * *

## Step 2: Mirror images to your private registryDirect link to heading(step-2-mirror-images-to-your-private-registry)

### Required imagesDirect link to heading(required-images)

Image

Source Registry

Version Matches

Required

`platform-installer-min`

`docker.io/harnesssecure`

Operator version \(e.g., `1.0.12`\)

Always

`tiw-airgap`

Workflow version \(e.g., `0.48.2`\)

`ingress-nginx/controller`

`registry.k8s.io`

`v1.15.1`

When using nginx ingress \(default\)

`ingress-nginx/kube-webhook-certgen`

`v1.6.9`

`pilot`

`docker.io/istio`

`1.30.3`

When using Istio \(`-i istioInstall=true`\)

`proxyv2`

### Push installer imagesDirect link to heading(push-installer-images)

### Push Nginx ingress images \(default ingress\)Direct link to heading(push-nginx-ingress-images-default-ingress)

### Push Istio images \(only if using Istio\)Direct link to heading(push-istio-images-only-if-using-istio)

**IMAGE VERSIONS**
- `platform-installer-min` version matches the **operator** version \(e.g., `1.0.12`\)
- `tiw-airgap` version matches the **workflow** version \(e.g., `0.48.2`\)
- Nginx images: `controller:v1.15.1`, `kube-webhook-certgen:v1.6.9`
- Istio images: `pilot:1.30.3`, `proxyv2:1.30.3` from `docker.io/istio`
* * *

## Step 3: Run installationDirect link to heading(step-3-run-installation)

**HELM-BASED AIR-GAPPED INSTALL**

See the [Install Guide](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-with-smp-operator.md) for the Helm-based air-gapped install steps \(under **Step 2 → helm → Air-gapped install** under **helm** tab\).

**Air-Gap with Istio**:
* * *

## Registry flags referenceDirect link to heading(registry-flags-reference)

Flag

Description

Example

`--registry-host`

Registry hostname \(can include namespace suffix\)

`registry.example.com` or `registry.example.com/namespace`

`--registry-prefix`

Path prefix within the registry

`harness-platform`

`--registry-user`

Registry username

`admin`

`--registry-password`

Registry password or token

`pat.xxx.xxx`

| [Previous Deploy Harness SMP Operator](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-with-smp-operator.md) | [Next Discovery](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/discovery.md) |

Last updated 1 month ago

Was this helpful?
```
REGISTRY="your-private-registry.example.com"
PREFIX="harness"
OPERATOR_VERSION="1.0.12"
WORKFLOW_VERSION="0.48.2"

docker login $REGISTRY