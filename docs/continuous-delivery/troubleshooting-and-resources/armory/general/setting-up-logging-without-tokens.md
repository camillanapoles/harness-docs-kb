---
title: "setting-up-logging-without-tokens"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/setting-up-logging-without-tokens.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

In some environments, customers may find that they want to set up logging without Tokens or Security. If Tokens are not available, Logging can still be set up, although it is not recommended in generally due to possible security risks.

### PrerequisitesDirect link to heading(prerequisites)

Customers should look to set up the logging endpoint with the following additional instructions [https://docs.armory.io/armory-enterprise/armory-admin/observe/integrations-logging/](https://docs.armory.io/continuous-deployment/armory-admin/observe/integrations-logging/)

### InstructionsDirect link to heading(instructions)

Customers looking to set up logging can remove the need for a token in the definition as per the following example. Once again, it is not recommended due to general security best practices.

```
spec:
 spinnakerConfig:
  profiles:
   echo:
    rest:
     enabled: true
     endpoints:
     - wrap: true
      url: ":/services/collector/event?"
      template: '{"event":{{event}} }'
     insecure: true
```
| [Previous Setting up and Querying FIAT backend in MySQL and Viewing Users that have Logged in to Spinnaker Usi](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/setting-up-fiat-backend-query-spinnaker.md) | [Next Settings for SysDig Monitoring of Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/settings-for-sysdig-monitoring-of-spinnaker.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.