---
title: "how-to-switch-packers-powershell-provisioner"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-switch-packers-powershell-provisioner.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

When baking Windows AMIs, back-to-back bakes may fail on a seemingly random, intermittent basis. Since there are [multiple open Packer issues](https://github.com/hashicorp/packer/issues?q=is%3Aissue+is%3Aopen+powershell) with how Powershell scripts and their environment variables are handled, it has been observed that switching the Powershell provisioner from `winRM` to `SSH` addresses this issue.

### PrerequisitesDirect link to heading(prerequisites)

Administrator access to the Spinnaker environment.

### InstructionsDirect link to heading(instructions)

Apply the following changes to the Packer config:
- In the `variables` block, change: `"aws_winrm_username": null` to: `"aws_ssh_username": "Administrator"`\* ````In the ```builders``` block, change: ```"communicator": "winrm"``` to: ```"communicator": "ssh"```*```` In the `provisioner` block, add the following: `"execute_command": "powershell -executionpolicy bypass \"& { if (Test-Path variable:global:ProgressPreference){$global:ProgressPreference='SilentlyContinue'};. {{.Vars}}; &'{{.Path}}'; exit $LastExitCode }\""` Then, in the Spinnaker configuration manifest
- Under `virtualizationSettings`, change: `winRmUserName` to: `sshUserName: Administrator`\* Save and apply the changes to the environment

| [Previous How to specify an application Owner with Dinghy](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-specify-an-application-owner-with-dinghy.md) | [Next How to Tag EBS Volumes with Spinnaker using Launch Templates in AWS](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-tag-ebs-volumes-with-spinnaker-using-launch-templates-in-aws.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.