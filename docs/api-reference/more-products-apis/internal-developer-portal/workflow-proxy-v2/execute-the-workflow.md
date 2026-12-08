---
title: "execute-the-workflow"
path: /api-reference/more-products-apis/internal-developer-portal/workflow-proxy-v2/execute-the-workflow.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

WorkflowExecutionRequest

identifier string Required

values object Required

secrets object Optional

Responses

201

OK

application/json

taskId string Optional

post/v2/workflows/execute

```
POST /v2/workflows/execute HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 46

{
 "identifier": "text",
 "values": {},
 "secrets": {}
}
```
```
{
 "taskId": "text"
}
```
| [Previous Workflow Proxy V2](../../../../api-reference/more-products-apis/internal-developer-portal/workflow-proxy-v2.md) | [Next Models](../../../../api-reference/more-products-apis/internal-developer-portal/models.md) |

Last updated 2 minutes ago

Was this helpful?