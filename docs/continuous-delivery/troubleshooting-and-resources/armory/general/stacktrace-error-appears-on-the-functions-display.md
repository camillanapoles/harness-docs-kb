---
title: "stacktrace-error-appears-on-the-functions-display"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/stacktrace-error-appears-on-the-functions-display.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When a new application with a single function is created, the Deck UI will show a Stacktrace error as follows:The Stacktrace \(for example\) shows the following: TypeError: Cannot destructure property 'application' of 'this.state' as it is null. at FunctionActions\_FunctionActions.render \(https://preprod.spinnaker.armory.io/3.js:112515:203011\) at gi \(https://preprod.spinnaker.armory.io/3.js:222406:192\) at fi \(https://preprod.spinnaker.armory.io/3.js:222405:224\) at Rj \(https://preprod.spinnaker.armory.io/3.js:222487:490\) at Qj \(https://preprod.spinnaker.armory.io/3.js:222470:265\) at Kj \(https://preprod.spinnaker.armory.io/3.js:222470:194\) at yj \(https://preprod.spinnaker.armory.io/3.js:222463:172\) at https://preprod.spinnaker.armory.io/3.js:222347:115 at push.exports.unstable\_runWithPriority \(https://preprod.spinnaker.armory.io/3.js:222554:467\) The issue occurs frequently with AWS Lambda, preventing Lambda details from loading.

### CauseDirect link to heading(cause)

The following PR addresses the issue:[https://github.com/spinnaker/deck/pull/9199](https://github.com/spinnaker/deck/pull/9199)

| [Previous SSH Keys in Terraformer](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ssh-keys-in-terraformer.md) | [Next Stage Returns Error that Fargate Only Supports Network Mode awsvpc Even Though it is Configured](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/stage-returns-error-that-fargate-only-supports-network-mode-awsvpc-even-though-it-is-configured.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.