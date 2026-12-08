---
title: "configuring-aws-createservergrouptask-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/configuring-aws-createservergrouptask-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When configuring AWS account using **EAP \(External Account Plugin\)** and an account name is not configured, the following error can appear in the logs:

```
error running CreateServerGroupTask for pipeline "Credentials not found" error.
```
### CauseDirect link to heading(cause)

Orca uses a property called: `default.bake.account`. The expectation is that AWS AMI images are registered in the defined default account using Rosco, and from there, we share those AMIs with the `deploy` account upon deployment. The default value for `default.bake.account` is the named `default`if it is not defined within Orca. If the default value is called, and there isn't an `account` named `default`, administrators will need to set one in the `~/.hal/default/profiles/orca.yml` file in Halyard or in the `spec.spinnakerConfig.profiles.orca`section in Operator, with the account that is the source of the custom AWS AMIs. If the default account is missing, the value further falls back to the information defined in the `spec.spinnakerConfig.config.providers.aws.primaryAccount` section which may not be the same and may not have the AMI images.

| [Previous Configure Spinnakers External Account Configuration with Vault](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/configure-spinnakers-external-account-configuration-with-vault.md) | [Next Configuring Azure Named profiles with Terraformer](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/configuring-azure-named-profiles-with-terraformer.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.