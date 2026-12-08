---
title: "drone-email-plugin"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/drone-email-plugin.md
depth: 5
in_degree: 4
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to use the Email plugin to export reports and artifacts by email
- How to send with username and password authentication
- How to send data in the email body
- How to send data as an attachment

## Before you beginDirect link to heading(before-you-begin)
- **Harness account**: You need a Harness account with CI module access.
- **SMTP configuration**: [Add an SMTP configuration in Harness](../../../../../harness-platform/new-experience/harness-platform-resources/notifications-and-banners/add-smtp-configuration.md) before using the Email plugin.
- **CI pipeline**: You need a CI pipeline with steps that produce the artifact you want to email.

You can use the [Email plugin](https://github.com/harness-community/drone-email) to export reports, data, and other artifacts by email.

### Use the Email pluginDirect link to heading(use-the-email-plugin)
1. [Add an SMTP configuration in Harness](../../../../../harness-platform/new-experience/harness-platform-resources/notifications-and-banners/add-smtp-configuration.md). **Username** and **Password** are not required.
2. Make sure your pipeline produces the artifact that you wan to include in the email, such as a `.txt`, `.html`, or `.csv` file. For example:
```
         - step:
type: Run
name: Run_1
identifier: Run_1
spec:
connectorRef: YOUR_DOCKER_CONNECTOR_ID
image: alpine
shell: Sh
command: |-
touch test.html
echo "My Test HTML" > test.html
cat test.html
```
3. Use the Email plugin in a [Plugin step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md), for example:
```
         - step:
type: Plugin
name: Plugin_1
identifier: Plugin_1
spec:
connectorRef: YOUR_DOCKER_CONNECTOR_ID
image: plugins/email ## This is the email plugin image.
settings:
from.name: Harness CI ## The sender name
from.address: sender@mysite.com ## The email address to send the notification from. Can be the same as the From Address in your Harness SMTP configuration.
recipients: test@mysite.com ## List of recipients to send the email to (besides the commit author).
host: smtp.somesmtpserver.com ## SMTP server address from your Harness SMTP configuration.
port: "25" ## SMTP server port from your Harness SMTP configuration.
skip_verify: "true" ## Set to 'true' to skip cert verification.
subject: somesubject ## Subject line.
body: file:///harness/test.html ## The email body. This can be an inline template or a URL. `file:///` is allowed.
recipients_only: true
```perl
For information about Email plugin settings, go to the [Email plugin documentation](https://github.com/harness-community/drone-email).

For information about the Plugin step settings, go to the [Plugin step settings documentation](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md).

### Send with username and password authenticationDirect link to heading(send-with-username-and-password-authentication)

You do not need to provide the SMTP `username` and `password`, but you can include these parameters if you want or need to. For information about Email plugin settings, including the `username` and `password`, go to the [Email plugin documentation](https://github.com/harness-community/drone-email).

### Send data in the bodyDirect link to heading(send-data-in-the-body)

You can send the data either in the body of the email or as an attachment.

Here is an example of a Plugin step where the data is in the email body.

### Send data as an attachmentDirect link to heading(send-data-as-an-attachment)

Here is an example of a Plugin step where the data is sent as an attachment.

## TroubleshootingDirect link to heading(troubleshooting)

A step fails unexpectedly

Contact [Harness Support](mailto:support@harness.io).

## Next stepsDirect link to heading(next-steps)
- Go to [Email plugin documentation](https://github.com/harness-community/drone-email) to see all available plugin settings.
- Go to [Plugin step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) to configure the Plugin step.

| [Previous Publish anything to the Artifacts tab](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md) | [Next Run Tests](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests.md) |

Last updated 1 month ago

Was this helpful?
```
       - step:
         type: Plugin
         name: Plugin_1
         identifier: Plugin_1
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: plugins/email
          settings:
           from.name: Harness CI
           from.address: sender@mysite.com
           recipients: test@mysite.com
           host: smtp.somesmtpserver.com
           port: "25"
           skip_verify: "true"
           subject: somesubject
           body: file:///harness/test.html
           recipients_only: true
```
```perl
       - step:
         type: Plugin
         name: Plugin_1
         identifier: Plugin_1
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: plugins/email
          settings:
           from.name: Harness CI
           from.address: sender@mysite.com
           recipients: test@mysite.com
           host: smtp.somesmtpserver.com
           port: "25"
           skip_verify: "true"
           subject: somesubject
           body: somebody
           attachment: /harness/test.html
           recipients_only: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.