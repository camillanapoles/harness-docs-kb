---
title: "accessing-armory-scale-agent-endpoints-to-help-in-troubleshooting"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/accessing-armory-scale-agent-endpoints-to-help-in-troubleshooting.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Customers using Armory Scale Agent for Kubernetes may encounter issues when running Kubernetes deployments. The endpoints below can be used to diagnose and gain more information to aid in troubleshooting. The following KB article explains how to access those endpoints. Customers may also want to access the CloudDriver endpoints and dig into information that can be found there. They can do so by following the information in this KB article:[https://support.armory.io/support?id=kb\_article\_view&sysparm\_article=KB0010601](https://support.armory.io/support?id=kb_article_view&sysparm_article=KB0010601)

### PrerequisitesDirect link to heading(prerequisites)
- Armory Enterprise Spinnaker with Armory Scale Agent for Kubernetes enabled.\* Access to the cluster in which Agent is deployed.\* Users would also require to port-forward the Agent pod to access the endpoints. The process to do so can be found below in the Instructions section.

### InstructionsDirect link to heading(instructions)

**Port Forward to the Agent ports** Customers will first need to set up a port forward to the Agent pod. This can be accomplished by executing the below command. After running the command, the Clouddriver service will be accessible on `localhost:8082` `kubectl port-forward pod/armory-agent-xxx 8082` **Get details about the Armory Agent account** To get the details about the accounts that are configured in Armory Agent and if they were loaded after the Agent startup, invoke the below endpoint `curl -kv http://localhost/accounts/` \*\*Attain Agent goroutines \*\* Armory Agent is written in Golang. For troubleshooting purposes, it might be necessary to capture the list of `goroutines` that are run within the Agent to see if a particular function is being executed or not. Invoking the below endpoint would return the list of `goroutines` within Agent. `curl -kv http://:8082/debug/pprof/goroutine?debug=1`

| [Previous Access denied to application on Deploy Stage without application WRITE permissions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/access-denied-to-application-on-deploy-stage-without-application-write-permissions.md) | [Next Accessing Clouddriver Endpoints to help in Troubleshooting Armory Scale Agent issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/accessing-clouddriver-endpoints-to-help-in-troubleshooting-armory-scale-agent-issues.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.