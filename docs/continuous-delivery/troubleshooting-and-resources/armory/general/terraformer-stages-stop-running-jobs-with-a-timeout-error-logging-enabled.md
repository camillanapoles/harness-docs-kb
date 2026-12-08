---
title: "terraformer-stages-stop-running-jobs-with-a-timeout-error-logging-enabled"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/terraformer-stages-stop-running-jobs-with-a-timeout-error-logging-enabled.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Users may find that their Terraformer Stages show an error with an `Exception (Monitor Run Terraform) timeout` in the Spinnaker Console while having Terraform Logging Enabled

Customers also have `spec.spinnakerConfig.profiles.terraformer.logging.remote.enabled` value set to `true` in their Spinnaker Configuration. spec: spinnakerConfig: profiles: terraformer: logging: remote: enabled: true

or set to `true` in Halyard in the hal config profiles directory e.g. \(`~/.hal/default/profiles/`\) in the `terraform-local.yml` file logging: remote: enabled: true

### CauseDirect link to heading(cause)

The logging and metrics for Terraformer is enabled and set to an endpoint which is unreachable. [https://docs.armory.io/docs/armory-admin/terraform-enable-integration/\#logging-and-metrics](https://docs.armory.io/plugins/terraform/install/armory-cd/#logging-and-metrics)

| [Previous Terraformer Only Takes Input from a Single File from Github](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraformer-only-takes-input-from-a-single-file-from-github.md) | [Next terraformer Version doesn't render in pipeline JSON by default](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraformerversion-doesnt-render-in-pipeline-json-by-default.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.