---
title: "pod-jvm-kafka-latency"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-kafka-latency.md
depth: 5
in_degree: 2
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Producer timeout sensitivity:** When `send().get()` takes 2 seconds instead of 50 ms, does the application respect `request.timeout.ms` and shed load, or does it block?
- **Consumer lag growth:** Slow consumer-side processing and verify whether the application catches up after the fault or rebalances.
- **In-flight buffer pressure:** Slow producer ack and see whether `buffer.memory` fills up and triggers application-level back-pressure.
- **End-to-end SLO impact:** Does the added Kafka latency push request p99 over your SLO, or does the design absorb it?
- **Circuit breaker behavior:** Does a circuit breaker around the slow operation trip and recover correctly when the fault ends?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target pod is Running:** The Java application pod is in the `Running` state.
- **Java agent attach available:** The Java process allows agent attach. Utilities such as `ps`, `pgrep`, and `bash` are present in the container, and the JVM is not built with a restricted runtime that strips attach modules.
- **Kafka client in classpath:** The target JVM uses the Apache Kafka Java client and produces to or consumes from the configured `KAFKA_TOPIC` in the configured `KAFKA_MODE`.
- **Privileged pods allowed:** The cluster lets you schedule privileged pods in the chaos namespace. GKE Autopilot supports the fault but requires the one-time setup in [Chaos on GKE Autopilot](../../../../../resilience-testing/chaos-testing/gke-autopilot.md); other locked-down distributions may need similar exemptions.
- **Container runtime access:** The chaos pod can reach the container runtime socket on the target node \(`/run/containerd/containerd.sock`, `/var/run/docker.sock`, or `/var/run/crio/crio.sock`\).
- **Workload selector defined:** The chaos experiment knows the target workload by kind, namespace, and either names or labels.

**JVM chaos uses the Byteman agent**

The fault attaches a [Byteman](https://byteman.jboss.org/) agent to the target JVM over `BYTEMAN_PORT`. The port must be reachable from the chaos pod and must not be in use by the application.

### PermissionsDirect link to heading(permissions)

The fault runs a privileged helper pod as root, so the cluster must allow privileged pods in the chaos runner namespace. The fault runs on a namespace-scoped or cluster-scoped install with only the .

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Pod JVM Kafka latency to an experiment in Chaos Studio.

**Kafka filters**

Tunable

Description

Default

`KAFKA_MODE`

Client mode to target. One of `producer` \(publish-side\) or `consumer` \(subscribe-side\).

`"producer"`

`KAFKA_TOPIC`

Target Kafka topic name. Empty matches all topics for the configured mode.

`""`

`TRANSACTION_PERCENTAGE`

Percentage of matched Kafka operations to delay, between `0` and `100`. `0` delays none; `100` delays every match.

`0`

**Chaos**

`LATENCY`

Delay to add to each matched operation, in milliseconds.

`2000`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

**JVM**

`BYTEMAN_PORT`

Port on which the Byteman agent listens inside the container. Must not conflict with any port already in use.

`9091`

`JAVA_HOME`

Absolute path to the Java installation inside the container. Empty auto-detects from `PATH`.

`""`

**Targeting**

`TARGET_PODS`

Comma-separated list of pod names to target. Empty selects from the workload's pods using `POD_AFFECTED_PERCENTAGE`.

`""`

`TARGET_CONTAINER`

Container in the pod running the JVM. Empty targets the first container in the pod spec.

`""`

`NODE_LABEL`

Label selector to filter target pods by the node they run on. Empty disables node-based filtering.

`""`

`POD_AFFECTED_PERCENTAGE`

Percentage of the workload's pods to target. `0` means one pod.

`SEQUENCE`

When multiple pods are targeted, inject `parallel` \(all at once\) or `serial` \(one after another\).

`parallel`

**Advanced**

Container runtime on the target nodes. One of `containerd`, `docker`, `crio`.

`containerd`

`SOCKET_PATH`

Path to the container runtime socket on the target node. Set to match `CONTAINER_RUNTIME`.

`/run/containerd/containerd.sock`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault. The fault selects its target workload with the `TARGET_WORKLOAD_KIND`, `TARGET_WORKLOAD_NAMESPACE`, `TARGET_WORKLOAD_NAMES`, `TARGET_WORKLOAD_LABELS` tunables. Go to to set them.

**Match mode to scenario**

Producer-side latency surfaces as slow `send().get()` and increased in-flight buffer use. Consumer-side latency surfaces as slow `poll()` returns and growing lag. Target the mode that matches the failure you want to validate.

**Container runtime**

Set `CONTAINER_RUNTIME` and `SOCKET_PATH` to match the runtime on the target node:

`containerd` \(default\)

`docker`

`/var/run/docker.sock`

`crio`

`/var/run/crio/crio.sock`
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault attaches a Java agent to the target JVM and intercepts Kafka client operations matching `KAFKA_MODE` and `KAFKA_TOPIC` to add `LATENCY` milliseconds to each matched call on the configured percentage, for `TOTAL_CHAOS_DURATION` seconds.
- Matched Kafka operations take longer by approximately `LATENCY` ms. Other topics and the unmatched mode run normally.
- Caller-side metrics \(request latency, in-flight buffer use, consumer lag\) rise to reflect the added delay.
- Clients with timeouts shorter than `LATENCY` cancel the call and may retry.
- Consumer applications may see growing lag if `LATENCY` per poll exceeds the processing budget.
- Tracing systems show the matched Kafka span growing by `LATENCY` ms.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Producer latency:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `kafka_producer_request_latency_avg`.
- **Consumer lag:** Use a Prometheus probe on `kafka_consumer_lag` or your dashboard's lag metric.
- **End-to-end latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against an endpoint that triggers a produce or consume.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm operations are slower:
1. Time a request that triggers the matched operation.
2. Confirm in tracing. The Kafka span for the matched operation should be approximately `LATENCY` ms longer than its baseline.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** Kafka calls return to baseline latency automatically.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same cleanup path.
- **Lag drainage:** Consumer lag built up during the fault may take time to drain. Allow normal processing to catch up, or scale consumers temporarily if needed.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Serverless Kubernetes \(EKS Fargate, ACI virtual nodes\):** The platforms do not expose container runtime sockets and reject the privileged access the fault needs. GKE Autopilot is supported once the one-time setup in [Chaos on GKE Autopilot](../../../../../resilience-testing/chaos-testing/gke-autopilot.md) is in place.
- **Windows containers:** The fault is supported on Linux pods only.
- **Non-JVM and non-Kafka workloads:** The fault targets the Apache Kafka Java client inside a JVM.
- **Streams API:** Applications using Kafka Streams may attribute latency to internal operators rather than client calls; behavior depends on the topology.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Pod JVM Kafka latency experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, insufficient resources, or a Pod Security admission policy blocking privileged pods. Add the required tolerations, or run in a namespace with the `privileged` Pod Security level.

No latency observed during Pod JVM Kafka latency

The most common causes are: `KAFKA_MODE` does not match what the application uses \(`producer` vs `consumer`\); `KAFKA_TOPIC` does not match the topic the application produces/consumes; `TRANSACTION_PERCENTAGE` is `0` \(default\); or the path uses Kafka Streams. Re-run with `TRANSACTION_PERCENTAGE=100`, empty `KAFKA_TOPIC`, and a larger `LATENCY` to confirm.

Connection to container runtime fails for Pod JVM Kafka latency

The default `SOCKET_PATH` is `/run/containerd/containerd.sock`. For Docker, set `CONTAINER_RUNTIME=docker` and `SOCKET_PATH=/var/run/docker.sock`. For CRI-O, set `CONTAINER_RUNTIME=crio` and `SOCKET_PATH=/var/run/crio/crio.sock`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Pod JVM Kafka exception](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-kafka-exception.md): Throw an exception from Kafka client calls instead of slowing them.
- [Pod JVM Solace latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-solace-latency.md): Solace equivalent for the Solace Java client.
- [Pod JVM method latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-method-latency.md): Generic Java method-level latency injection.

| [Previous Pod JVM Kafka Exception](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-kafka-exception.md) | [Next Pod JVM Memory Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-memory-stress.md) |

Last updated 13 days ago

Was this helpful?
```bash
kubectl run -n <namespace> tester --image=nicolaka/netshoot --rm -it -- \

 curl -w "time=%{time_total}\n" -o /dev/null -s http://<service>:<port>/<endpoint>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pod JVM Kafka latency adds a configurable delay to Kafka client calls from a JVM running in a target container, scoped to a chosen topic and client mode, for a configurable duration. Only matched calls are slowed; other Kafka traffic and other code paths run at normal speed. When the fault ends, Kafka calls return to baseline latency immediately.

Use Pod JVM Kafka latency to test how a Java service behaves when Kafka becomes slow on a specific code path: a partition leader that takes longer to ack produces, a consumer side processing messages slowly, or a degraded cluster on one topic.

Property

Value

**Fault ID**

`pod-jvm-kafka-latency`

**Target**

A Java process in pods of a Kubernetes workload

**Failure type**

Application

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except EKS Fargate and ACI virtual nodes. GKE Autopilot needs the [Autopilot setup](../../../../../resilience-testing/chaos-testing/gke-autopilot.md).

**Reversible**

Yes. Kafka calls return to normal when the fault ends.