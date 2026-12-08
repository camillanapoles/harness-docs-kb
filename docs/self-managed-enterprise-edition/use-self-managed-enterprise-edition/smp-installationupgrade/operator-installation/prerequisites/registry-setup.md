---
title: "Platform installer"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/registry-setup.md
depth: 5
in_degree: 7
out_degree: 2
images_b64: 0
---
# Platform installer
docker pull docker.io/harnesssecure/platform-installer-min:$OPERATOR_VERSION
docker tag docker.io/harnesssecure/platform-installer-min:$OPERATOR_VERSION $REGISTRY/$PREFIX/platform-installer-min:$OPERATOR_VERSION
docker push $REGISTRY/$PREFIX/platform-installer-min:$OPERATOR_VERSION

# Workflow bundle image
docker pull docker.io/harnesssecure/tiw-airgap:$WORKFLOW_VERSION
docker tag docker.io/harnesssecure/tiw-airgap:$WORKFLOW_VERSION $REGISTRY/$PREFIX/tiw-airgap:$WORKFLOW_VERSION
docker push $REGISTRY/$PREFIX/tiw-airgap:$WORKFLOW_VERSION

# Nginx ingress (default)
docker pull registry.k8s.io/ingress-nginx/controller:v1.15.1
docker tag registry.k8s.io/ingress-nginx/controller:v1.15.1 $REGISTRY/$PREFIX/controller:v1.15.1
docker push $REGISTRY/$PREFIX/controller:v1.15.1

docker pull registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.6.9
docker tag registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.6.9 $REGISTRY/$PREFIX/kube-webhook-certgen:v1.6.9
docker push $REGISTRY/$PREFIX/kube-webhook-certgen:v1.6.9
```
```php
ISTIO_VERSION="1.30.3"

docker pull docker.io/istio/pilot:$ISTIO_VERSION
docker tag docker.io/istio/pilot:$ISTIO_VERSION $REGISTRY/$PREFIX/pilot:$ISTIO_VERSION
docker push $REGISTRY/$PREFIX/pilot:$ISTIO_VERSION

docker pull docker.io/istio/proxyv2:$ISTIO_VERSION
docker tag docker.io/istio/proxyv2:$ISTIO_VERSION $REGISTRY/$PREFIX/proxyv2:$ISTIO_VERSION
docker push $REGISTRY/$PREFIX/proxyv2:$ISTIO_VERSION
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

## Online installDirect link to heading(online-install)

For online installations, the operator pulls images from the Harness public registry.

The following table lists each registry the installation reaches and the images it provides.

Registry

Images

`docker.io/harnesssecure`

`platform-installer-min`, `tiw-airgap`

`registry.k8s.io`

`ingress-nginx/controller`, `ingress-nginx/kube-webhook-certgen`

`docker.io/istio`

`pilot`, `proxyv2` \(only if using Istio\)

## Air-gapped and private registryDirect link to heading(air-gapped-and-private-registry)

For air-gapped environments, mirror all images to your private registry before you install.

### Required imagesDirect link to heading(required-images)

Mirror each of the following images. The Version Matches column tells you which version to use for each one.

Image

Source Registry

Version Matches

`platform-installer-min`

Operator version \(e.g., `1.0.12`\)

`tiw-airgap`

Workflow version \(e.g., `0.48.2`\)

`ingress-nginx/controller`

`v1.15.1`

`ingress-nginx/kube-webhook-certgen`

`v1.6.9`

`pilot`

`1.30.3` \(only if using Istio\)

`proxyv2`

### Mirror imagesDirect link to heading(mirror-images)

Run the following commands to pull each image, retag it for your private registry, and push it. Replace the variable values with your own registry details.

### Istio images \(only if using Istio\)Direct link to heading(istio-images)

Run these additional commands only if you use Istio.

Istio is retiring `registry.istio.io` by end of 2026. Use `docker.io/istio` as the source registry instead. Go to the [Istio blog](https://istio.io/latest/blog/2026/retirement-of-gcr.io-follow-up/) for details.

## Registry flagsDirect link to heading(registry-flags)

Provide your registry details to the installation so the operator can authenticate and pull images.

When you install with Helm, set the registry details in `values.yaml` under `cluster`.

Value

Description

Example

`cluster.imageRegistryHost`

Registry hostname

`docker.io`

`cluster.imageRegistryPathPrefix`

Path prefix within the registry

`harnesssecure`

`cluster.imageRegistryUsername`

Registry username

`admin`

`cluster.imageRegistryPassword`

Registry password or token

`pat.xxx.xxx`

When you install with clustermgr, pass the registry details as flags.

Flag

`--registry-host`

`registry.example.com`

`--registry-prefix`

`harness-platform`

`--registry-user`

`--registry-password`

| [Previous DNS and TLS Certificates](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/dns-and-tls-certificates.md) | [Next Install](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install.md) |

Last updated 1 month ago

Was this helpful?
```
REGISTRY="your-private-registry.example.com"
PREFIX="harness"
OPERATOR_VERSION="1.0.12"
WORKFLOW_VERSION="0.48.2"

docker login $REGISTRY