---
title: "update-compile-and-execute-environment"
path: /api-reference/more-products-apis/internal-developer-portal/environment-proxy/update-compile-and-execute-environment.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

put

Authorizations

Path parameters

environment-id string Required

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

environment\_blueprint\_version string Optional

Version of the environment blueprint \(e.g., v1.0.0\)

based\_on\_identifier string Optional

Reference to the environment this is based on in format environment:account.orgIdentifier.projectIdentifier/identifier

overrides string Optional

target\_state string Optional

Target state for the environment

inputs string Optional

Inputs for the environment as YAML/JSON string \(e.g., ttl, resources\)

Responses

200

OK

application/json

response object Optional

The compile/execute response from the environment orchestrator.

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

put/v1/idp-environments/\{environment-id\}

```
PUT /v1/idp-environments/{environment-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 126

{
 "environment_blueprint_version": "text",
 "based_on_identifier": "text",
 "overrides": "text",
 "target_state": "text",
 "inputs": "text"
}
```
```
{
 "response": {},
 "governance_metadata": {}
}
```
| [Previous Create Compile And Execute Environment](../../../../api-reference/more-products-apis/internal-developer-portal/environment-proxy/create-compile-and-execute-environment.md) | [Next Delete Environment](../../../../api-reference/more-products-apis/internal-developer-portal/environment-proxy/delete-environment.md) |

Last updated 3 minutes ago

Was this helpful?