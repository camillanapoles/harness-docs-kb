---
title: "dinghy-rendering-failures-forbidden-access-denied-to-application-access-rights-verified"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-rendering-failures-forbidden-access-denied-to-application-access-rights-verified.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

A pipeline shows as blank, and the following errors are observed on Dinghy events:

```
time="2021-07-08T15:46:56Z" level=error msg="Upsert failed: [Forbidden: Access denied to application - required authorization: WRITE]"
time="2021-07-08T15:46:56Z" level=error msg="Failed to update Pipelines for [deploy_cp/infrastructure/live/us-east-1/sandboxes/spinnaker-pipelines/infra-services/find-last-commit/dinghyfile Forbidden: Access denied to application - required authorization: WRITE]: %!s(MISSING)"
time="2021-07-08T15:46:56Z" level=error msg="Error processing Dinghyfile: [Forbidden: Access denied to application - required authorization: WRITE]"
time="2021-07-08T15:46:57Z" level=error msg="ProcessPush Failed (other): [Forbidden: Access denied to application - required authorization: WRITE]"
```
However, access for Dinghy was confirmed to be functional for other pipelines to the same deployment targets, and therefore, the credentials being used have confirmed to be functional and access rights have been verified.

### CauseDirect link to heading(cause)

This issue may be caused by a missing template. For example: `"application": "{{ var "app" }}",` As such, when Spinnaker tries to update the pipeline, the application is empty/cannot be found.

| [Previous Dinghy Multi-Repo Strategy with RepoConfig](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-multi-repo-strategy-with-repoconfig.md) | [Next Dinghy 'roles' entry is not getting passed to actual Spinnaker Pipeline JSON](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-roles-entry-is-not-getting-passed-to-actual-spinnaker-pipeline-json.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.