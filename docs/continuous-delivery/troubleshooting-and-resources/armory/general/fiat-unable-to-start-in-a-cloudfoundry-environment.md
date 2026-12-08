---
title: "fiat-unable-to-start-in-a-cloudfoundry-environment"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/fiat-unable-to-start-in-a-cloudfoundry-environment.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

FIAT is showing unable to start even without any change to the Spinnaker Manifest. However, a rolling restart was issued to the environment, and once all pods are up and running, FIAT continues to frequently restart. Upon inspecting the FIAT logs, they will discover error messages about FIAT's inability to contact CloudDriver, such as the following: `s.f.c.RetrofitConfig$RetryingInterceptor : [] Request for http://spin-clouddriver/credentials failed. Backing off for 2000ms`

### CauseDirect link to heading(cause)

The issue has to do with an issue where the FIAT service is failing to start if there are any invalid Cloud Foundry accounts. If an invalid CF account is onboarded to spinnaker, the api \([https://spin-clouddriver/credentials\)](https://spin-clouddriver/credentials)) is seen to return 400 response code. The issue did not appear until changes in 2.26.3

| [Previous Fiat Ignores x509 cert and Check Role Provider for Permissions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/fiat-ignores-x509-cert-and-check-role-provider-for-permissions.md) | [Next Find AMI stage finding images in unrelated account](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/find-ami-stage-finding-images-in-unrelated-account.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.