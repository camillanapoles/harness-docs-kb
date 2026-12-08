---
title: "authenticate-against-jenkins"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/authenticate-against-jenkins.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

If you have are trying to authenticate Spinnaker against a Jenkins master that has some third party authentication set up, you have to create an API token for Spinnaker to authenticate against Jenkins.

### PrerequisitesDirect link to heading(prerequisites)

Access to Jenkins Administration

### InstructionsDirect link to heading(instructions)
- Log into Jenkins\* Click on your username \(in the top right\)\* Click on “Configure” \(on the left\)\* Under the “API Token” section, click on “Add new Token”, and “Generate” and record the generated token\* Record your username \(should be in the URL for the current page - if you’re at [https://jenkins.domain.com/user/justinrlee/configure](https://jenkins.domain.com/user/justinrlee/configure), then the username is, as an example, `janesmith`\)Add the Jenkins master to Spinnaker with this:

```bash
hal config ci jenkins enable
 echo | hal config ci jenkins master add \

   --address https://jenkins.domain.com \

   --username \

   # Password will be read from stdin​
```
For example, if the generated token is `1234567890abcdefghijklmnopqrstuvwx`, and your username is `janesmith` and you want to identify the Jenkins master as `jenkins-prod`, then you’d run something like this:

```bash
 echo 1234567890abcdefghijklmnopqrstuvwx | hal config ci jenkins master add jenkins-prod \

   --username janesmith \

   --password​
```
- Also, don’t forget to configure the CSRF stuff: [https://www.spinnaker.io/setup/ci/jenkins/\#configure-jenkins-and-spinnaker-for-csrf-protection](https://www.spinnaker.io/setup/ci/jenkins/#configure-jenkins-and-spinnaker-for-csrf-protection)

| [Previous Aurora RDS Blue/Green Deployment in Spinnaker Services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/aurora-rds-blue-green-deployment-in-spinnaker-services.md) | [Next Authentication Timeout Results in 401 Error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/authentication-timeout-results-in-401-error.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.