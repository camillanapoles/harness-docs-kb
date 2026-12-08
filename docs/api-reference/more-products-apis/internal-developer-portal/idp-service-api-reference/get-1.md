---
title: "get-1"
path: /api-reference/more-products-apis/internal-developer-portal/idp-service-api-reference/get-1.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Responses

default

default response

application/json

resource string Optional

get/health

```
GET /health HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "metaData": {
  "ANY_ADDITIONAL_PROPERTY": {}
 },
 "resource": "text",
 "responseMessages": [
  {
   "code": "DEFAULT_ERROR_CODE",
   "level": "INFO",
   "message": "text",
   "exception": {
    "cause": {
     "stackTrace": [
      {
       "classLoaderName": "text",
       "moduleName": "text",
       "moduleVersion": "text",
       "methodName": "text",
       "fileName": "text",
       "lineNumber": 1,
       "nativeMethod": true,
       "className": "text"
      }
     ],
     "message": "text",
     "suppressed": [
      {
       "stackTrace": [
        {
         "classLoaderName": "text",
         "moduleName": "text",
         "moduleVersion": "text",
         "methodName": "text",
         "fileName": "text",
         "lineNumber": 1,
         "nativeMethod": true,
         "className": "text"
        }
       ],
       "message": "text",
       "localizedMessage": "text"
      }
     ],
     "localizedMessage": "text"
    },
    "stackTrace": [
     {
      "classLoaderName": "text",
      "moduleName": "text",
      "moduleVersion": "text",
      "methodName": "text",
      "fileName": "text",
      "lineNumber": 1,
      "nativeMethod": true,
      "className": "text"
     }
    ],
    "message": "text",
    "suppressed": [
     {
      "stackTrace": [
       {
        "classLoaderName": "text",
        "moduleName": "text",
        "moduleVersion": "text",
        "methodName": "text",
        "fileName": "text",
        "lineNumber": 1,
        "nativeMethod": true,
        "className": "text"
       }
      ],
      "message": "text",
      "localizedMessage": "text"
     }
    ],
    "localizedMessage": "text"
   },
   "failureTypes": [
    "EXPIRED"
   ],
   "failureSubTypes": [
    "UNKNOWN_FAILURE_REASON"
   ],
   "additionalInfo": {
    "ANY_ADDITIONAL_PROPERTY": "text"
   }
  }
 ]
}
```
| [Previous IDP Service API Reference](../../../../api-reference/more-products-apis/internal-developer-portal/idp-service-api-reference.md) | [Next Forward Proxy 1](../../../../api-reference/more-products-apis/internal-developer-portal/idp-service-api-reference/forward-proxy-1.md) |

Last updated 2 minutes ago

Was this helpful?