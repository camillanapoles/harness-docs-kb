---
title: "deployment-fails-with-load-balancer-service-does-not-exist-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/deployment-fails-with-load-balancer-service-does-not-exist-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization deploying to Kubernetes using Kustomize may run into an issue where the bake stage of a deployment is successful and can see the service section in the baked manifest as needed. However the pipeline fails with the error, “Load balancer service does not exist"

Unique variables for this bug include having the Deployment Strategy set to Red/Black \(Blue/Green\)

### CauseDirect link to heading(cause)

This is a known bug of Kubernetes, Kustomize, and even Helm. There is another Knowledge Article that goes over some of the issues and workarounds. [https://kb.armory.io/s/article/Load-balancer-service-svc-spinnaker-demo-does-not-exist](https://kb.armory.io/s/article/Load-balancer-service-svc-spinnaker-demo-does-not-exist) Additionally, there is a very similar issue on Github. [https://github.com/spinnaker/spinnaker/issues/5040](https://github.com/spinnaker/spinnaker/issues/5040)

Kubernetes has trouble viewing manifests when deployment strategies are used, thus causing errors.

| [Previous Deployment error Exception \( Resolve Deploy Source Manifest \)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployment-error-exception-resolve-deploy-source-manifest.md) | [Next Deployment Strategy Red/Black error- Load balancer service does not exist](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployment-strategy-red-black-error-load-balancer-service-service-name-does-not-exist.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.