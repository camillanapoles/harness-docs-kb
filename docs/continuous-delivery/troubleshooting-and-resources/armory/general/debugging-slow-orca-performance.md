---
title: "debugging-slow-orca-performance"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/debugging-slow-orca-performance.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Orca is displaying unresponsiveness and the following behavior is being observed:
- Tasks such as **Resize** or **Deploy** take much longer to complete. For example, as task that typically takes 1-3 minutes now takes 6-10 minutes.
- 30 second **Wait stages** take longer than 30 seconds to complete.

### CauseDirect link to heading(cause)

Under the hood, Orca uses Redis to store a queue of tasks to perform. During each polling cycle, Orca it will attempt to read any messages that haven’t been delivered and are past due. In some cases, these messages may be deemed “undelieverable” and requeued. If enough of these messages build up, you may experience a slow down in your Pipeline executions.

| [Previous Debugging Deployment Errors](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/debugging-deployment-errors.md) | [Next Deck will not connect to Gate. Receives 403 Error.](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deck-will-not-connect-to-gate-receives-403-error.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.