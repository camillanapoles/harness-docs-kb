---
title: "locked-pipelines-cannot-be-unlocked-except-by-admin-access-users-when-using-run-as"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/locked-pipelines-cannot-be-unlocked-except-by-admin-access-users-when-using-run-as.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

It is possible that Pipelines created with RunAs permissions will result in having restricted permissions to unlock a pipeline. This can occur when creating a pipeline that has specific permissions for a user to RunAs a service account, either created by an overall admin, or by a Dinghyfile which is being used to create the pipeline. The following is an error that can occur as a result spin-front50 front50 2020-09-14 17:28:02.675 ERROR 1 --- \[.0-8080-exec-10\] c.n.s.f.c.AuthorizationSupport : User does not have access to service account spin-front50 front50 2020-09-14 17:28:02.675 ERROR 1 --- \[.0-8080-exec-10\] n.s.f.s.FiatAccessDeniedExceptionHandler : Encountered exception while processing request POST: spin-front50 front50 spin-front50 front50 org.springframework.security.access.AccessDeniedException: Access is denied

### CauseDirect link to heading(cause)

Permissions are inadequate for a multitude of reasons. The user who is performing the `RunAs` may not be a member of the correct group to allow access to the Service Account. It is also possible that the Service Account that is being `RunAs` may not be the correct one, so it is recommended that you check with the Spinnaker Administrator and AD Admin to ensure the correct one was declared.

| [Previous Load Balancer Service svc-spinnaker-demo Does Not Exist](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/load-balancer-service-svc-spinnaker-demo-does-not-exist.md) | [Next Long Force Cache Refresh \(Kubernetes\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/long-force-cache-refresh-kubernetes.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.