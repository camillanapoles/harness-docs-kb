---
title: "errors-dont-propagate-from-child-to-parent-pipelines"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/errors-dont-propagate-from-child-to-parent-pipelines.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Error messages don't propagate from child to parent pipelines if they occur in stages configured to `ignore the failure`. In these instances, the parent pipeline will not have enough information to appropriately handle the child pipeline's error.

### CauseDirect link to heading(cause)

This happens when a stage in the child pipeline has been set to `ignore the failure` if the stage fails \(under `Execution Options`\). If an error occurs in this stage, Spinnaker still considers the pipeline successful because the failure was ignored due to the setting, and even though the stage execution will display an error, the pipeline execution is not considered as "having failed" and will not signal as such. *note* Certain types of error will cause the entire pipeline to fail, even if the stage is set to `ignore the failure`. In the case of these "grand failures," Parent pipelines may fail.

| [Previous Error- You cannot delete this application because it has server groups](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/error-you-cannot-delete-this-application-because-it-has-server-groups.md) | [Next Errors in deploying Dinghy while using AWS elastic cache with encryption in transit](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/errors-in-deploying-dinghy-while-using-aws-elastic-cache-with-encryption-in-transit.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.