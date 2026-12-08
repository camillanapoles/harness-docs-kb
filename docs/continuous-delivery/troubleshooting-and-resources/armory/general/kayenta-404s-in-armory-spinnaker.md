---
title: "kayenta-404s-in-armory-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/kayenta-404s-in-armory-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If you’ve enabled Kayenta in Armory Spinnaker 2.0, and are running into any of these issues:
- Canary configs not saving properly\* Infrastructure/Clusters page details pane not loading\* 404s in the browser console attempting to hit `/v2/canaryConfig` Then make the following change: Create/update the `.hal//profiles/gate-local.yml` file, with these contents:

```
services:
 kayenta:
  canaryConfigStore: true
```
Then, apply your change with `hal deploy apply`.

| [Previous K8s v1.21 causing Valut integration outages \(with kubernetes auth method\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/k8s-v1-21-causing-valut-intergation-outages-with-kuberenetes-auth-method.md) | [Next Kubernetes and Docker Accounts are not visible in Spinnaker Console UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/kubernetes-and-docker-accounts-are-not-visible-in-spinnaker-console-ui.md) |

Last updated 1 month ago

Was this helpful?