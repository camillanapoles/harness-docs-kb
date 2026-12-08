---
title: "how-to-specify-an-application-owner-with-dinghy"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-specify-an-application-owner-with-dinghy.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

When defining an application spec with Dinghy - the user would like to specify the `Owner field`, sometimes referred to as the `e-mail field` in the Applications view.

### PrerequisitesDirect link to heading(prerequisites)

Fully configured and enabled Dinghy service: [https://docs.armory.io/docs/armory-admin/dinghy-enable/](https://docs.armory.io/continuous-deployment/armory-admin/dinghy-enable/)

### InstructionsDirect link to heading(instructions)

The parameter to set Owner field when creating an application with Dinghy is "email". It should reside within the "spec" configuration section of the Dinghyfile: `"spec": {` `"email": ""` `},` [https://docs.armory.io/docs/spinnaker-user-guides/using-dinghy/\#basic-format](https://docs.armory.io/continuous-deployment/spinnaker-user-guides/using-dinghy/#basic-format)

| [Previous How to Set up Least Privilege Access with Fiat](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-set-up-least-privilege-access-with-fiat.md) | [Next How to Switch Packer's Powershell provisioner](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-switch-packers-powershell-provisioner.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.