---
title: "fiat-ignores-x509-cert-and-check-role-provider-for-permissions"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/fiat-ignores-x509-cert-and-check-role-provider-for-permissions.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When a x509 cert is created, Fiat seems to ignore the roles in the cert and instead will search the Role Provider for the roles.

### CauseDirect link to heading(cause)

The user will need to make sure they have `x509.role-oid` set or Fiat will switch to loading from the Role Provider and won't merge the roles with the cert. This can cause Fiat to look at the External Role Providers instead of the cert, as there is no roles merged into the cert. Therefore to merge the role, the user will have to specify the role-oid.

| [Previous Failed to read manifest- "Exception \(Wait for Manifest to Stabilize. Unexpected Task Failure\)"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/failed-to-read-manifest-exception-wait-for-manifest-to-stabilize-unexpected-task-failure.md) | [Next FIAT unable to start in a CloudFoundry Environment](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/fiat-unable-to-start-in-a-cloudfoundry-environment.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.