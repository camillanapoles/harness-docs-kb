---
title: "create-compile-and-execute-environment"
path: /api-reference/more-products-apis/internal-developer-portal/environment-proxy/create-compile-and-execute-environment.md
depth: 4
in_degree: 1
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

dryRun boolean Optional

When true, only compiles and validates the environment without creating entity or executing. When false \(default\), compiles, creates entity, and executes.

Default: `false`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

environment\_name string Required

environment\_identifier string Required

owner string Required

environment\_blueprint\_identifier string Required

environment\_blueprint\_version string Required

Version of the environment blueprint \(e.g., v1.0.0\)

based\_on\_identifier string Optional

Reference to the environment this is based on in format environment:account.orgIdentifier.projectIdentifier/identifier

overrides string Required

target\_state string Optional

Target state for the environment

inputs string Optional

Inputs for the environment as YAML/JSON string \(e.g., ttl, resources\)

type string Optional

Type of the environment \(e.g., ephemeral, persistent\)

tags string\[\]Optional

description string Optional

Responses

200

OK

application/json

response object Optional

The compile/execute response from the environment orchestrator.

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

post/v1/idp-environments

```
POST /v1/idp-environments HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 292

{
 "environment_name": "text",
 "environment_identifier": "text",
 "owner": "text",
 "environment_blueprint_identifier": "text",
 "environment_blueprint_version": "text",
 "based_on_identifier": "text",
 "overrides": "text",
 "target_state": "text",
 "inputs": "text",
 "type": "text",
 "tags": [
  "text"
 ],
 "description": "text"
}
```
```
{
 "response": {},
 "governance_metadata": {}
}
```
| [Previous Environment Proxy](../../../../api-reference/more-products-apis/internal-developer-portal/environment-proxy.md) | [Next Update Compile And Execute Environment](../../../../api-reference/more-products-apis/internal-developer-portal/environment-proxy/update-compile-and-execute-environment.md) |

Last updated 3 minutes ago

Was this helpful?