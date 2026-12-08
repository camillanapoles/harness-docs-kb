---
title: "how-to-modify-custom-readiness-liveness-and-startup-probes"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-modify-custom-readiness-liveness-and-startup-probes.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

As a best practice, customers should be looking to set up various probes to detect service failures.
- The `kubelet` uses ***liveness probes*** to know when to restart a container. For example, liveness probes could catch a deadlock, where an application is running but unable to make progress. Restarting a container in such a state can help to make the application more available despite bugs.\* The `kubelet` uses ***readiness probes*** to know when a container is ready to start accepting traffic. A Pod is considered ready when all of its containers are ready. One use of this signal is to control which Pods are used as backends for Services. When a Pod is not ready, it is removed from Service load balancers.\* The `kubelet` uses ***startup probes*** to know when a container application has started. If such a probe is configured, it disables liveness and readiness checks until it succeeds, ensuring those probes don't interfere with the application startup. The setting can be used to adopt liveness checks on slow starting containers, avoiding them getting killed by the kubelet before they are up and running.

### PrerequisitesDirect link to heading(prerequisites)
- Kubernetes cluster \(EKS,AKS,GKE etc..\)\* Spinnaker manifest access

### InstructionsDirect link to heading(instructions)

Below is an example of how to modify readiness, liveness, and startup probes and how Clouddriver will interact with a kubernetes cluster. Administrators should feel welcome to adjust the values of the probes to suit their needs. apiVersion: spinnaker.armory.io/v1alpha2

```bash
kind: SpinnakerService
metadata:
 name: spinnaker
spec:
 spinnakerConfig:
  service-settings:
   clouddriver:
    kubernetes:
     livenessProbe:
      httpGet:
       port: 7002
       path: /health
       scheme: http
      initialDelaySeconds: 60
      periodSeconds: 10
      timeoutSeconds: 1
      successThreshold: 1
      failureThreshold: 3
     readinessProbe:
      tcpSocket:
       port: 7002
      initialDelaySeconds: 60
      periodSeconds: 10
      timeoutSeconds: 1
      successThreshold: 1
      failureThreshold: 3
     startupProbe:
      exec:
       command:
        - wget
        - --no-check-certificate
        - --spider
        - -q
        - http://localhost/health
      initialDelaySeconds: 60
      periodSeconds: 10
      timeoutSeconds: 1
      successThreshold: 1
      failureThreshold: 3
   echo: {}
   fiat: {}
   front50: {}
   gate: {}
   igor: {}
   kayenta: {}
   orca: {}
   rosco: {}
```
| [Previous How to Limit Logs to Information to Specific Logs by Finding the Absolute Path](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-limit-logs-to-information-to-specific-logs-by-finding-the-absolute-path.md) | [Next How to override Spinnaker's default signer encryption algorithm for S3](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-override-spinnakers-default-signer-encryption-algorithm-for-s3.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.