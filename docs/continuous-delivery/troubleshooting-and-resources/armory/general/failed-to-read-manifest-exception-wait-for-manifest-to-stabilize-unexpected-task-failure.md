---
title: "failed-to-read-manifest-exception-wait-for-manifest-to-stabilize-unexpected-task-failure"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/failed-to-read-manifest-exception-wait-for-manifest-to-stabilize-unexpected-task-failure.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When trying to deployer clusters to Kubernetes in versions older than 1.16, the following errors can appear in the Clouddriver logs: 2021-05-04 21:17:16.032 WARN 1 --- \[0.0-7002-exec-9\] c.n.s.c.k.c.ManifestController : Failed to read manifest

com.netflix.spinnaker.clouddriver.kubernetes.op.handler.UnsupportedVersionException: No replicaSet is supported at api version extensions/v1beta1 at com.netflix.spinnaker.clouddriver.kubernetes.op.handler.KubernetesReplicaSetHandler.status\(KubernetesReplicaSetHandler.java:98\) ~\[clouddriver-kubernetes.jar:na\]

2021-05-05 14:29:09.653 WARN 1 --- \[utionAction-538\] c.n.s.c.k.c.a.KubernetesCachingAgent : kubernetes/KubernetesCoreCachingAgent\[1/1\]: Failure adding relationships for service

com.netflix.spinnaker.clouddriver.kubernetes.op.handler.UnsupportedVersionException: No replicaSet is supported at api version extensions/v1beta1 at com.netflix.spinnaker.clouddriver.kubernetes.op.handler.KubernetesReplicaSetHandler.getPodTemplateLabels\(KubernetesReplicaSetHandler.java:167\) The UI shows the following: "Exception \(Wait for Manifest to Stabilize. Unexpected Task Failure\)"

### CauseDirect link to heading(cause)

Kubernetes deployment targets prior to version 1.16 are not supported in v2.26.x, as per the following:[https://docs.armory.io/docs/release-notes/rn-armory-spinnaker/armoryspinnaker\_v2-26-2/](https://docs.armory.io/continuous-deployment/release-notes/rn-armory-spinnaker/armoryspinnaker_v2-26-2/)

| [Previous Facing Throttling Issues when Deploying Cloud Services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/facing-throttling-issues-when-deploying-cloud-services.md) | [Next Fiat Ignores x509 cert and Check Role Provider for Permissions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/fiat-ignores-x509-cert-and-check-role-provider-for-permissions.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.