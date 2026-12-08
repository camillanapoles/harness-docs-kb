---
title: "spel-expression-issue-must-be-of-type-string-integer"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spel-expression-issue-must-be-of-type-string-integer.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Error noticed: `spec.endpoints.metricRelabelings.replacement in body must be of type string: "integer"`This error indicates that replacement expects a string instead of an integer. In the CRD some values may contain Regex expressions like `${}`. These characters in Spinnaker are used to evaluate SPEL expressions. There is a way to escape these characters but doesn't work for numbers at this time.

### CauseDirect link to heading(cause)

Spinnaker is evaluating the expression and returning an integer causing the error.

| [Previous SpEL expression failure interpreting dollar sign bracket with Terraform Templates](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spel-expression-failure-interpreting-with-terraform-templates.md) | [Next Spinnaker Access denied error with Armory Agent deployed and FIAT enabled \(Exception \(Monitor Pipeli](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-access-denied-error-with-armory-agent-deployed-and-fiat-enabled-exception-monitor.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.