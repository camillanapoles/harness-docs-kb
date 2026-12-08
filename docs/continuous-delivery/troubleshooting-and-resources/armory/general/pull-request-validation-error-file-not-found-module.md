---
title: "pull-request-validation-error-file-not-found-module"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pull-request-validation-error-file-not-found-module.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When executing a PR Validation in GitHub on a new change \([https://docs.armory.io/docs/armory-admin/dinghy-enable/\#pull-request-validations](https://docs.armory.io/continuous-deployment/armory-admin/dinghy-enable/#pull-request-validations)\), users are unable to validate the execution. If users run ARM-CLI \([https://github.com/armory-io/arm](https://github.com/armory-io/arm)\) locally to validate the dinghyfile and modules, it returns no errors.When executing the PR Validation, there is an error about `File Not Found` on the modules

### CauseDirect link to heading(cause)

Executing a PR that includes a change to the **dinghyfile** along with a change to **modules** \(addition of them\*\* \*\*or removal of them\) causes the failure. This is because the PR validation is validating against the repo structure of the module files in the master branch at the time of execution. Because the modules are being added at the same time as the dinghyfile, they are "missing" because they do not already exist in the structure

| [Previous Provide Logs from Pods to Armory Support for Troubleshooting Purposes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/provide-logs-from-pods-to-armory-support-for-troubleshooting-purposes.md) | [Next Quiet the Echo Service](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/quiet-the-echo-service.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.