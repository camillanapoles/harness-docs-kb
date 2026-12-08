---
title: "searching-applications-folder-with-execution-id-times-out"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/searching-applications-folder-with-execution-id-times-out.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When calling `**/applications/{application_name}/executions/search with an execution_id**`,\*\* \*\*the calls time out for some pipelines. This time out error makes it difficult to find specific executions as needed. Example Search Query

```bash
curl --location --request GET 'http://{spinnaker-gate}/applications/{application_name}/executions/search?eventId={some_uuid}' \
--header 'Accept: application/json' \
--header 'Content-Type: application/json' \
--header 'Cache-Control: no-cache' \
--header 'Authorization: Basic {token}' \
--header 'Cookie: SESSION={session_id}'
```
### CauseDirect link to heading(cause)

The number of executions for the queried pipeline can grow so large that it can reach the default timeout limit and return a failure. This is expected behavior for a scaled up Spinnaker that has had many pipelines put through it.

| [Previous Salesforce to ServiceNow Service Portal Migration](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/salesforce-to-servicenow-service-portal-migration.md) | [Next Secrets can cumulatively build up in Spinnaker Services and cause Cluster/Control Plane Crash](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/secrets-can-cumulatively-build-up-in-spinnaker-services-and-cause-cluster-control-plane-crash.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.