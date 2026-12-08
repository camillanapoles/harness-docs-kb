---
title: "adding-a-group-with-many-members-to-application-times-out-in-gcp"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/adding-a-group-with-many-members-to-application-times-out-in-gcp.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization using Spinnaker and Google Cloud Platform \(GCP\) may run into API rate limiting issues involving Fiat Managed Service Accounts. These rate limits can cause errors, timeouts, and general non-responsiveness when the expectation is full functionality. Example Error: `202X-XX-XX XX:XX:XX.453 WARN 1 — [ scheduling-1] s.f.r.g.GoogleDirectoryUserRolesProvider : [] Failed to fetch groups for user xx####x#-xx#x-##xx-x#x#-###c####x#x#@managed-service-account: Invalid Input: memberKey"`

### CauseDirect link to heading(cause)

Spinnaker uses `Google Workspaces API` to manage and run `FIAT` Managed Services, resulting in consistent, frequent API calls when calling managed service accounts. The results are that an organization can be temporarily blocked and rate limited due to excessive usage. Specifically, requests are made to Google APIs whenever pipelines execute using the managed service account from an automated trigger, causing multiple API calls for routine deployments.

| [Previous Accounts with liveManifestCalls Set to True Have Incorrect Dynamic Lookup Results](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/accounts-with-livemanifestcalls-set-to-true-have-incorrect-dynamic-lookup-results.md) | [Next Adding a Lambda Account Overwrites Existing AWS Accounts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/adding-a-lambda-account-overwrites-existing-aws-accounts.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.