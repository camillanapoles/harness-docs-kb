---
title: "pod"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/pod.md
depth: 4
in_degree: 2
out_degree: 54
images_b64: 0
---
## FaultsDirect link to heading(faults)

The following faults are grouped by failure type.

### ResourceDirect link to heading(resource)

Fault

What it does

Reversible

[Disk fill](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/disk-fill.md)

Fills the ephemeral storage of the target container

Yes

[FS fill](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/fs-fill.md)

Fills the file system at a path in the target container

[Pod CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-cpu-hog.md)

Consumes CPU in the target container

[Pod IO stress](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-io-stress.md)

Generates disk IO load in the target container

[Pod JVM CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-cpu-stress.md)

Consumes CPU inside the JVM

[Pod JVM memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-memory-stress.md)

Consumes heap or stack memory inside the JVM

[Pod memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-memory-hog.md)

Consumes memory in the target container

### NetworkDirect link to heading(network)

[Pod DNS error](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-dns-error.md)

Makes DNS lookups from the target container fail

[Pod DNS spoof](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-dns-spoof.md)

Resolves chosen hostnames to spoofed records

[Pod network corruption](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-network-corruption.md)

Corrupts a percentage of packets to or from the target pods

[Pod network duplication](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-network-duplication.md)

Duplicates a percentage of packets to or from the target pods

[Pod network latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-network-latency.md)

Adds latency to network traffic from the target pods

[Pod network loss](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-network-loss.md)

Drops a percentage of packets to or from the target pods

[Pod network partition](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-network-partition.md)

Blocks traffic to or from the target pods with a NetworkPolicy

[Pod network rate limit](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-network-rate-limit.md)

Caps the bandwidth of the target pods

### HTTP and APIDirect link to heading(http-and-api)

[Pod API block](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-api-block.md)

Blocks API requests to or from the target container

[Pod API latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-api-latency.md)

Adds latency to API requests to or from the target container

[Pod API modify body](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-api-modify-body.md)

Rewrites the body of API requests or responses

[Pod API modify header](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-api-modify-header.md)

Rewrites the headers of API requests or responses

[Pod API modify response custom](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-api-modify-response-custom.md)

Replaces API responses with a custom status, body, and headers

[Pod API status code](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-api-status-code.md)

Changes the status code of API responses

[Pod HTTP latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-http-latency.md)

Adds latency to HTTP traffic on a target port

[Pod HTTP modify body](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-http-modify-body.md)

Rewrites the body of HTTP responses

[Pod HTTP modify header](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-http-modify-header.md)

Rewrites the headers of HTTP requests or responses

[Pod HTTP reset peer](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-http-reset-peer.md)

Resets TCP connections on a target port

[Pod HTTP status code](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-http-status-code.md)

Changes the status code of HTTP responses

### ApplicationDirect link to heading(application)

[Pod application function error](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-error.md)

Makes an application function return an error

[Pod application function exception](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-exception.md)

Makes an application function throw an exception

[Pod application function latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-application-function-latency.md)

Delays calls to an application function

[Pod IO attribute override](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-io-attribute-override.md)

Overrides the file attributes that the application reads

[Pod IO error](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-io-error.md)

Makes file system calls in the target container fail

[Pod IO latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-io-latency.md)

Delays file system calls in the target container

[Pod IO mistake](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-io-mistake.md)

Corrupts data read from or written to files

[Pod JVM Kafka exception](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-kafka-exception.md)

Makes Kafka client calls throw an exception

[Pod JVM Kafka latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-kafka-latency.md)

Delays Kafka client calls

[Pod JVM method exception](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-method-exception.md)

Makes a Java method throw an exception

[Pod JVM method latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-method-latency.md)

Delays calls to a Java method

[Pod JVM modify return](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-modify-return.md)

Changes the value a Java method returns

[Pod JVM Mongo exception](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-mongo-exception.md)

Makes MongoDB client calls throw an exception

[Pod JVM Mongo latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-mongo-latency.md)

Delays MongoDB client calls

[Pod JVM Solace exception](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-solace-exception.md)

Makes Solace client calls throw an exception

[Pod JVM Solace latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-solace-latency.md)

Delays Solace client calls

[Pod JVM SQL exception](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-sql-exception.md)

Makes JDBC calls throw an exception

[Pod JVM SQL latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-sql-latency.md)

Delays JDBC calls

[Pod JVM trigger GC](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-jvm-trigger-gc.md)

Forces garbage collection in the JVM

[Redis cache expire](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/redis-cache-expire.md)

Expires keys in a Redis cache

No

[Redis cache limit](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/redis-cache-limit.md)

Lowers the memory limit of a Redis cache

[Redis cache penetration](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/redis-cache-penetration.md)

Sends requests for keys that are not in a Redis cache

### StateDirect link to heading(state)

[Container kill](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/container-kill.md)

Kills a container in the target pods so the kubelet restarts it

[Pod autoscaler](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-autoscaler.md)

Scales a workload up to test cluster capacity and autoscaling

[Pod delete](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-delete.md)

Deletes pods so their controller recreates them

[Time chaos](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/time-chaos.md)

Shifts the clock that processes in the target container see
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A pod fault reports that no target pods were found

The fault selects pods by the workload kind, namespace, and labels set on the experiment. Check that the labels match the pods with `kubectl get pods -n <namespace> -l <label>`, and that the pods are in the `Running` state before the fault starts.

A pod fault fails with a forbidden error in the target namespace

The chaos infrastructure is installed in namespace scope and its service account has no role in the target namespace. Grant the role in that namespace, or install the infrastructure in cluster scope. Go to [Kubernetes fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) to review the rules.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Kubernetes fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) to check the RBAC each pod fault needs.
- Go to [Node](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node.md) to test the same workloads by disrupting the node they run on.

| [Previous Kubernetes Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) | [Next Container Kill](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/container-kill.md) |

Last updated 13 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pod faults act on the pods and containers of a Kubernetes workload, such as a Deployment, StatefulSet, DaemonSet, or Argo Rollout. Use them to test how a single workload absorbs failure without involving the node it runs on.