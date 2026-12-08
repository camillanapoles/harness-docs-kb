---
title: "delegate-details-api"
path: /harness-ai/troubleshooting-and-resources/troubleshooting/delegate-details-api.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
### Problem StatementDirect link to heading(problem-statement)

How to identify if the delegate is disconnected using api ?

### ResolutionDirect link to heading(resolution)

Delegate status can be seen in the UI however it always helps if there is a progrmatic way of get the status of the delegates along with some other delegate details.

We have a graphql api function that helps us provide such details. We can parse the response to get name , ip of the delegate version and connection status information.

Below is an example graphql api for the same:

```
  nodes {

   delegateName

   ip

   status

   disconnected

   version

   hostName

   lastHeartBeat

  }

 }

}
```
| [Previous Troubleshooting](../../../harness-ai/troubleshooting-and-resources/troubleshooting.md) | [Next Delegate installation error in GKE](../../../harness-ai/troubleshooting-and-resources/troubleshooting/delegate-installation-gke-error.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.