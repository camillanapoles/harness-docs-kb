---
title: "invalid-token-with-named-profiles-assume-role"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/invalid-token-with-named-profiles-assume-role.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When using Terraformer Named Profiles with AWS and assuming a role, an error is returned when running a pipeline.An example of the error is: `Error: error using credentials to get account ID: error calling sts:GetCallerIdentity: InvalidClientTokenId: The security token included in the request is invalid. status code: 403, request id:`

### CauseDirect link to heading(cause)

When trying to set up AWS credentials to assume a role in a named profile, a session key is required. If the session key is not added to the configuration, it will cause the pipeline to fail.

| [Previous Internal error, failed calling webhook when deploying Armory Continuous Deployment after upgrading t](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/internal-error-failed-calling-webhook-deploying-armory-after-upgrade.md) | [Next Is it Possible to Restrict User Access to Certain Environments with RBAC](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/is-it-possible-to-restrict-user-access-to-certain-envrionments-with-rbac.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.