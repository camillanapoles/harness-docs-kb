---
title: "jenkins"
path: /sast-and-sca/ocular/jenkins.md
depth: 2
in_degree: 3
out_degree: 2
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

This article assumes that you have [installed Jenkins](https://jenkins.io/download/) and have an existing Pipeline project.

## Setting Up the Jenkins Plugin for OcularDirect link to heading(setting-up-the-jenkins-plugin-for-ocular)

[Download](https://app.shiftleft.io/download/sl-ocular-scan.hpi) the sl-ocular-scan plugin and [upload](https://jenkins.io/doc/book/managing/plugins/#from-the-web-ui) it to your environment.

Next, set Jenkins to run Ocular as a final build step in a Pipeline project by adding the following to your Jenkinsfile:

```
pipeline {
 agent any
   stages {
     stage('Ocular Scan') {
      steps {
        slOcularScan(
         artifact: "ARTIFACT_URL",
         threadFix: false,
         debug: true,
         ocularArgs: "-J-Xmx4000m",
         orgId: "ORG_ID",
         accessToken: "ACCESS_TOKEN"
        )
      }
     }
   }
 }
}
```
Note that `slOcularScan` requires several parameters; be sure to change them as appropriate during configuration:

Parameter

Description

`artifact`

The link to the file you want analyzed

`threadFix`

**Optional.** Whether you want a [ThreadFix](https://threadfix.it/) file generated

`debug`

**Optional.** Whether you want debugging information

`ocularArgs`

**Optional.** Any parameters you want included in your command to run Ocular

`orgId`

Your Qwiet Organization ID. Can be found in the Dashboard under [Account Settings](https://app.shiftleft.io/user/profile)

`accessToken`

Your Qwiet Access Token. Can be found in the Dashboard under [Account Settings](https://app.shiftleft.io/user/profile)

Once you've configured the plugin, you can run a build to see the results.

| [Previous How to Track Non Atomic Data Types](../../sast-and-sca/ocular/sample-use-cases/tracking-non-atomic.md) | [Next Language Support](../../sast-and-sca/ocular/language-support.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Jenkins plugin for Ocular allows you to automate code analysis during the build process using Ocular.