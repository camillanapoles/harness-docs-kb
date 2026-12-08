---
title: "get-layouts-v4"
path: /api-reference/more-products-apis/internal-developer-portal/layouts-v4/get-layouts-v4.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Layouts V4. Layouts that are missing, or whose yaml would crash the renderer, are never returned as stored. They are replaced in-memory \(never persisted\) with the seeded default for their entity kind, with `malformed` set to true and the stored yaml preserved in `rawYaml` so the user can fix it themselves.

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Layout V4 response

application/json

get/v4/layout

```
GET /v4/layout HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "response": {
  "entityLayouts": [
   {
    "kind": "text",
    "kindIcon": "text",
    "customKind": true,
    "displayName": "text",
    "defaultLayout": {
     "name": "text",
     "displayName": "text",
     "yaml": "text",
     "defaultYaml": "text",
     "description": "text",
     "type": "text",
     "entityKind": "text",
     "entityType": "text",
     "harnessManaged": true,
     "malformed": true,
     "rawYaml": "text"
    },
    "overrides": [
     {
      "name": "text",
      "displayName": "text",
      "yaml": "text",
      "defaultYaml": "text",
      "description": "text",
      "type": "text",
      "entityKind": "text",
      "entityType": "text",
      "harnessManaged": true,
      "malformed": true,
      "rawYaml": "text"
     }
    ]
   }
  ],
  "sidenavLayout": {
   "name": "text",
   "displayName": "text",
   "yaml": "text",
   "defaultYaml": "text",
   "description": "text",
   "type": "text",
   "entityKind": "text",
   "entityType": "text",
   "harnessManaged": true,
   "malformed": true,
   "rawYaml": "text"
  },
  "defaultLayout": {
   "name": "text",
   "displayName": "text",
   "yaml": "text",
   "defaultYaml": "text",
   "description": "text",
   "type": "text",
   "entityKind": "text",
   "entityType": "text",
   "harnessManaged": true,
   "malformed": true,
   "rawYaml": "text"
  },
  "newModifiedConfig": {
   "ANY_ADDITIONAL_PROPERTY": {
    "kind": "text",
    "kindIcon": "text",
    "customKind": true,
    "displayName": "text",
    "defaultLayout": {
     "name": "text",
     "displayName": "text",
     "yaml": "text",
     "defaultYaml": "text",
     "description": "text",
     "type": "text",
     "entityKind": "text",
     "entityType": "text",
     "harnessManaged": true,
     "malformed": true,
     "rawYaml": "text"
    },
    "overrides": [
     {
      "name": "text",
      "displayName": "text",
      "yaml": "text",
      "defaultYaml": "text",
      "description": "text",
      "type": "text",
      "entityKind": "text",
      "entityType": "text",
      "harnessManaged": true,
      "malformed": true,
      "rawYaml": "text"
     }
    ]
   }
  }
 }
}
```
| [Previous Layouts V4](../../../../api-reference/more-products-apis/internal-developer-portal/layouts-v4.md) | [Next Namespace](../../../../api-reference/more-products-apis/internal-developer-portal/namespace.md) |

Last updated 2 minutes ago

Was this helpful?