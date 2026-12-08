---
title: "get-data-points-data-for-scm-data-source"
path: /api-reference/more-products-apis/internal-developer-portal/scm-data-points/get-data-points-data-for-scm-data-source.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Response for getting the data point data

application/json

resource object Required

post/v1/data-sources/scm/data-point/values

```
POST /v1/data-sources/scm/data-point/values HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 418

{
 "request": {
  "token": "text",
  "repo_scm": "text",
  "repo_owner": "text",
  "repo_name": "text",
  "repo_branch": "text",
  "repo_sub_folder": "text",
  "account_identifier": "text",
  "org_identifier": "text",
  "project_identifier": "text",
  "through_delegate": true,
  "delegate_selectors": [
   "text"
  ],
  "data_source_location": {
   "data_points": [
    {
     "data_point_identifier": "text",
     "data_source_identifier": "text",
     "input_values": [
      {
       "key": "text",
       "value": "text"
      }
     ]
    }
   ]
  }
 }
}
```
```
{
 "resource": {}
}
```
| [Previous Scm Data Points](../../../../api-reference/more-products-apis/internal-developer-portal/scm-data-points.md) | [Next Scorecards](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards.md) |

Last updated 3 minutes ago

Was this helpful?