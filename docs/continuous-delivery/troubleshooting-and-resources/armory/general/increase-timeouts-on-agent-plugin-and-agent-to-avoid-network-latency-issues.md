---
title: "increase-timeouts-on-agent-plugin-and-agent-to-avoid-network-latency-issues"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/increase-timeouts-on-agent-plugin-and-agent-to-avoid-network-latency-issues.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Depending on the location of the Agents relative to Clouddriver, there might be a need to increase the timeout defined to ensure that both Agent and Clouddriver can complete their push operations. The necessity of the change may arise if the network latency between the Agent and the Clouddriver instances are high.

### PrerequisitesDirect link to heading(prerequisites)

Armory Enterprise Spinnaker with Armory Agent for Kubernetes enabled

### InstructionsDirect link to heading(instructions)

**Increase timeouts on Agent Plugin**

To increase the timeouts on Agent Plugin, add the below configuration to the Agent Plugin configuration in the following situations Specify how long to wait for a response after a `keepalive` before closing the gRPC connection with the Armory Agent

```
    kubesvc:
     grpc.server.security.KeepAliveTimeOutSeconds: 180
```
Specify how often should `keepalive` send gRPC pings to the client via the Agent plugin.

```
  kubesvc
   grpc.server.security.keepAliveHeartbeatSeconds: 60​
```
**Increase timeouts on Armory Agent**

To increase the timeouts on Agents, add the below configuration to the Agent configuration in the following situations Specify how often the gPRC keepalive message is sent from Agent to Clouddriver. The default value is `60 sec`. Note that setting the value to 0 will set it so that keepalive messages will not be sent to Armory Enterprise Clouddriver

```
clouddriver:
 grpc: spin-clouddriver-grpc:9091
 insecure: true
 keepAliveHeartbeatSeconds: 180
Timeout before closing the gRPC connection. The Agent would wait for the time specified before closing the gRPC connection with Armory Enterprise.
clouddriver:
 grpc: spin-clouddriver-grpc:9091
 insecure: true
 keepAliveTimeOutSeconds:​ 180​
```
If customers wish to set the Agent to wait for a certain period before reconnecting to Armory Enterprise, they can set the `reconnectTimeoutMs`. Customers should seek to balance this setting as setting the number too low may lead to aggressive recaching of the data, leading to performance issues

The complete list of configurations for Agent and Agent Plugin can be found in the below links Agent Plugin: [https://docs.armory.io/armory-enterprise/armory-agent/advanced-config/agent-plugin-options/](https://docs.armory.io/armory-enterprise/armory-agent/advanced-config/agent-plugin-options/)Agent: [https://docs.armory.io/armory-enterprise/armory-agent/advanced-config/agent-options/\#configuration-options](https://docs.armory.io/armory-enterprise/armory-agent/advanced-config/agent-options/#configuration-options)

| [Previous Increase the Agent operation wait timeouts on Agent Clouddriver Plugin](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/increase-the-agent-operation-wait-timeouts-on-agent-clouddriver-plugin.md) | [Next Infinite Authentication Loop - User Initially Authenticate WIthout Issue, but Loops upon Timeout](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/infinite-authentication-loop-user-initially-authenticate-without-issue-but-loops-upon-timeout.md) |

Last updated 1 month ago

Was this helpful?
```
kubernetes:
 reconnectTimeoutMs: 60
 accounts:
 - kubeconfigFile: encryptedFile:secrets-manager!r:us-east-2!s:kubeconfig-secret
  name: Account-1
  metrics: false
  kinds: []
  omitKinds: []
  permissions:
   READ:
   - role-1
   WRITE:
   - role-1​
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.