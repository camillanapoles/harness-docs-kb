---
title: "validator-validate-halvalidator-detected-a-fatal-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/validator-validate-halvalidator-detected-a-fatal-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After upgrading Operator to version 1.4.1\+ and Halyard to 1.12.0\+, the following errors are seen on the Operator logs. It should be noted there were no changes to the Canary configs before and after the upgrade.

```
{"level":"info","ts":.....,"logger":"spinvalidate","msg":"Validator *validate.halValidator detected a fatal error"}
{"level":"error","ts":...,"logger":"spinvalidate","msg":"\nSpinnakerService validation failed:\njson: cannot unmarshal number into Go struct field PrometheusCanaryServiceIntegration.metadataCachingIntervalMS of type bool\n
```
Despite the removal of the field `metadataCachingIntervalMS` from the canary configs, the error remains in the Operator logs.

### CauseDirect link to heading(cause)

Armory Engineering is aware of the issue. This has been identified to be an issue while parsing the configuration for Prometheus within Operator. It is a bug introduced when migrating the validators to operator.

| [Previous Utilizing Kustomize of remote base in a different Git Repo](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/utilizing-kustomize-of-remote-base-in-a-different-git-repo.md) | [Next Viewing Pipelines as JSON and Developing Dinghy JSON Code](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/viewing-pipelines-as-json-and-developing-dinghy-json-code.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.