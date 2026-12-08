---
title: "policy-engine-no-policy-decision-detected-missing-spinnaker-persistence-pipelines"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-no-policy-decision-detected-missing-spinnaker-persistence-pipelines.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Even though it may appear that your declarations are correct, Policy Engine can possibly return the below error when initializing. `There was an error saving your pipeline: Policy Error: No policy decision detected. This is likely because a missing spinnaker.persistence.pipelines.before package.. [dismiss]`

### CauseDirect link to heading(cause)

Setting Policy Engine to `failOpen: false` can cause the issue if no policies are declared.When Spinnaker sends a specific payload via Policy Engine to OPA to be validated by a policy and the policy doesn't exist, it will return the error message. By default, with this setting Front50 will `fail close`.

| [Previous Policy Engine Error \(TypeError- e.takeUntil is not a function\) when Accessing Project Tab](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-error-typeerror-e-takeuntil-is-not-a-function-when-accessing-project-tab.md) | [Next Policy Engine - OPA for STYRA DAS Deployments](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-opa-for-styra-das-deployments.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.