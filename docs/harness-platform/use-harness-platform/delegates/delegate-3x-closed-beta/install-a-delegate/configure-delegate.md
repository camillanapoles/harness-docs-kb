---
title: "configure-delegate"
path: /harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/configure-delegate.md
depth: 5
in_degree: 3
out_degree: 9
images_b64: 0
---
### Configure pipeline delegateDirect link to heading(configure-pipeline-delegate)

For the CI stages that you want to use Delegate 3.x with, `HARNESS_CI_INTERNAL_ROUTE_TO_RUNNER` and set it to `true`.

Then, as usual. Ensure that you have set **Local** as the **Infrastructure** and that the **Operating System** and **Architecture** match the delegate you installed.

### Set max stage capacityDirect link to heading(set-max-stage-capacity)

You can configure a limit for the maximum number of stages the delegate executes at a given time. When the delegate is at full capacity, new tasks queue and are picked up once capacity frees up.

Add a `MAX_STAGES` variable in the delegate's `config.env` file with a positive integer value:

```
ACCOUNT_ID="<ACCOUNT_ID>"
TOKEN="<DELEGATE_TOKEN>"
TAGS="<your delegate tags>"
URL="<MANAGER_HOST_AND_PORT>"
NAME="<your delegate name>"
...
MAX_STAGES=5
```
For a deeper look at queuing behavior, use cases, and how stages are distributed across delegates, go to [Capacity-Based Stage Queuing](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/capacity-based-stage-queuing.md).

Delegate 3.x env vars use the `HARNESS_*` prefix. `HARNESS_MAX_STAGES` is the current name for this variable; the legacy name `MAX_STAGES` is still accepted as an alias.

### Resource thresholdsDirect link to heading(resource-thresholds)

Delegate 3.x logs CPU and memory usage but does not enforce a resource threshold against it. There is no Delegate 3.x equivalent to the classic delegate's `DELEGATE_CPU_THRESHOLD`, `DELEGATE_MEMORY_THRESHOLD`, or `DELEGATE_CGROUP_MEMORY_THRESHOLD` variables, and the delegate does not reject new tasks based on resource usage.

### Shell task restrictionsDirect link to heading(shell-task-restrictions)

`BLOCK_SHELL_TASK` is not supported in Delegate 3.x.

### Set graceful shutdownDirect link to heading(set-graceful-shutdown)

**AVAILABLE IN VERSION 1.25.2\+**

The delegate supports transaction-aware graceful shutdown. You can configure this behavior in two ways:
1. **Container and process cleanup:** Configure a grace period to allow for a clean shutdown of running containers and processes when a pipeline execution is aborted. Add the `CLEANUP_GRACE_PERIOD_SECONDS` variable to your `config.env`. If set to 0 \(default\), the delegate immediately force-stops containers and processes. If set to a positive value, it first sends a graceful stop signal and waits before escalating to a forced termination.
2. **Delegate shutdown behavior:** Configure how the delegate itself shuts down when it receives a termination signal using `IDLE_WAIT_SECS_BEFORE_STOP`. The delegate stops accepting new transactions, finishes active ones, waits for the configured idle period, then shuts down. The default value is `0` \(immediate shutdown\); the recommended value is `60` seconds.

**CONFIGURATION CHANGES REQUIRE RESTART**

All configuration options are only read on startup. Restart the delegate service after modifying these settings.

### Example config.env for graceful shutdownDirect link to heading(example-configenv)

### Task abort configuration for local executionDirect link to heading(task-abort-configuration-for-local-execution)

When a task runs directly on the delegate's host machine \(such as a Run step without containers\), subprocesses are started on the host. When a stage is aborted or encounters an error, the delegate cleans up these subprocesses.

This feature is only available on Unix-based platforms \(macOS and Linux\). On Windows, the process is terminated by invoking `taskkill.exe /t /f` directly \(a forceful kill\).

Configure the cleanup behavior using these environment variables in `config.env`:
- `HARNESS_SUBPROCESS_KILL_PROCESS_GROUP_MAX_SIGTERM_ATTEMPTS`**:** \(non-negative integer, default: `1`\): Number of SIGTERM signals sent before SIGKILL.
- `HARNESS_SUBPROCESS_KILL_PROCESS_GROUP_RETRY_INTERVAL_SECS`**:** \(positive integer, default: `10`\): Time in seconds between successive SIGTERM signals.

### Example config.env for subprocess cleanupDirect link to heading(example-configenv-subprocess)

### Containerless steps supportDirect link to heading(containerless-steps-support)

By default, most CI steps \(except Run, Run Tests, Background, GitHub Action, and Bitrise Plugin\) run inside containers. With containerless mode enabled, plugin-compatible steps execute directly on the delegate's host machine without container dependencies. This provides better performance and simplifies infrastructure requirements.

To enable containerless execution:
1. **Navigate to the CI stage** where you want to enable containerless execution.
2. **Go to Advanced > Stage Variables.**
3. **Add a new variable:**
  - **Name:** `HARNESS_CI_INTERNAL_CONTAINERLESS`
  - **Type:** String
  - **Value:** `true`

Containerless mode is currently in beta and supports a limited set of CI steps.

### Configure init scriptDirect link to heading(configure-init-script)

The INIT\_SCRIPT feature allows you to execute a pre-startup script before the delegate makes its registration call and loads configurations. This is useful for installing tools, setting up environment variables, and performing other initialization tasks.

For complete documentation on configuring and using init scripts, including command-line flags, environment variables, and Kubernetes deployment examples, go to [Run Initialization Scripts Before Delegate Startup](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/configure-init-script.md).

### Configure custom certificates and mTLSDirect link to heading(configure-custom-certificates-and-mtls)

Delegate 3.x supports custom certificate authorities \(CAs\) and mutual TLS \(mTLS\) authentication for secure communication in enterprise environments with self-signed certificates or strict security requirements. This capability is available starting with Delegate 3.x version 1.40.2.

Go to [Configure Custom Certificates and mTLS](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/custom-certs-and-mtls.md) to find detailed configuration instructions, including environment variables and Kubernetes deployment examples.

### Log file configurationDirect link to heading(log-file-configuration)

The delegate supports automatic log rotation and sanitization. Configure these using environment variables in your `config.env`:

For the log file location on your specific OS, go to the installation guide for , , or .

### MetricsDirect link to heading(metrics)

The delegate exposes metrics on the `/metrics` endpoint for monitoring and observability. By default, the metrics endpoint is available at `http://localhost/metrics`.

Go to [OpenTelemetry observability](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/configure-opentelemetry-observability.md) to export delegate logs and metrics to your own observability stack instead of, or in addition to, scraping `/metrics`.

### Token managementDirect link to heading(token-management)

### Token creationDirect link to heading(token-creation)

The delegate token is automatically generated when a project is created. You can view it by navigating to **Project Settings** > **Delegates** > **Tokens** in the Harness UI.

### Token storageDirect link to heading(token-storage)

The token is stored in the delegate's `config.env` file as the `HARNESS_TOKEN` value. For Kubernetes-based delegates, the token is stored as a Kubernetes secret. If someone gains access to the machine or pod, they can view the token.

### Token rotationDirect link to heading(token-rotation)

Harness does not handle secret rotation. It is your responsibility to rotate delegate tokens and update the corresponding `config.env` file or Kubernetes secret.

### End-to-end demoDirect link to heading(end-to-end-demo)

This video walks through an end-to-end demo of the delegate installation, including usage and a pipeline execution.

### Next stepsDirect link to heading(next-steps)

Continue with one of the following OS-specific installation guides:

| [Previous Install a Delegate on Kubernetes](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-kubernetes-delegate.md) | [Next Install a Delegate on Amazon ECS or AWS Fargate](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-ecs-fargate.md) |

Last updated 1 month ago

Was this helpful?
```
ACCOUNT_ID="<ACCOUNT_ID>"
TOKEN="<DELEGATE_TOKEN>"
TAGS="<your delegate tags>"
URL="<MANAGER_HOST_AND_PORT>"
NAME="<your delegate name>"
...
CLEANUP_GRACE_PERIOD_SECONDS=30
IDLE_WAIT_SECS_BEFORE_STOP=60
```
```
ACCOUNT_ID="<ACCOUNT_ID>"
TOKEN="<DELEGATE_TOKEN>"
TAGS="<your delegate tags>"
URL="<MANAGER_HOST_AND_PORT>"
NAME="<your delegate name>"
...
HARNESS_SUBPROCESS_KILL_PROCESS_GROUP_MAX_SIGTERM_ATTEMPTS=3
HARNESS_SUBPROCESS_KILL_PROCESS_GROUP_RETRY_INTERVAL_SECS=15
```
```
LOG_ENABLE_FILE_LOGGING=true
LOG_MAX_SIZE_MB=100
LOG_MAX_BACKUPS=3
LOG_MAX_AGE_DAYS=28
LOG_COMPRESS=false
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page covers the configuration options that apply to Delegate 3.x regardless of which operating system it runs on. For OS-specific installation and setup instructions, see the individual guides:
- [Install Delegate on macOS](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-macos.md)
- [Install Delegate on Linux](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-linux.md)
- [Install Delegate on Windows](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-windows.md)
- [Install Delegate on Kubernetes](../../../../../harness-platform/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-kubernetes-delegate.md)