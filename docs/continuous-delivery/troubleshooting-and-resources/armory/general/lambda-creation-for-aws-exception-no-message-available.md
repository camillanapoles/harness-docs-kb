---
title: "lambda-creation-for-aws-exception-no-message-available"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/lambda-creation-for-aws-exception-no-message-available.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When creating Lambda functions in Spinnaker, users may see the following non-descriptive error:

In checking Clouddriver after receiving the error, the following errors can be found in the logs: WARN 1 --- \[nio-7002-exec-9\] c.n.s.k.w.e.GenericExceptionHandlers : Handled error in generic exception handler com.netflix.spinnaker.clouddriver.orchestration.AtomicOperationConverterNotFoundException: null ... com.netflix.spinnaker.clouddriver.orchestration.AnnotationsBasedAtomicOperationsRegistry.getAtomicOperationConverter\(AnnotationsBasedAtomicOperationsRegistry.groovy:71\)

### CauseDirect link to heading(cause)

This error is related to the following Github issue request[https://github.com/spinnaker/spinnaker/issues/6355](https://github.com/spinnaker/spinnaker/issues/6355) Which was subsequently looking to be resolved with the following PR:[https://github.com/spinnaker/clouddriver/pull/5272](https://github.com/spinnaker/clouddriver/pull/5272)

| [Previous Kubernetes V1 Provider Removed](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/kubernetes-v1-provider-removed.md) | [Next Large Fiat headers can cause permission errors due to timeouts and 400 errors.](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/large-fiat-headers-cause-permission-timeout-errors.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.