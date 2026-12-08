---
title: "instance-is-not-healthy-but-the-deployment-shows-as-succeeded"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/instance-is-not-healthy-but-the-deployment-shows-as-succeeded.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

In an ECS deployment, the UI shows "successfully deployed" but fails health-check fail 5 seconds later. Health checks are fail but the application still shows as being deployed.The following stage for example is being utilized:

```
 "completeOtherBranchesThenFail": true,
 "dependsOn": [],
 "executionOptions": {
  "successful": true
 },
 "failPipeline": false,
 "name": "Deploy app Stack [dev, ........",
 "stageTimeoutMs": 900000,
 "type": "deploy"
}
```
The pipeline completes as succeeded but in the `server group logs` there are messages for `failures` \(service unhealthy\).

### CauseDirect link to heading(cause)

Ideally, the deployment should only succeed if the underlying service/task is healthy. This issue is currently being investigated further by Armory Engineering.

| [Previous Initiated Login Does Not Work With SAML 2.0](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/initiated-login-does-not-work-with-saml-2-0.md) | [Next Instance registration teardown](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/instance-registration-teardown.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.