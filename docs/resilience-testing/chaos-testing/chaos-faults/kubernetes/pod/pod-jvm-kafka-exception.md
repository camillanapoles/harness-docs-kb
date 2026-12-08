---
title: "pod-jvm-kafka-exception"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-kafka-exception.md
depth: 5
in_degree: 2
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Producer error handling:** When a `send()` throws on a critical topic, does the application retry, buffer, or drop the message?
- **Consumer poison messages:** Simulate deserialization or processing errors on the consumer side and verify dead-letter or skip semantics.
- **Idempotency under retries:** Does the application's retry logic correctly de-duplicate messages?
- **Topic-scoped impact:** Confirm that failing one topic does not unintentionally fail other topics on the same client.
- **Observability coverage:** Do producer-error metrics, dead-letter queues, and dashboards surface the failure clearly?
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

Configure the following tunables when you add Pod JVM Kafka exception to an experiment in Chaos Studio.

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

Percentage of matched Kafka operations to fail, between `0` and `100`. `0` fails none; `100` fails every match.

`0`

**Exception**

`EXCEPTION_CLASS`

Exception class to throw. Defaults to a common runtime exception.

`"IllegalArgumentException"`

`EXCEPTION_MESSAGE`

Message attached to the thrown exception.

`"CHAOS BOOM!"`

**Chaos**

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

**Use a realistic exception type**

Choose an exception the caller can plausibly receive \(for example `org.apache.kafka.common.errors.TimeoutException` or `org.apache.kafka.common.errors.SerializationException`\). Picking an unrelated exception type often surfaces uncaught-exception bugs that would not happen in real failures.

**Container runtime**

Set `CONTAINER_RUNTIME` and `SOCKET_PATH` to match the runtime on the target node:

`containerd` \(default\)

`docker`

`/var/run/docker.sock`

`crio`

`/var/run/crio/crio.sock`
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault attaches a Java agent to the target JVM and intercepts Kafka client operations matching `KAFKA_MODE` and `KAFKA_TOPIC` to throw an instance of `EXCEPTION_CLASS` with `EXCEPTION_MESSAGE` on the configured percentage of calls, for `TOTAL_CHAOS_DURATION` seconds.
- Matched Kafka client operations throw the configured exception. Other topics and the unmatched mode \(producer or consumer\) run normally.
- Application logs show stack traces from the configured exception class.
- The Kafka brokers are not stressed; no real produce or fetch happens for the failed calls.
- Tracing systems show the Kafka span ending in error.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Producer error rate:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `kafka_producer_record_error_total` or your APM's Kafka error metric.
- **Consumer lag and error rate:** Use a Prometheus probe on `kafka_consumer_records_consumed_total` and error counters to detect lag growth or failed processing.
- **Application logs:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to grep for the configured `EXCEPTION_MESSAGE`.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm operations are failing:
1. Exercise the matched code path from a client.
2. Confirm the exception in logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** Kafka calls behave normally again automatically.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same cleanup path.
- **Backlog drainage:** Consumers may have built up lag during the fault. Allow time for normal processing to catch up, or scale consumers temporarily if needed.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Serverless Kubernetes \(EKS Fargate, ACI virtual nodes\):** The platforms do not expose container runtime sockets and reject the privileged access the fault needs. GKE Autopilot is supported once the one-time setup in [Chaos on GKE Autopilot](../../../../../resilience-testing/chaos-testing/gke-autopilot.md) is in place.
- **Windows containers:** The fault is supported on Linux pods only.
- **Non-JVM and non-Kafka workloads:** The fault targets the Apache Kafka Java client inside a JVM.
- **Streams API:** Applications using Kafka Streams may surface errors through the `StreamsUncaughtExceptionHandler` rather than directly to the caller.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Pod JVM Kafka exception experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, insufficient resources, or a Pod Security admission policy blocking privileged pods. Add the required tolerations, or run in a namespace with the `privileged` Pod Security level.

No exception observed during Pod JVM Kafka exception

The most common causes are: `KAFKA_MODE` does not match what the application uses \(`producer` vs `consumer`\); `KAFKA_TOPIC` does not match the topic the application produces/consumes; `TRANSACTION_PERCENTAGE` is `0` \(default\); or the application uses the Kafka Streams API which surfaces errors differently. Re-run with `TRANSACTION_PERCENTAGE=100` and an empty `KAFKA_TOPIC` to broaden the match.

Connection to container runtime fails for Pod JVM Kafka exception

The default `SOCKET_PATH` is `/run/containerd/containerd.sock`. For Docker, set `CONTAINER_RUNTIME=docker` and `SOCKET_PATH=/var/run/docker.sock`. For CRI-O, set `CONTAINER_RUNTIME=crio` and `SOCKET_PATH=/var/run/crio/crio.sock`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Pod JVM Kafka latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-kafka-latency.md): Add latency to Kafka client calls instead of failing them.
- [Pod JVM Solace exception](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-solace-exception.md): Solace equivalent for the Solace Java client.
- [Pod JVM method exception](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-method-exception.md): Generic Java method-level exception injection.

| [Previous Pod JVM CPU Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-cpu-stress.md) | [Next Pod JVM Kafka Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-kafka-latency.md) |

Last updated 13 days ago

Was this helpful?
```bash
kubectl run -n <namespace> tester --image=nicolaka/netshoot --rm -it -- \

 curl -s http://<service>:<port>/<endpoint-that-uses-the-topic>
```
```bash
kubectl logs -n <namespace> <target-pod> --tail=200 | grep "<EXCEPTION_MESSAGE>"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pod JVM Kafka exception causes Kafka client calls from a JVM running in a target container to throw a configurable exception on a chosen topic and client mode for a configurable duration. Only matched calls fail; other Kafka traffic and other code paths run normally. When the fault ends, Kafka calls behave normally again immediately.

Use Pod JVM Kafka exception to test how a Java service handles Kafka failures: a broker rejecting produces, a consumer that fails to deserialize, or a partition leader that drops responses.

Property

Value

**Fault ID**

`pod-jvm-kafka-exception`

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