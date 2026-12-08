---
title: "update-check-details-for-given-checkid"
path: /api-reference/more-products-apis/internal-developer-portal/checks/update-check-details-for-given-checkid.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update check details for given checkId

put

Authorizations

Path parameters

check-id string Required

Check Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Default response for Save/Edit operations

application/json

status string Required

put/v1/checks/\{check-id\}

```
PUT /v1/checks/{check-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 463

{
 "check_details": {
  "identifier": "text",
  "name": "text",
  "description": "text",
  "expression": "text",
  "tags": [
   "text"
  ],
  "custom": true,
  "rule_description": "text",
  "rule_strategy": "ALL_OF",
  "rules": [
   {
    "identifier": "text",
    "data_source_identifier": "text",
    "data_point_identifier": "text",
    "operator": "text",
    "value": "text",
    "input_values": [
     {
      "key": "text",
      "value": "text"
     }
    ],
    "rule_description": "text"
   }
  ],
  "harness_managed": true,
  "default_behaviour": "PASS",
  "fail_message": "text",
  "percentage": 1
 }
}
```
```
{
 "status": "text"
}
```
| [Previous Get check details for given checkId](../../../../api-reference/more-products-apis/internal-developer-portal/checks/get-check-details-for-given-checkid.md) | [Next Delete check details for given checkId](../../../../api-reference/more-products-apis/internal-developer-portal/checks/delete-check-details-for-given-checkid.md) |

Last updated 3 minutes ago

Was this helpful?