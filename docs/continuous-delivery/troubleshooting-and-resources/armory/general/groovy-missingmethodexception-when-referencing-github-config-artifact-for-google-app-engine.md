---
title: "groovy-missingmethodexception-when-referencing-github-config-artifact-for-google-app-engine"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/groovy-missingmethodexception-when-referencing-github-config-artifact-for-google-app-engine.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

`groovy.lang.MissingMethodException` error occurs when referencing Github config artifact for Google App Engine \(GAE\) deploy. The config artifacts were of instance of HashMap not an Artifact object.The following is an example of the error found within Spinnaker

```
Exception ( Create Server Group )
No signature of method: com.netflix.spinnaker.orca.pipeline.util.ArtifactUtils.getBoundArtifactForStage() is applicable for argument types: (com.netflix.spinnaker.orca.pipeline.model.Stage, null, HashMap) values: [Stage {id='', executionId=''}, ...] Possible solutions: getBoundArtifactForStage(com.netflix.spinnaker.orca.pipeline.model.Stage, java.lang.String, com.netflix.spinnaker.kork.artifacts.model.Artifact)
```
### CauseDirect link to heading(cause)

OSS bug:[https://github.com/spinnaker/spinnaker/issues/5836](https://github.com/spinnaker/spinnaker/issues/5836)The config artifacts were returning a HashMap format instead of an artifact format, within the Orca service

| [Previous Google Cloud Provider - Private GKE](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/google-cloud-provider-private-gke.md) | [Next Hardening and Security Suggestions for Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/hardening-and-security-suggestions-for-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.