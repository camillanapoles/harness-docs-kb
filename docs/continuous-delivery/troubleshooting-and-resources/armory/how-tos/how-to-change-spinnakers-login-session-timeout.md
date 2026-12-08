---
title: "how-to-change-spinnakers-login-session-timeout"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-change-spinnakers-login-session-timeout.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

While using Spinnaker, some users may want to extend the login sessions. The logins are controlled by a Gate property \(*server.session.timeout-in-seconds*\). By default the property to 3600 seconds which is an hour.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)
1. Edit the gate-local.yml located in the Halyard Profile config yaml \(please create if it is not already created\):`**.hal//profiles/gate-local.yml**`In operator, in your configuration yaml \(e.g. SpinnakerService.yml\) at:`**spec.spinnakerConfig.profiles.gate**` e.g.

```
spec:
 spinnakerConfig:
  profiles:
   gate:
```
1. Add the property and the new value in seconds`***server.session.timeout-in-seconds: ***`3. Save changes and redeploy Spinnaker

| [Previous How to Audit for Empty Roles in FIAT using Redis/MySQL](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-audit-for-empty-roles-in-fiat-using-redis-mysql.md) | [Next How to Cleanup Old Executions in Orca MySQL Database](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-cleanup-old-executions-in-orca-mysql-database.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.