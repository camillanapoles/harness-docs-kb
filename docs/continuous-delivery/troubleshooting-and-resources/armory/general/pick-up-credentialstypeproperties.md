---
title: "pick-up-credentialstypeproperties"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pick-up-credentialstypeproperties.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Customers may use a Custom Plugin and are looking to have the `CredentialsTypeProperties` bean registered on the context. They are looking to map a custom `ArtifactCredential` to the custom `ArtifactAccount` The Configuration class listed below doesn't seem to be picking up the bean [https://github.com/spinnaker/clouddriver/blob/master/clouddriver-artifacts/src/main/java/com/netflix/spinnaker/config/ArtifactConfiguration.java](https://github.com/spinnaker/clouddriver/blob/master/clouddriver-artifacts/src/main/java/com/netflix/spinnaker/config/ArtifactConfiguration.java)

### PrerequisitesDirect link to heading(prerequisites)

This is because a plugin is isolated in its own `classloader` and `Spring context`, with the app's Spring context as the parent. Components from the app will automatically get autowired into the plugin, and if an app component is autowired with a single bean and the plugin defines that bean as primary, a dependency is formed implicitly. However if an app component takes a collection of beans and that is already satisfied, it isn't able to wait to see if more are in the plugin. So a dependency then has to be manually created. This is accomplished by overriding `registerBeanDefinitions` which the method that does most of the work in `SpringLoaderPlugin`. In this case we manually make `artifactCredentialsRepository` depend on the plugin. That way it guarantees that the plugin beans will be initialized before `artifactCredentialsRepository` and the new credentials will be available.

### InstructionsDirect link to heading(instructions)

The Armory Engineering team has provided a sample Artifact Plugin that will allow for the bean dependency. [https://github.com/spinnaker-plugin-examples/customArtifact](https://github.com/spinnaker-plugin-examples/customArtifact) Kork behavior may be updated in the future to ease the above steps from being necessary.

| [Previous Perform clean up after pipeline fails/ Trigger pipeline when another is canceled/successful/failed](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/perform-clean-up-after-pipeline-fails-trigger-pipeline-when-another-is-canceled-successful-failed.md) | [Next Pipeline Execution Error "Service selector must have no label keys in common with target workload"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pipeline-execution-error-service-selector-must-have-no-label-keys-matching-target-workload.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.