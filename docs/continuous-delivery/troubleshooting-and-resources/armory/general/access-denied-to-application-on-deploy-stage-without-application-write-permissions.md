---
title: "access-denied-to-application-on-deploy-stage-without-application-write-permissions"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/access-denied-to-application-on-deploy-stage-without-application-write-permissions.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Currently, application `WRITE` permissions are required to use the Deploy Stage in Spinnaker with AWS, GCP, Titus and other deployment targets.However, when using the Kubernetes provider, only `EXECUTE` permissions are needed to use the Deploy Stage.This is an open issue in OSS Spinnaker: [spinnaker/spinnaker\#6400](https://github.com/spinnaker/spinnaker/issues/6400)`EXECUTE` application permissions were developed recently and, so far, have only been fully implemented on the Kubernetes V2 provider. It is possible to set `EXECUTE` permissions on the Deploy Stage for other targets, however the stage will also require application `WRITE` permissions to run successfully.

### CauseDirect link to heading(cause)

Deploy stage on\*\* targets other than the Kubernetes provider\*\* does not run successfully because it does not have application `WRITE` permissions set.

| [Previous 403 Errors around GitHub access and Rate Limit Issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/403-errors-around-github-access-and-rate-limit-issues.md) | [Next Accessing Armory Scale Agent Endpoints to help in Troubleshooting](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/accessing-armory-scale-agent-endpoints-to-help-in-troubleshooting.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.