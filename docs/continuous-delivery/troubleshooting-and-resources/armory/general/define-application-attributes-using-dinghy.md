---
title: "define-application-attributes-using-dinghy"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/define-application-attributes-using-dinghy.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Uses may want to define the application attributes as a part of their Dinghy process.

### PrerequisitesDirect link to heading(prerequisites)

Some attributes can only be defined if available. For example, if the cloud provider doesn't exist, it cannot be defined otherwise an error may occur. Likewise, for Permissions, customers must [follow group definitions defined and created in FIAT](https://docs.armory.io/armory-enterprise/armory-admin/fiat-create-permissions/). Please note that these need to be created before adding as an attribute, or an error will occur. It is recommended that customers use the Spinnaker Console UI to guide themselves on their available options and then to define based on what can be chosen through the UI.

### InstructionsDirect link to heading(instructions)

Below is a sample of Application Attributes available

```
{
 "name": "AppExample-APP",
 "description": null,
 "email": "",
 "aliases": "",
 "repoType": "",
 "cloudProviders": [],
 "platformHealthOnly": "",
 "platformHealthOnlyShowOverride": "",
 "trafficGuards": [],
 "instancePort": "",
 "enableRestartRunningExecutions": "",
 "enableRerunActiveExecutions": "",
 "permissions": {
  "READ": [
  ],
  "WRITE": [
  ],
  "EXECUTE": [
  ]
 }
}
```
Customers can then define some of these attributes in the following method:

| [Previous Deck will not connect to Gate. Receives 403 Error.](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deck-will-not-connect-to-gate-receives-403-error.md) | [Next Delayed Image Push Pipeline Trigger](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/delayed-image-push-pipeline-trigger.md) |

Last updated 1 month ago

Was this helpful?
```perl
{
  "name": "AppExample-APP",
  "description": null,
  "email": "test@abc.com",
  "aliases": "",
  "repoType": "",
  "cloudProviders": [],
  "platformHealthOnly": "false",
  "platformHealthOnlyShowOverride": "false",
  "trafficGuards": [],
  "instancePort": "443",
  "enableRestartRunningExecutions": "false",
  "enableRerunActiveExecutions": "false",
  "permissions": {
   "READ": [
    "armory-devs",
    "armory-eng",
    "testexample2@armory.io",
    "testexample@armory.io"
   ],
   "WRITE": [
    "armory-eng",
    "testexample@armory.io"
   ],
   "EXECUTE": [
    "armory-eng",
    "testexample@armory.io"
   ]
  }
 }
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.