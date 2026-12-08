---
title: "storing-application-secrets-in-vault-for-use-in-spinnaker-pipeline"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/storing-application-secrets-in-vault-for-use-in-spinnaker-pipeline.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Application secrets should not be passed through Spinnaker or any other deployment tool as this is not safe from a security standpoint. If the tool is breached you now have all applications secrets that were passed through the pipeline exposed. The only things that should ever be passed through a deployment tool are location and/or references to the secret.The best practice for application secrets is for the application to fetch the secret itself during application startup. For VMs this is during the VM bootstrap or application startup process. For Kubernetes you would usually use do this using an init-container, sidecar, or both.For Vault here are some resources on how to get this working for Kubernetes:[https://www.hashicorp.com/blog/injecting-vault-secrets-into-kubernetes-pods-via-a-sidecar/](https://www.hashicorp.com/blog/injecting-vault-secrets-into-kubernetes-pods-via-a-sidecar/)[https://banzaicloud.com/blog/inject-secrets-into-pods-vault-revisited/](https://banzaicloud.com/blog/inject-secrets-into-pods-vault-revisited/)[https://itnext.io/dynamic-vault-secrets-agent-sidecar-on-kubernetes-cc0ce3e54a94](https://itnext.io/dynamic-vault-secrets-agent-sidecar-on-kubernetes-cc0ce3e54a94)For AWS Secrets Manager and Vault see the following:[https://www.godaddy.com/engineering/2019/04/16/kubernetes-external-secrets/](https://www.godaddy.com/engineering/2019/04/16/kubernetes-external-secrets/)[https://github.com/godaddy/kubernetes-external-secrets](https://github.com/external-secrets/kubernetes-external-secrets)

| [Previous Stage Times Out During Implementation, Need to Extend Stage Timeout](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/stage-times-out-during-implementation-need-to-extend-stage-timeout.md) | [Next Streaming Spinnaker Events to External Resources with Echo Event Filtering Plugin \(PagerDuty\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/streaming-spinnaker-events-to-external-resources-with-echo-event-filtering-plugin-pagerduty.md) |

Last updated 4 days ago

Was this helpful?