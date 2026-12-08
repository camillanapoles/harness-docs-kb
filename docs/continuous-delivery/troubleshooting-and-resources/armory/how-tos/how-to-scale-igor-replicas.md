---
title: "how-to-scale-igor-replicas"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-scale-igor-replicas.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

***Igor*** facilitates the use of Jenkins in Spinnaker pipelines \(*a pipeline can be triggered by a Jenkins job or invoke a Jenkins job*\). Customers may need to scale Igor for redundancy purposes and provide additional resources for their environment.

### PrerequisitesDirect link to heading(prerequisites)

Permissions to make administrative changes to the Spinnaker instance

### InstructionsDirect link to heading(instructions)

**In Halyard**

To scale number of Igor replicas, the following setting must be added to Igor’s profile in hal config profiles directory e.g. \(`~/.hal/default/profiles/`\) in the `igor-local.yml` file. If the file exists, please add the line to the file, otherwise, please create the file in the directory.

`locking.enabled: true`

```
After this is enabled, you can following the below to scale replicas:[https://spinnaker.io/docs/reference/halyard/component-sizing/#replicas](https://spinnaker.io/docs/reference/halyard/component-sizing/#replicas)
 
#### In Operator <a href="#in-operator" id="in-operator"></a>

Here’s what it looks like in Operator.  The settings should be placed under ```spec.spinnakerConfig.profiles.igor```
apiVersion: spinnaker.io/v1alpha2
kind: SpinnakerService
metadata:
 name: spinnaker
spec:
 spinnakerConfig:
  profiles:
   igor:
    locking.enabled: true # this must be set in order for Igor's number of replicas to scale to something greater than 1
 
```
After this is enabled, you can following the below to scale replicas:[https://spinnaker.io/docs/reference/halyard/component-sizing/\#replicas](https://spinnaker.io/docs/reference/halyard/component-sizing/#replicas)

| [Previous How to Return All Effective Permissions/Authorizations for a User Through Redis/Fiat](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-return-all-effective-permissions-authorizations-for-a-user-through-redis-fiat.md) | [Next How to set Application Features with Dinghy](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-set-application-features-with-dinghy.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.