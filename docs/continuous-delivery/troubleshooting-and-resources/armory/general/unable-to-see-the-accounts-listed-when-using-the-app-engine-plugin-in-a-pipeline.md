---
title: "unable-to-see-the-accounts-listed-when-using-the-app-engine-plugin-in-a-pipeline"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-see-the-accounts-listed-when-using-the-app-engine-plugin-in-a-pipeline.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Service accounts do not show up in the server group. The drop down does not list the account, as seen in the following:

The Clouddriver logs may not show any access errors. The following errors may be seen in the Clouddriver logs upon restarting the Clouddriver pod: .s.c.a.s.AppengineCredentialsInitializer : Could not load account custhub-preprod-cc6a6465-aes for App Engine

com.google.api.client.googleapis.json.GoogleJsonResponseException: 403 Forbidden

```
{
 "code" : 403,
 "errors" : [ {
  "domain" : "global",
  "message" : "The caller does not have permission",
  "reason" : "forbidden"
 } ],
 "message" : "The caller does not have permission",
 "status" : "PERMISSION_DENIED"
}
```
### CauseDirect link to heading(cause)

The `403 errors` may be lost in the logs until the Clouddriver pod is restarted. This is because an AppEngine account with no access doesn’t stop Clouddriver from starting unlike other accounts that are set up in Clouddriver \(e.g. AWS, Kubernetes, etc\). AppEngine accounts are ***validated only on startup***. If the account doesn’t have access, then Clouddriver discards it and doesn’t try to validate again, and so, the errors will only show upon restart.

| [Previous Unable to retrigger a an existing pipeline from Spinnaker UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-retrigger-a-an-existing-pipeline-from-spinnaker-ui.md) | [Next Unexpected stale read warning-level messages in Front50 logs](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unexpected-stale-read-warning-level-messages-in-front50-logs.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.