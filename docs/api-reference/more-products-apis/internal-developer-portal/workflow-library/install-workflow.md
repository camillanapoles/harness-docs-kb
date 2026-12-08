---
title: "install-workflow"
path: /api-reference/more-products-apis/internal-developer-portal/workflow-library/install-workflow.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Installs a workflow — creates backing pipeline\(s\), input sets, and the workflow catalog entity. Set usePipelineV1 to true to create only the v1 pipeline\(s\) \(IDP 3.0\).

post

Authorizations

Path parameters

identifier string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Request body for installing a workflow

version string Optional

Workflow version to install. If not provided, the stable version is used.

pipelineOrgIdentifier string Required

Org where the backing pipeline\(s\) will be created

pipelineProjectIdentifier string Required

Project where the backing pipeline\(s\) will be created

Org where the workflow catalog entity will be created

Project where the workflow catalog entity will be created

workflowInstanceIdentifier string Required

Unique identifier for this installed workflow instance

workflowInstanceName string Optional

Display name for this installed workflow instance

usePipelineV1 boolean Optional

When false \(default, IDP 2.0\), the v0 pipeline\(s\) and the workflow catalog entity are created. When true \(IDP 3.0, where an OOTB workflow is just a pipeline\), the v1 pipeline\(s\) are created and no workflow entity is; workflow scope and git\_details are ignored and integration is rejected.

Responses

200

OK

application/json

Response from installing a workflow

workflow\_identifier string Optional

workflow\_instance\_identifier string Optional

pipeline\_identifiers string\[\]Optional

worker\_agent\_identifiers string\[\]Optional

pipeline\_org\_identifier string Optional

pipeline\_project\_identifier string Optional

workflow\_org\_identifier string Optional

workflow\_project\_identifier string Optional

status string · enum Optional Possible values:

error\_message string Optional

post/v1/workflow-library/\{identifier\}/install

```
POST /v1/workflow-library/{identifier}/install HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 733

{
 "version": "text",
 "pipelineOrgIdentifier": "text",
 "pipelineProjectIdentifier": "text",
 "workflowOrgIdentifier": "text",
 "workflowProjectIdentifier": "text",
 "workflowInstanceIdentifier": "text",
 "workflowInstanceName": "text",
 "adminInputValues": {
  "ANY_ADDITIONAL_PROPERTY": "text"
 },
 "usePipelineV1": true,
 "git_details": {
  "branch_name": "text",
  "file_path": "text",
  "commit_message": "text",
  "base_branch": "text",
  "connector_ref": "text",
  "store_type": "INLINE",
  "repo_name": "text",
  "is_harness_code_repo": true
 },
 "integration": {
  "identifier": "text",
  "orgIdentifier": "text",
  "projectIdentifier": "text",
  "scopes": [
   "text"
  ],
  "targets": [
   {
    "entityKind": "text",
    "entityType": "text",
    "entityIdentifiers": [
     "text"
    ]
   }
  ],
  "fieldMappings": [
   {
    "input": "text",
    "entityFieldSource": "text"
   }
  ]
 }
}
```
```
{
 "workflow_identifier": "text",
 "workflow_instance_identifier": "text",
 "version": "text",
 "pipeline_identifiers": [
  "text"
 ],
 "worker_agent_identifiers": [
  "text"
 ],
 "pipeline_org_identifier": "text",
 "pipeline_project_identifier": "text",
 "workflow_org_identifier": "text",
 "workflow_project_identifier": "text",
 "status": "SUCCESS",
 "error_message": "text"
}
```
| [Previous Get Workflow Versions](../../../../api-reference/more-products-apis/internal-developer-portal/workflow-library/get-workflow-versions.md) | [Next List Workflows](../../../../api-reference/more-products-apis/internal-developer-portal/workflow-library/list-workflows.md) |

Last updated 2 minutes ago

Was this helpful?