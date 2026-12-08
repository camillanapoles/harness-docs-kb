---
title: "custom-runjobs-intermittently-failing-with-access-denied-to-application-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/custom-runjobs-intermittently-failing-with-access-denied-to-application-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

A custom runjob stage in Armory Spinnaker 2.26.0 or earlier fails with the following error displayed in the UI: `Exception - Access denied to application - required authorization: READ` No permission or configuration changes have been applied prior to this failure, and the same stage successfully completes at an intermittent basis.

### CauseDirect link to heading(cause)

This is a known issue that has been addressed in Armory Spinnaker 2.26.1, specifically in Orca:[https://github.com/spinnaker/orca/pull/4134](https://github.com/spinnaker/orca/pull/4134) The issue stems from Orca passing an application name to Clouddriver to ask for permissions, however no such application actually exists. In order to confirm this indeed is the case for a particular execution failure, look at the Clouddriver log for the following error: `FiatAccessDeniedExceptionHandler : Encountered exception while processing request GET:/{}applications/`

And confirm it is not an application that exists in your environment.

| [Previous Custom RunJobs intermittently failing \(Cannot Access Properties of Application\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/custom-runjobs-intermittently-failing-cannot-access-properties-of-application.md) | [Next Customer User does not have access to create Change Request](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/customer-user-does-not-have-access-to-create-change-request.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.