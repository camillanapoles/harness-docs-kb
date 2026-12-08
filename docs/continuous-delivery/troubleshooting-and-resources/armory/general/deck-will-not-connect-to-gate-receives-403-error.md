---
title: "deck-will-not-connect-to-gate-receives-403-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/deck-will-not-connect-to-gate-receives-403-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Deck will not connect to Gate, all GUI aspects of Spinnaker are not working as expected. This can happen during the initial installation, or possible later on if infrastructure changes or configurations are reset. This is particularly noticeable for organizations that run tight internal network security and firewalls.

### CauseDirect link to heading(cause)

One of the causes of this can be internal firewall infrastructures. Certain organizations have very restrictive firewall settings that require very specific URLs to be opened up so that Spinnaker can work as intended. Note: This is an esoteric issue, please check with organizational ops and infrastructure teams to ensure this is relevant to you.

| [Previous Debugging Slow Orca Performance](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/debugging-slow-orca-performance.md) | [Next Define Application attributes using Dinghy](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/define-application-attributes-using-dinghy.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.