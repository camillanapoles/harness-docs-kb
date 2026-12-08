---
title: "shared-configuration-repository"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/shared-configuration-repository.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Question: How do you use the same or multiple Spinnaker installations to deploy to multiple AWS accounts while sharing a single configuration repository? Answer: Having multiple Spinnaker installations, with multiple AWS accounts, share the same configuration repository is possible. First let’s cover a few things that need to be baselined, after that we can jump over to our docs for more details. Spinnaker Environment: This is where Spinnaker \(the service\) lives. Usually correlated with an appropriate DNS entry. ex: [https://spinnaker.yourcompany.com](https://spinnaker.yourcompany.com/). This is useful for different levels of isolations. There’s multiple methods of isolations you can do: multiple clouds \(Kubernetes, AWS\), AWS accounts, Kubernetes namespaces, different VPCs, or even just different instances with new datastores. Deployment Target: This is where Spinnaker is configured to deploy *to*. This is useful for managing applications across different cloud providers, accounts. Documentation With the above understanding jump over to our documentation:[https://docs.armory.io/admin-guides/shared\_configuration\_repo/](https://docs.armory.io/admin-guides/shared_configuration_repo/)

| [Previous Settings to integrate with Application LoadBalancer \(ALB\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/settings-to-integrate-with-application-loadbalancer-alb.md) | [Next$\{ in shell script introduce massive warning in Spinnaker UI \(Failed to evaluate ... not found\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/shell-script-introduce-massive-warning-in-spinnaker-ui-failed-to-evaluate-not-found.md) |

Last updated 1 month ago

Was this helpful?