---
title: "enable-basic-form-authentication-for-spinnaker-via-halyard"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/enable-basic-form-authentication-for-spinnaker-via-halyard.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If you want to enable Simple Auth for Spinnaker using Halyard: Create/update the `.hal//profiles/gate-local.yml` file, with these contents:

```
security.basicform.enabled: true
spring:
 security:
  user:
   name:
   password:
```
And then create/update the `.hal//profiles/settings-local.js`, with these contents `window.spinnakerSettings.authEnabled = true;`

Then, apply your change with `hal deploy apply`. To access Spinnaker, you will be prompted with a simple form to enter the username and password.

| [Previous Enable AWS CloudFormation](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enable-aws-cloudformation.md) | [Next Enable Detailed Logging / Debugging Mode in Spinnaker Environment Service](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enable-detailed-logging-debugging-mode-in-spinnaker-environment-service.md) |

Last updated 1 month ago

Was this helpful?