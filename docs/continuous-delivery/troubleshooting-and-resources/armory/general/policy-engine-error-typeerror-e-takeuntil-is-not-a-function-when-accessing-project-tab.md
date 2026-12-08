---
title: "policy-engine-error-typeerror-e-takeuntil-is-not-a-function-when-accessing-project-tab"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-error-typeerror-e-takeuntil-is-not-a-function-when-accessing-project-tab.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Users may encounter the following error when accessing the `Projects Tab` in the Spinnaker Console UI, while the Policy Engine plugin is enabled:

```
TypeError: e.takeUntil is not a function
  at Hr.componentDidMount (https://testapi.armory.io/plugins/deck/Armory.PolicyEngine/0.2.0-rc/index.js:18:39048)
  at Ji (https://test.armory.io/3.js:370968:132)
  at Sj (https://test.armory.io/3.js:371011:229)
  at push.exports.unstable_runWithPriority (https://test.armory.io/3.js:371086:467)
  at cg (https://test.armory.io/3.js:370878:325)
  at Jj (https://test.armory.io/3.js:371004:370)
  at yj (https://test.armory.io/3.js:370995:376)
  at https://test.armory.io/3.js:370879:115
  at push.exports.unstable_runWithPriority (https://test.armory.io3.js:467)
  at cg (https://test.armory.io/3.js:370878:325)
```
### CauseDirect link to heading(cause)

Code changes need to be made to Policy Engine to make it compatible changes in Spinnaker

| [Previous Pods Running Jobs or Scripts Remain After Completed State](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pods-running-jobs-or-scripts-remain-after-completed-state.md) | [Next Policy Engine - No Policy Decision Detected, missing spinnaker.persistence.pipelines](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-no-policy-decision-detected-missing-spinnaker-persistence-pipelines.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.