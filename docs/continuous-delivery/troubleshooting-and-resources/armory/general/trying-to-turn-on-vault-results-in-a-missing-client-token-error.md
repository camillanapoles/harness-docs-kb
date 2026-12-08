---
title: "trying-to-turn-on-vault-results-in-a-missing-client-token-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/trying-to-turn-on-vault-results-in-a-missing-client-token-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Cause <a href="#cause" id="cause"></a>
Operator and go-yaml-tools with namespace support do not currently support dedicated secrets containers using Vault Enterprise.
```
| [Previous Troubleshooting Gate/Deck CORS Issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/troubleshooting-gate-deck-cors-issues.md) | [Next Unable to add ECS cluster to Spinnaker \(not authorized\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-add-ecs-cluster-to-spinnaker-not-authorized.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When trying to enable Vault on Spinnaker, it results in this error SpinnakerService validation failed: error fetching vault token - error logging into vault using kubernetes auth: Error making API request.

```
Code: 500. Errors:
* namespace not authorized