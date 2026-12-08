---
title: "dinghyfiles-with-defined-application-permissions-fails-to-create-update-pipelines-forbidden-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghyfiles-with-defined-application-permissions-fails-to-create-update-pipelines-forbidden-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers that define [application permissions](https://docs.armory.io/continuous-deployment/spinnaker-user-guides/using-dinghy/#application-permissions) via Dinghy may encounter an issue where it fails to create and update applications and pipelines.

```
{
 "application": "fiat-dinghytest",
 "spec": {
  "appmetadata": {
   "permissions": {
    "READ": [
     "spin-admin-test"
    ],
    "WRITE": [
     "spin-admin-test"
    ],
    "EXECUTE": [
     "spin-admin-test"
    ]
   }
  }
 },
 "pipelines": [
   {
     "application": "fiat-dinghytest”,
     "name": "DinghyValidation-Tests",
     "keepWaitingPipelines": false,
     "limitConcurrent": true,
     "stages": [
       {
         "name": "Wait",
          "refId": "1",
          "requisiteStageRefIds": [],
          "type": "wait",
          "waitTime": 30
        }
      ],
      "triggers": []
   }
 ]
}
```
The following errors may be found in the Dinghy logs.

### CauseDirect link to heading(cause)

The cause of this issue is due to Dinghy not having a Service Account/Fiat User assigned to it with adequate permissions. As a result, after the application and pipeline are created initially, an update fails because there are inadequate permissions to do so

| [Previous Dinghyfile updates do not trigger Slack notifications](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghyfile-updates-do-not-trigger-slack-notifications.md) | [Next Disable default repositories for Plugins on air-gapped environments and Specify the Repo](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/disable-default-repositories-for-plugins-on-air-gapped-environments-and-specify-the-repo.md) |

Last updated 4 days ago

Was this helpful?
```
time="2022-10-25T11:01:35Z" level=error msg="Failed to create application (Forbidden: {\"timestamp\":\"2022-10-25T11:01:35.821+00:00\",\"status\":403,\"error\":\"Forbidden\",\"message\":\"Access denied to application fiat-dinghytest - required authorization: READ\"})"
time="2022-10-25T11:01:35Z" level=error msg="Failed to update Pipelines for dinghyfile: Forbidden: {\"timestamp\":\"2022-10-25T11:01:35.821+00:00\",\"status\":403,\"error\":\"Forbidden\",\"message\":\"Access denied to application fiat-dinghytest - required authorization: READ\"}"
time="2022-10-25T11:01:36Z" level=error msg="Error processing Dinghyfile: Forbidden: {\"timestamp\":\"2022-10-25T11:01:35.821+00:00\",\"status\":403,\"error\":\"Forbidden\",\"message\":\"Access denied to application fiat-dinghytest - required authorization: READ\"}"
time="2022-10-25T11:01:36Z" level=error msg="ProcessPush Failed (other): Forbidden: {\"timestamp\":\"2022-10-25T11:01:35.821+00:00\",\"status\":403,\"error\":\"Forbidden\",\"message\":\"Access denied to application fiat-dinghytest - required authorization: READ\"}"
time="2022-10-25T11:01:36Z" level=error msg="Forbidden: {\"timestamp\":\"2022-10-25T11:01:35.821+00:00\",\"status\":403,\"error\":\"Forbidden\",\"message\":\"Access denied to application fiat-dinghytest - required authorization: READ\"}"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.