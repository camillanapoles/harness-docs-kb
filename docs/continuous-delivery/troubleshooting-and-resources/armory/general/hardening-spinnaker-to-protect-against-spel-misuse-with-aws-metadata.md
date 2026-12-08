---
title: "hardening-spinnaker-to-protect-against-spel-misuse-with-aws-metadata"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/hardening-spinnaker-to-protect-against-spel-misuse-with-aws-metadata.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

[SPEL expressions](https://spinnaker.io/docs/guides/user/pipeline/expressions/) are a useful feature which many customers use in Armory Enterprise. They allow customers to resolve dynamic values at pipeline execution time, but as with many tools, it is possible that it can be misused. The following are suggestions for a customer to harden their environment against misuse of SPEL expressions in Armory Enterprise to talk with the AWS Metadata services

### CauseDirect link to heading(cause)

An example of misusing SPEL expressions would involve having **an attacker with enough privilege to craft a pipeline that can evaluate SPEL expressions to talk to the AWS metadata service**. If an environment is left open, users can possibly attain the AWS credentials for the role that Spinnaker uses, thereby gaining the same permissions the hosts have running Spinnaker. Since Spinnaker itself often requires elevated permissions for a given environment, the actor will then be able to take the same action Spinnaker can with an AWS account.

| [Previous Hardening and Security Suggestions for Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/hardening-and-security-suggestions-for-spinnaker.md) | [Next Hashicorp Terraform GPG Rotation \(CodeCov vulnerability\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/hashicorp-terraform-gpg-rotation-codecov-vulnerability.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.