---
title: "network-issues"
path: /self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/network-issues.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Identify which component is affected \(CI build pods or Redis\) before you apply the workarounds below.

### CI build pods error of filter\chain\not\foundDirect link to heading(ci-build-pods-error-of-filterchainnotfound)

CI build pods do not create and use a service for communication with the delegate. This can lead to errors due to Istio requirements for preauthentication. For example:

```
[2022-08-15T15:58:51.232Z] "- - -" 0 NR filter_chain_not_found - "-" 0 0 0 - "-" "-" "-" "-" "-" - - 10.124.9.14:9879 10.124.9.15:53682 -
```
For details about authenticating with Istio, go to [Security](https://istio.io/latest/docs/concepts/security/) on [Istio.io](https://istio.io/latest/).

You can work around this error by adding the following port exclusions to the delegate and in the pipeline that runs the CI build pod:

```
traffic.sidecar.istio.io/excludeInboundPorts: 20001
traffic.sidecar.istio.io/excludeOutboundPorts: 20001
```
### Redis init error with IstioDirect link to heading(redis-init-error-with-istio)

If Redis pods are crashing with a `Could not resolve the announce ip for this pod` error in the `config-init` container, it might be because Istio DNS capturing is enabled. You can disable DNS capturing for Redis by adding the following pod annotations in your `override.yaml` file.

```
platform:
 bootstrap:
  database:
   redis:
    podAnnotations:
     proxy.istio.io/config: |
      proxyMetadata:
       ISTIO_META_DNS_CAPTURE: "false"
       ISTIO_META_DNS_AUTO_ALLOCATE: "false"
```
If the problem persists after you disable DNS capturing, contact [Harness Support](mailto:support@harness.io).

### Certain APIs fail with Istio enabledDirect link to heading(certain-apis-fail-with-istio-enabled)

If Istio is enabled and `enableRegexRoutes` is `false` or omitted, certain API calls fail to route correctly. Starting with release 0.48.0, `enableRegexRoutes` defaults to `true`. If you are on a release earlier than 0.48.0 and do not plan to upgrade, add the following override to your `override.yaml` file:

| [Previous License issues](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/license-issues.md) | [Next Quick command reference](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/quick-reference-to-commands.md) |

Last updated 11 days ago

Was this helpful?
```
global:
 istio:
  enableRegexRoutes: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides solutions for network problems related to Harness Self-Managed Enterprise Edition.