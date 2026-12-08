---
title: "error-you-cannot-delete-this-application-because-it-has-server-groups"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/error-you-cannot-delete-this-application-because-it-has-server-groups.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When attempting to delete an application using the Spinnaker Console UI, the following error is returned: `Delete Application - You cannot delete this application because it has server groups` The UI shows the following:

After a while, either the screen logs out or the following error is seen:

### CauseDirect link to heading(cause)

This error is seen because there are Server Groups associated with the application, and they need to be removed.

| [Previous Error when deploying manifest kind CSIDriver with Armory Agent](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/error-when-deploying-manifest-kind-csidriver-with-armory-agent.md) | [Next Errors don't propagate from child to parent pipelines if they occur in stages configured to "ignore](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/errors-dont-propagate-from-child-to-parent-pipelines.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.