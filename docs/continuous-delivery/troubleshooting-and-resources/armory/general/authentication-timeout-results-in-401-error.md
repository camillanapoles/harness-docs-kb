---
title: "authentication-timeout-results-in-401-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/authentication-timeout-results-in-401-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

You may encounter the following error when a user attempts to login:

```
{
 error: "Unauthorized",
 message: "Authentication Failed: Error validating SAML message",
 status: 401,
 timestamp: 1553109495710
}
```
### CauseDirect link to heading(cause)

This issue occurs because of a known issue in Spring. Spinnaker does not accept SAML tokens signed by a user who authenticated more than 2 hours ago even if your authentication system allows it.

| [Previous Authenticate Against Jenkins](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/authenticate-against-jenkins.md) | [Next Authorization Configuration with File Based Role Definitions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/authorization-configuration-with-file-based-role-definitions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.