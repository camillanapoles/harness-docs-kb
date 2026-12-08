---
title: "how-to-set-application-features-with-dinghy"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-set-application-features-with-dinghy.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Dinghy has multiple features that allow users to edit and compartmentalize pieces of their pipeline configuration and leverage that in a repeatable fashion throughout Spinnaker. The functionality this article will go over is how to set Application attributes inside of a `dinghyfile`.

### PrerequisitesDirect link to heading(prerequisites)
- Must have Dinghy installed or ARM CLI installed locally to test\* If Dinghy is installed, must have a template repository connected

### InstructionsDirect link to heading(instructions)

The available options can be found in the list below. Please note that multiple options can be set in a single `dinghyfile`.

```
Available Options:
serverGroups   = Clusters
executions    = Pipelines
loadBalancers   = Load Balancers
securityGroups  = Firewalls
canaryConfigs   = Canary Configs (This option is only available if you have Canary setup)
functions     = Functions (This option is only available if you have the Lambda Plugin installed)
```
When enabling/disabling these options in Dinghy, it can be set in the `spec.dataSources.enabled` or `spec.dataSources.disabled` section. Please find the example `dinghyfile` below with an example configuration that enables `canaryConfigs` and `serverGroups` and disables `loadBalancers`. ***Please note*** that when setting Application Attributes, it is recommended that the `globals.save_app_on_update` option is set to `true` within the `dinghyfile` \(see in the below example\) The reasoning behind this is because when the `dinghyfile` is pushed into Spinnaker, it will retroactively update the Application. If this option is not set, Dinghy may have unexpected results. The configuration file below has an example of how to set this.

```
{
  "application":"test",
  "globals":{
   "save_app_on_update":true
  },
  "spec":{
   "dataSources":{
     "enabled":[
      "canaryConfigs",
      "serverGroups"
     ],
     "disabled":[
      "loadBalancers"
     ]
   }
  },
  "pipelines":[
   {
     "application":"test",
     "name":"Wait Pipeline Test 3001",
     "isNew":true,
     "keepWaitingPipelines":false,
     "limitConcurrent":false,
     "stages":[
      {
        "name":"two",
        "type":"wait",
        "waitTime":20
      }
     ],
     "triggers":[

     ]
   }
  ]
}
```
| [Previous How to Scale Igor Replicas](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-scale-igor-replicas.md) | [Next How to Set up Least Privilege Access with Fiat](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-set-up-least-privilege-access-with-fiat.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.