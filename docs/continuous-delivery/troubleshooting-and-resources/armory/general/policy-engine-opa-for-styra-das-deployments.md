---
title: "policy-engine-opa-for-styra-das-deployments"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-opa-for-styra-das-deployments.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Policy Engine will return errors when using the OPA configuration using the following format for the OPA URL when also using Styra DAS \(Declarative Authorization Service\): `.../v1/data` For example, the following OPA URL: `http://opa.tempcompany.com/v1/data`

### CauseDirect link to heading(cause)

Styra DAS deployments require changes to the OPA URL to read policies. Policy Engine expects that policies are in separate file/package namespaces for OPA to consume. Styra DAS deployments place all policies in a single `rules.rego` package instead. The OPA URL needs to be adjusted as the policies will be in a different location for consumption.

| [Previous Policy Engine - No Policy Decision Detected, missing spinnaker.persistence.pipelines](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-no-policy-decision-detected-missing-spinnaker-persistence-pipelines.md) | [Next Policy Engine- PluginRuntimeException- Failed to write file 'plugins/Armory.PolicyEngine-policy-engi](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/policy-engine-pluginruntimeexception-failed.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.