---
title: "infinite-authentication-loop-user-initially-authenticate-without-issue-but-loops-upon-timeout"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/infinite-authentication-loop-user-initially-authenticate-without-issue-but-loops-upon-timeout.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

End users may find that they they are able to initially able to sign in to an environment without issue. However, upon a timeout, the loop occurs between SAML authentication \(as an example, OKTA\) and the Spinnaker environment. Users cannot access the environment again unless they log out, and the log back in to the authenticator. At this point, users can access the environment once again

### CauseDirect link to heading(cause)

The temporary token between the authenticator and Spinnaker is still valid, but the Spinnaker Timeout Session has signed the user out. This causes a loop between Spinnaker and the Authenticator

| [Previous Increase timeouts on Agent Plugin and Agent to avoid network latency issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/increase-timeouts-on-agent-plugin-and-agent-to-avoid-network-latency-issues.md) | [Next Infinite UI Loop "Save Changes" stuck attempting to Save a JSON Canary Config in the Spinnaker UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/infinite-ui-loop-save-changes-config-in-the-spinnaker-ui.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.