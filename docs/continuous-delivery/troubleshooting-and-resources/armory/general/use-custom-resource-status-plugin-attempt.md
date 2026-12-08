---
title: "use-custom-resource-status-plugin-attempt"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/use-custom-resource-status-plugin-attempt.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Armory customers that may be using the [Custom Resource Status Plugin](https://docs.armory.io/plugins/plugin-k8s-custom-resource-status/) \(2.0.3\) and encounter the error below. The following error will prevent Armory CDSH from starting. An attempt was made to call a method that does not exist. The attempt was made from the following location: io.armory.plugin.config.CustomResourceStatusPluginConfiguration.injectDefaultHandler\(CustomResourceStatusPluginConfiguration.kt:17\) The following method did not exist: 'void com.netflix.spinnaker.clouddriver.kubernetes.description.GlobalResourcePropertyRegistry.setDefaultHandler\(com.netflix.spinnaker.clouddriver.kubernetes.op.handler.KubernetesUnregisteredCustomResourceHandler\)' The method's class, com.netflix.spinnaker.clouddriver.kubernetes.description.GlobalResourcePropertyRegistry, is available from the following locations: jar:file:/opt/clouddriver/lib/clouddriver-kubernetes-2023.05.30.19.45.40.release-1.30.x.jar\!/com/netflix/spinnaker/clouddriver/kubernetes/description/GlobalResourcePropertyRegistry.class The class hierarchy was loaded from the following locations: com.netflix.spinnaker.clouddriver.kubernetes.description.GlobalResourcePropertyRegistry: file:/opt/clouddriver/lib/clouddriver-kubernetes-2023.05.30.19.45.40.release-1.30.x.jar Action: Correct the classpath of your application so that it contains a single, compatible version of com.netflix.spinnaker.clouddriver.kubernetes.description.GlobalResourcePropertyRegistry 2023-08-10T17:53:39.125317254Z

### CauseDirect link to heading(cause)

[Custom Resource Status Plugin](https://docs.armory.io/plugins/plugin-k8s-custom-resource-status/) \(2.0.3\) has a dependency on a Clouddriver change, and customers will need to have the newer version of Clouddriver, either as a hotfix image, or with Armory CDSH 2.30.3\+, or 2.28.7\+

| [Previous Use Custom Images with Halyard \(Public and Private Docker Registry\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/use-custom-images-with-halyard-public-and-private-docker-registry.md) | [Next Username read error when executing Terraform stages with BitBucket hosted artifacts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/username-read-error-when-executing-terraform-stages-with-bitbucket-hosted-artifacts.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.