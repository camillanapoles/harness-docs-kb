---
title: "jobs-run-by-a-service-account-in-a-different-namespace-generates-generic-errors"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/jobs-run-by-a-service-account-in-a-different-namespace-generates-generic-errors.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Armory has found that when a job is configured to run as a specific service account, and it can't locate that service account within the same namespace context of the job, it will throw an exception in the Run Job Config tab:

```bash
Exception
Index -1 out of bounds for length 0
waitOnJobCompletion:
Internal Server Error
Index -1 out of bounds for length 0
```
The error is generic and doesn't provide much context. However, the error message in the Deploy Status tab is more indicative of the root cause: `Error creating: pods "test-job-name" is forbidden: error looking up service account namespace1/fake-sa: serviceaccount "fake-sa" not found` Please note that the error message in the Deploy Status tab is based on ephemeral data, and administrators may get the following message if it's been longer than Kubernetes has been configured to store events: `No recent events found - Kubernetes does not store events for long.`

### CauseDirect link to heading(cause)

Armory cannot find the service account specified in the job manifest because it doesn't exist, is misspelled, or is in a different namespace from the job itself.

| [Previous Jenkins Timeout Issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/jenkins-timeout-issues.md) | [Next JSONPath Update Allows Constraints on Additional Webhooks Payload Values \(Directory Specific\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/jsonpath-update-allows-constraints.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.