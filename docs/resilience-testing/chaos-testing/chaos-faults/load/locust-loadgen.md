---
title: "locust-loadgen"
path: /resilience-testing/chaos-testing/chaos-faults/load/locust-loadgen.md
depth: 4
in_degree: 2
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **API latency under load:** When `USERS` virtual users hit `HOST` at `SPAWN_RATE` users/second, does p95/p99 stay inside the SLA?
- **Autoscaling fidelity:** Does HPA, KEDA, or a custom autoscaler add capacity inside the alerting SLA?
- **Rate limiting and quotas:** Does the rate limiter return `429`s correctly under sustained burst traffic without leaking errors downstream?
- **OAuth/credentialed APIs:** Use `GRANT_TYPE=client_credentials` \(or another grant\) in the Locust script to test authenticated endpoints under load.
- **Distributed load:** Drive load from `REPLICA` runner pods \(pinned to `NODE_NAMES`\) to spread egress and avoid hitting per-pod limits.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Locust task file:** A ConfigMap in the chaos runner namespace that contains the Locust `config.py` mounted at `CONFIG_MAP_FILE`. Provide it through the helper pod spec.
- **Target host reachable:** `HOST` is reachable from the chaos infrastructure cluster.
- **Image accessible:** `LOAD_IMAGE` \(default `chaosnative/locust-loadgen:latest`\) is pullable from the cluster, or mirror it to your own registry and override the tunable.
- **Node selectors \(optional\):** If `NODE_NAMES` is set, the runner pods are scheduled only on the listed nodes \(comma-separated\).

### PermissionsDirect link to heading(permissions)

The fault needs no container privileges. The fault runs on a namespace-scoped or cluster-scoped install with only the , which cover reading the Locust task ConfigMap and creating the runner pods in the chaos runner namespace.

Go to [Kubernetes fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Locust loadgen to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`HOST`

URL of the target host \(for example `https://api.example.com`\).

`https://google.com`

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault, in seconds. Locust runs for this period.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`USERS`

Number of concurrent virtual users per runner pod.

`300`

`SPAWN_RATE`

Number of virtual users to spawn per second.

`REPLICA`

Number of runner pods to launch. Total virtual users equal `USERS x REPLICA`.

`3`

`LOAD_TYPE`

Type of load produced by the script \(used by the Locust task to choose a profile, for example `load`, `spike`, `stress`\).

`load`

`GRANT_TYPE`

OAuth grant type used by the script when the target needs credentials \(for example `client_credentials`\).

`client_credentials`

**Advanced**

`NODE_NAMES`

Comma-separated node names where runner pods are scheduled. Empty means any node.

`""`

`CONFIG_MAP_FILE`

Path inside the runner pod where the Locust task file is mounted from the supplied ConfigMap.

`/tmp/config.py`

`LOAD_IMAGE`

Container image used to run Locust inside each runner pod.

`chaosnative/locust-loadgen:latest`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

### Sample task fileDirect link to heading(sample-task-file)

The ConfigMap mounted at `CONFIG_MAP_FILE` contains the Locust task file. A minimal `config.py`:

Go to the [Locust documentation](https://docs.locust.io/) to read the task reference.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault launches `REPLICA` runner pods running `LOAD_IMAGE`, mounts the Locust task file from the ConfigMap at `CONFIG_MAP_FILE`, runs `locust` against `HOST` with `USERS` concurrent virtual users at `SPAWN_RATE` per second for `TOTAL_CHAOS_DURATION`, then tears the runner pods down.
- The target host sees sustained synthetic traffic for `TOTAL_CHAOS_DURATION` seconds at the rate driven by `USERS`, `SPAWN_RATE`, and `REPLICA`.
- Application metrics on the target \(latency, throughput, error rate\) shift in line with the load profile.
- Autoscalers \(HPA, KEDA\) may add capacity if CPU/RPS thresholds are reached.
- After the duration ends, the runner pods are deleted; traffic from the fault stops within seconds.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application latency:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on the application's request-duration histogram and assert p95/p99 stays inside the SLA.
- **Error rate:** Use a Prometheus probe on the application's 5xx counter and assert it stays below threshold.
- **Autoscaling reaction:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `kubectl get hpa <name>` to assert replicas grew.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Watch the runner pod logs for Locust output.
You should see Locust's per-second stats lines \(RPS, response times, failures\).
2. Inspect target metrics.
Use your APM tool \(Prometheus, Datadog, New Relic\) to confirm RPS and latency rose during the chaos window and recovered afterwards.
3. Confirm the runner pods were cleaned up.
The pods should be gone after the experiment ends.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops Locust and deletes the runner pods when `TOTAL_CHAOS_DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops Locust and cleans up the runner pods.
- **Manual recovery:** If the runner pods survive an abort, delete them with `kubectl delete pods -n <chaos-namespace> -l name=locust-load-generator`.
- **Workload recovery:** Application metrics recover as soon as synthetic traffic stops; HPA-driven replicas scale back in over the autoscaler cooldown.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single host per run:** The fault drives load against one `HOST`; running against many hosts requires that the script address them inside one task file.
- **Distributed runners are independent:** Each runner pod tracks its own users and statistics; aggregate them in the target's APM, not in the per-pod logs.
- **No mid-flight reconfigure:** Changes to `USERS`, `SPAWN_RATE`, or the task file require re-running the experiment.
- **Cluster network egress:** Synthetic traffic leaves the chaos infrastructure cluster; egress costs and per-host rate limits apply.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Locust loadgen runner pods fail to start

Confirm the ConfigMap containing `config.py` exists in the chaos runner namespace and is mounted at `CONFIG_MAP_FILE`. If `NODE_NAMES` is set, verify each node name matches `kubectl get nodes` exactly.

Locust loadgen runner pod stuck in ImagePullBackOff

`LOAD_IMAGE` defaults to `chaosnative/locust-loadgen:latest`. If your cluster cannot reach `docker.io`, mirror the image to a registry you can reach and set `LOAD_IMAGE` to that path.

Target host not reachable from the chaos infrastructure cluster

Confirm `HOST` is reachable from inside the cluster: `kubectl run debug --image=alpine --rm -it -n <chaos-namespace> -- wget -qO- <HOST>`. Adjust network policies, security groups, or egress rules to allow traffic from the chaos runner namespace.

Locust loadgen reports zero RPS or all failures

Check the task file \(`config.py`\) and confirm `self.client` points at a valid path under `HOST`. If `HOST` needs authentication, confirm the task fetches an OAuth token using `GRANT_TYPE` and attaches it to subsequent calls.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [K6 loadgen](../../../../resilience-testing/chaos-testing/chaos-faults/load/k6-loadgen.md): Generate load with k6 \(JavaScript-based\) instead of Locust.
- [Pod HTTP latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-http-latency.md): Inject latency on the server side instead of driving load from outside.
- [Pod CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-cpu-hog.md): Stress server CPU instead of driving traffic.

| [Previous K6 Loadgen](../../../../resilience-testing/chaos-testing/chaos-faults/load/k6-loadgen.md) | [Next Kube Resilience](../../../../resilience-testing/chaos-testing/chaos-faults/kube-resilience.md) |

Last updated 12 days ago

Was this helpful?
```python
from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
  wait_time = between(0.5, 1.5)

  @task
  def index(self):
    self.client.get("/")

  @task(3)
  def health(self):
    self.client.get("/health")
```
```bash
kubectl logs -n <chaos-namespace> -l name=locust-load-generator -f
```
```bash
kubectl get pods -n <chaos-namespace> -l name=locust-load-generator
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Locust loadgen runs a [Locust](https://locust.io/) load-test script against `HOST` from `REPLICA` helper pods inside the chaos infrastructure cluster for `TOTAL_CHAOS_DURATION` seconds, then stops. Each runner spawns `USERS` virtual users at `SPAWN_RATE` users per second. The Locust task file is supplied via a ConfigMap mounted at `CONFIG_MAP_FILE` \(default `/tmp/config.py`\), so the load profile is fully driven by the script.

Use Locust loadgen to test how a target workload behaves under sustained Python-driven synthetic load: whether application latency stays inside the SLA, whether autoscaling kicks in, whether circuit breakers and rate limiters work as expected, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`locust-loadgen`

**Target**

HTTP endpoints reachable from the cluster

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault stops the load and deletes its runner pods when it ends.