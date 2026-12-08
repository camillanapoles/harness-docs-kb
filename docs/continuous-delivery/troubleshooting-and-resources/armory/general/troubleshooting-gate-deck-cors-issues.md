---
title: "troubleshooting-gate-deck-cors-issues"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/troubleshooting-gate-deck-cors-issues.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

If you’re trying to hook up Spinnaker Gate and Deck and using different hostnames/domains for Gate and Deck, and you’re experiencing CORS issues \(where Gate is refusing connections from Deck\), you may need to modify Gate to support CORS from your Deck FQDN.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

For example, if you’re using `[gate.domain.com](http://gate.domain.com/)` for your Gate, and `[spinnaker.domain.com](http://spinnaker.domain.com/)` for your Deck, then go into your halconfig, `.hal/config`, into the relevant security section of your Halyard deployment configuration, and add the `corsAccessPattern` field, like this: deploymentConfigurations:
- name: default ... ... security: apiSecurity: ssl: enabled: false overrideBaseUrl: https://gate.domain.com corsAccessPattern: https://spinnaker.domain.com uiSecurity: ssl: enabled: false overrideBaseUrl: https://spinnaker.domain.com

| [Previous Troubleshooting AWS Role Assumptions in same AWS account or cross-accounts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/troubleshooting-aws-role-assumptions-in-same-aws-account-or-cross-accounts.md) | [Next Trying to turn on Vault results in a Missing Client Token Error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/trying-to-turn-on-vault-results-in-a-missing-client-token-error.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.