---
title: "the-timeout-of-bake-stage-does-not-respect-the-timeout-in-bake-stage-configuration"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/the-timeout-of-bake-stage-does-not-respect-the-timeout-in-bake-stage-configuration.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Users may notice that although the configuration of `Fail Stage after a specific amount of time` for a bake stage in Spinnaker is set to 4.5 hours:The bake stage does not respect the set timeout limit. It would instead expire before that limit \(in this example, 4 hours\), although the baking process continues in the environment. The UI would show the following:

### CauseDirect link to heading(cause)

The option `Fail stage after a specific amount of time` forces the stage to fail if its running time exceeds a specific length. By default, Spinnaker can use sensible timeouts dependent on the stage type and the operations the stage needs to perform at runtime. These defaults can vary based on chosen configuration. As such, the timeout of bake stage not matching the timeout in the configuration in Spinnaker UI is expected behaviour, as the timeout of the stage may exceed the set maximum time in the Spinnaker Manifest.

| [Previous The Role of HELM and Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/the-role-of-helm-and-spinnaker.md) | [Next Troubleshoot Baking Helm 3 Charts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/troubleshoot-baking-helm-3-charts.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.