---
title: "aws-lambda-plugin-stage-does-not-populate-the-existing-functions"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/aws-lambda-plugin-stage-does-not-populate-the-existing-functions.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Functions that had been created in Spinnaker, and cached by Clouddriver, do not get populated by the AWS Lambda Plugin in the Spinnaker UI. The UI would show the following instead:

### CauseDirect link to heading(cause)

This is a known issue, and impacts configuring AWS Lambda on a new AWS account. The issue stems from accounts getting merged by index and not by name. The Github issue is noted at: [https://github.com/spinnaker/spinnaker/issues/6271](https://github.com/spinnaker/spinnaker/issues/6271)The Armory documentation about the issue can be found here:[https://docs.armory.io/docs/release-notes/rn-armory-spinnaker/armoryspinnaker\_v2-26-1/\#lambda-ui-issue](https://docs.armory.io/docs/release-notes/rn-armory-spinnaker/armoryspinnaker_v2-26-1/#lambda-ui-issue)

| [Previous AWS Lambda & Custom Webhook Stages](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/aws-lambda-and-custom-webhook-stages.md) | [Next AWS RDS Certificate Update](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/aws-rds-certificate-update.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.