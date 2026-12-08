---
title: "how-to-get-a-list-of-all-executions-of-a-given-application-via-api-calls"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-get-a-list-of-all-executions-of-a-given-application-via-api-calls.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

The following information explains how to get a list of all executions of a given application via API calls in Spinnaker.

### PrerequisitesDirect link to heading(prerequisites)

A running Spinnaker instance with a known Gate URL is need to interact with the Spinnaker API.

### InstructionsDirect link to heading(instructions)

A sample curl command to retrieve a list of an application's pipeline executions is shown below: `curl -k 'https:///applications//pipelines?limit=&statuses=' ​` The RESTful API Swagger UI can be accessed using the following URL format: `http(s):///swagger-ui.html​`
- The default `getPipelinesUsingGET` API method is set to 10 executions if a limit of type `**int**` isn't specified. Note that it is advised to set a number higher than the expected output intended. The resulting executions can ten be filtered out using a tool like **jq** for example. More information in the link below: [https://spinnaker.io/docs/reference/api/docs.html\#api-Applicationcontroller-getPipelinesUsingGET](https://spinnaker.io/docs/reference/api/docs.md#api-Applicationcontroller-getPipelinesUsingGET)

| [Previous How to fix TLS error "Reason- extension \(5\) should not be presented in certificate\_request."](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-fix-tls-error-reason-extension-should-not-be-presented-in-certificate-request.md) | [Next How to Investigate Pipeline Failures and Execution Issues with End Users](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-investigate-pipeline-failures-and-execution-issues-with-end-users.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.