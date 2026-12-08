---
title: "errors-when-moving-account-configuration-to-external-s3-bucket"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/errors-when-moving-account-configuration-to-external-s3-bucket.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When attempting to move Kubernetes accounts from Halyard config file to an external file in AWS S3 bucket \(ref: [https://spinnaker.io/docs/setup/other\_config/configuration/\#external-account-configuration](https://spinnaker.io/docs/setup/other_config/configuration/#external-account-configuration%29)\) the accounts defined in the external `.yml` file are not loaded successfully. The following example error is seen in the UI: "credentials not found \(name: ....\)"\) when deploying app into the namespace of "...".

Clouddriver logs show the following: `2021-08-01 22:10:16.334 INFO 1 --- [ecutionAction-5] c.n.s.c.k.s.KubernetesCredentials : Kind apiService will not be cached in account 'spinnaker-test' because it cannot be listed.`

### CauseDirect link to heading(cause)

Utilizing dynamic account configuration with Spring Cloud Config Server is not the recommended workflow. The following document notes that: *Armory does not support using dynamic account configuration with Spring Cloud Config Server:*[https://docs.armory.io/docs/feature-status/armory-enterprise-matrix/armory-enterprise-matrix-2-26/\#dynamic-accounts](https://docs.armory.io/docs/feature-status/armory-enterprise-matrix/armory-enterprise-matrix-2-26/#dynamic-accounts)

| [Previous Errors Initializing and Starting Up Policy Engine \(Configuration Hints, Orca/CloudDriver/Front50\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/errors-initializing-and-starting-up-policy-engine-configuration-hints-orca-clouddriver-front50.md) | [Next Escalating a Case](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/escalating-a-case.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.