---
title: "deployment-error-exception-resolve-deploy-source-manifest"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/deployment-error-exception-resolve-deploy-source-manifest.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

The following error may be observed on a particular single application in a deployment. This error may not appear in all applications in an environment. The error indicates:

```bash
Exception (Resolve Deploy Source Manifest)
Failure evaluating manifest expressions:
{CONSUL_FULLNAME=""
exec /bin/consul agent
-node="NODE"
-advertise="ADVERTISE_IP"
-bind=0.0.0.0
-client=0.0.0.0
-node-meta=pod.name:HOSTNAME
-hcl='leave_on_terminate=true'
-hcl='ports{grpc=}'
-config-dir=/consul/config
-config-dir=/consul/aclconfig
-datacenter=
-data-dir=/
-encrypt="....."
-retry-join=""
```
The following screen shows the error in the UI:

### CauseDirect link to heading(cause)

Spinnaker ships with a template parser, and so it needs to escape template expressions of the form `$(..}`. After ***OSS 1.13***, there was an addition the Manifest expression evaluation feature. This addition prevents Spinnaker from evaluating `${}`-wrapped expressions within the `Deploy (Manifest)` stage by default. Further details are available in: [https://github.com/spinnaker/deck/pull/6696](https://github.com/spinnaker/deck/pull/6696)\`\`\`\`\`\`\`\`\`\`\`\`

| [Previous Deploying Helm Charts with Armory Spinnaker and Managing Secrets in Helm](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deploying-helm-charts-with-armory-spinnaker-and-managing-secrets-in-helm.md) | [Next Deployment fails with "Load balancer service does not exist" error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployment-fails-with-load-balancer-service-does-not-exist-error.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.