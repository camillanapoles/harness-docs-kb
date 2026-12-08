---
title: "pods-running-jobs-or-scripts-remain-after-completed-state"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pods-running-jobs-or-scripts-remain-after-completed-state.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Pods launched and completed for running jobs or scripts remain even after completion state. They do not automatically clean themselves after completion

### CauseDirect link to heading(cause)

Kubernetes doesn't have an automated way to clean up jobs without enabling a feature flag on the master \(which isn't possible on *most* managed Kubernetes services\). Spinnaker project also opted to *not* clean up jobs on completion because we found that our primary users didn't have any logging infrastructure in place to view logs after the fact which means that debugging jobs would be impossible for some users.

| [Previous Pods Going to Unhealthy State due to Zombie Processes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pods-going-to-unhealthy-state-due-to-zombie-processes.md) | [Next Policy Engine Error \(TypeError- e.takeUntil is not a function\) when Accessing Project Tab](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-error-typeerror-e-takeuntil-is-not-a-function-when-accessing-project-tab.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.