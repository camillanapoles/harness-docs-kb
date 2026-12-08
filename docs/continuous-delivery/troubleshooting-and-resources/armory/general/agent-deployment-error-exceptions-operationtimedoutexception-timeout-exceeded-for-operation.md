---
title: "agent-deployment-error-exceptions-operationtimedoutexception-timeout-exceeded-for-operation"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/agent-deployment-error-exceptions-operationtimedoutexception-timeout-exceeded-for-operation.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When using Agent, customers may experience that they see the following errors during a deployment execution:

```
message="com.netflix.spinnaker.clouddriver.exceptions.OperationTimedOutException: Timeout exceeded for operation ......., type: 6, account: .....-ingress-dev, time: 30022 ms, timeout: 30000 ms
 at io.armory.kubesvc.services.ops.KubesvcOperations.performOperation(KubesvcOperations.java:96)
 at io.armory.kubesvc.services.ops.cluster.ClusteredKubesvcOperations.performOperation(ClusteredKubesvcOperations.java:70)
 at io.armory.kubesvc.util.OperationUtils.perform(OperationUtils.java:76)
 at io.armory.kubesvc.services.ops.executor.KubesvcExecutor.deploy(KubesvcExecutor.java:301)
 at jdk.internal.reflect.GeneratedMethodAccessor703.invoke(Unknown Source)
 at java.base/jdk.internal.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:43)
 at java.base/java.lang.reflect.Method.invoke(Method.java:566)
```
### CauseDirect link to heading(cause)

The error indicates that the Clouddriver sent a `deploy operation` to the kubesvc Agent and was not able to obtain the result back from the Agent in time.

| [Previous Adjust Clean Up Timing for Armory Agent](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/adjust-clean-up-timing-for-armory-agent.md) | [Next An Explanation of MySQl/PostGres Tables Involved in Armory Agent for Kubernetes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/an-explanation-of-mysql-postgres-tables-involved-in-armory-agent-for-kubernetes.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.