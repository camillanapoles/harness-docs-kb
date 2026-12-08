---
title: "get-workflow-version"
path: /api-reference/more-products-apis/internal-developer-portal/workflow-library/get-workflow-version.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Returns a specific version of a workflow.

get

Authorizations

Path parameters

identifier string Required

version string Required

Query parameters

usePipelineV1 boolean Optional

When true, only workflows that have a v1 pipeline \(IDP 3.0\) are returned, and requesting a workflow or version without one fails. The v0 YAML \(pipelineYaml\) and the v1 YAML \(pipelineYamlV1\) are returned either way. Defaults to false \(v0, IDP 2.0\).

Default: `false`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

OK

application/json

A workflow library entry

id string Optional

identifier string Optional

version string Optional

deprecated boolean Optional

name string Optional

description string Optional

longDescription string Optional

category string Optional

icon string Optional

tags string\[\]Optional

workflowYaml string Optional

status string Optional

createdAt integer · int64 Optional

isStable boolean Optional

get/v1/workflow-library/\{identifier\}/versions/\{version\}

```
GET /v1/workflow-library/{identifier}/versions/{version} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "id": "text",
 "identifier": "text",
 "version": "text",
 "deprecated": true,
 "name": "text",
 "description": "text",
 "longDescription": "text",
 "category": "text",
 "icon": "text",
 "tags": [
  "text"
 ],
 "adminInputs": [
  {
   "key": "text",
   "type": "text",
   "label": "text",
   "hint": "text",
   "icon": "text",
   "required": true,
   "defaultValue": "text",
   "connectorTypes": [
    "text"
   ],
   "options": [
    {
     "value": "text",
     "label": "text",
     "icon": "text",
     "adminInputs": [
      "[Circular Reference]"
     ]
    }
   ],
   "targets": [
    "text"
   ],
   "pipelineRef": "text"
  }
 ],
 "workflowYaml": "text",
 "status": "text",
 "createdAt": 1,
 "isStable": true
}
```
| [Previous Get Workflow](../../../../api-reference/more-products-apis/internal-developer-portal/workflow-library/get-workflow.md) | [Next Get Workflow Versions](../../../../api-reference/more-products-apis/internal-developer-portal/workflow-library/get-workflow-versions.md) |

Last updated 2 minutes ago

Was this helpful?