---
title: "settings-to-integrate-with-application-loadbalancer-alb"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/settings-to-integrate-with-application-loadbalancer-alb.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

In order to integrate an Application LoadBalancer with Spinnaker there are a couple of service-settings changes that are needed.
- For all microservices deployed except deck change the service-settings `kubernetes.useExecHealthCheck` to `false`.\* For **Deck** and **Gate** change `kubernetes.serviceType` to `NodePort` Applies to:AWS ALB Ingress ControllerApplication Load Balancers

### PrerequisitesDirect link to heading(prerequisites)

Using an Application LoadBalancer for Spinnaker ingress.

### InstructionsDirect link to heading(instructions)

### If using HalyardDirect link to heading(if-using-halyard)

In the Halyard `service-settings` folder, create a file for each microservice if it doesn't already exist. The name of the file should be `.yml`.For `service-settings/deck.yml` add the following content: kubernetes: serviceType: NodePort For `service-settings/gate.yml` add the following content:

```
kubernetes:
 serviceType: NodePort
 useExecHealthCheck: false
```
For all other microservices add the following content to their `service-settings/.yml` file:

```
kubernetes:
 useExecHealthCheck: false
```
### If using OperatorDirect link to heading(if-using-operator)

For all microservices deployed **except Deck** change the service-settings `kubernetes.useExecHealthCheck` to `false`. And for Deck and Gate set `kubernetes.serviceType` to `NodePort`.

| [Previous Settings for SysDig Monitoring of Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/settings-for-sysdig-monitoring-of-spinnaker.md) | [Next Shared Configuration Repository](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/shared-configuration-repository.md) |

Last updated 1 month ago

Was this helpful?
```
spec:
 spinnakerConfig:
  service-settings:
   clouddriver:
    kubernetes:
     useExecHealthCheck: false
   deck:
    kubernetes:
     serviceType: NodePort
   echo:
    kubernetes:
     useExecHealthCheck: false
   fiat:
    kubernetes:
     useExecHealthCheck: false
   front50:
    kubernetes:
     useExecHealthCheck: false
   gate:
    kubernetes:
     serviceType: NodePort
     useExecHealthCheck: false
   igor:
    kubernetes:
     useExecHealthCheck: false
   orca:
    kubernetes:
     useExecHealthCheck: false
   rosco:
    kubernetes:
     useExecHealthCheck: false
   kayenta:
    kubernetes:
     useExecHealthCheck: false
   dinghy:
    kubernetes:
     useExecHealthCheck: false
   terraformer:
    kubernetes:
     useExecHealthCheck: false
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.