---
title: "delegate-environment-variables"
path: /harness-ai/use-harness-platform/delegates/delegate/delegate-reference/delegate-environment-variables.md
depth: 5
in_degree: 6
out_degree: 5
images_b64: 0
---
#### ACCOUNT\IDDirect link to heading(accountid)

The Harness account Id of the account with which this delegate registers.

This value is automatically added to the delegate configuration file \(the application manifest of a Kubernetes delegate\) when you add the delegate.

```
    - name: ACCOUNT_ID
     value: YOUR_ACCOUNT_ID
```
#### DELEGATE\DESCRIPTIONDirect link to heading(delegatedescription)

A text description of the delegate. The description is added to the delegate before registration, in Harness Manager or in YAML. This value is displayed on the delegate details page in Harness Manager.

```
    - name: DELEGATE_DESCRIPTION
     value: ""
```
#### DELEGATE\NAMEDirect link to heading(delegatename)

The name of the delegate. This is the name that identifies a registered delegate in Harness.

This value is not specified when delegate creation is automated. Instead, a script is used to duplicate the delegate YAML file and add a unique name to the `DELEGATE_NAME` environment variable for each delegate to be registered. Go to [Automate delegate installation](../../../../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/automate-delegate-installation.md).

```
    - name: DELEGATE_NAME
     value: qa
```
#### DELEGATE\NAMESPACEDirect link to heading(delegatenamespace)

The namespace for the delegate is taken from the `StatefulSet` namespace.

#### DELEGATE\TAGSDirect link to heading(delegatetags)

Delegate tags are descriptors that are added to the delegate before the registration process, in Harness Manager or in YAML. Harness generates tags based on the delegate name; you can add others. You can specify multiple tags in YAML as a comma-separated list.

Tags are displayed on the delegate details page in Harness Manager. Go to and [Use delegate selectors](../../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md).

#### DYNAMIC\REQUEST\HANDLINGDirect link to heading(dynamicrequesthandling)

This option is deprecated as of delegate version `26.07.89601`. Use `DELEGATE_CPU_THRESHOLD`, `DELEGATE_MEMORY_THRESHOLD` and `DELEGATE_CGROUP_MEMORY_THRESHOLD` to configure resource usage limits individually.

Dynamic request handling is designed to prevent delegates from being overloaded. Enabling `DYNAMIC_REQUEST_HANDLING` will stop acquiring new tasks if the CPU and Memory default threshold is exceeded. By default, the threshold is set to 80%. You can override this value by configuring the `DELEGATE_CPU_THRESHOLD`, `DELEGATE_MEMORY_THRESHOLD` and `DELEGATE_CGROUP_MEMORY_THRESHOLD` variables.

#### DELEGATE\CPU\THRESHOLDDirect link to heading(delegatecputhreshold)

To configure the delegate resource threshold, set the `DELEGATE_CPU_THRESHOLD` env variable to the CPU threshold in percentages. When the threshold is exceeded, the delegate rejects new tasks.

#### DELEGATE\MEMORY\THRESHOLDDirect link to heading(delegatememorythreshold)

To configure the delegate resource threshold, set the `DELEGATE_MEMORY_THRESHOLD` env variable to the memory threshold in percentages. This option takes two memory calculations into account:
- JVM memory usage: This is the memory used by the Delegate's process. If the JVM memory usage exceeds the threshold, the delegate rejects new tasks.
- System memory usage: This considers the system memory usage. If the system's memory usage exceeds the threshold, the delegate rejects new tasks.

When the `DELEGATE_CGROUP_MEMORY_THRESHOLD` option \(see below\) is used, the System memory check mentioned here is skipped and is replaced by the cgroup system memory calculation, which is more accurate for systems that are cgroup-compatible.

#### DELEGATE\CGROUP\MEMORY\THRESHOLDDirect link to heading(delegatecgroupmemorythreshold)

To configure the delegate resource threshold, set the `DELEGATE_CGROUP_MEMORY_THRESHOLD` env variable to the memory threshold in percentages. This is the recommended way for setting system-level memory usage threshold for Delegates running in cgroup compatible environments \(Linux, container runtimes or Kubernetes nodes\).

#### DELEGATE\RESOURCE\THRESHOLDDirect link to heading(delegateresourcethreshold)

Legacy fallback for the CPU and memory resource threshold. This variable only takes effect when `DYNAMIC_REQUEST_HANDLING` is set to `true` and neither `DELEGATE_CPU_THRESHOLD` nor `DELEGATE_MEMORY_THRESHOLD` is set. The default value is `80`.

Use `DELEGATE_CPU_THRESHOLD`, `DELEGATE_MEMORY_THRESHOLD`, and `DELEGATE_CGROUP_MEMORY_THRESHOLD` to configure resource usage limits individually instead.

#### BLOCK\SHELL\TASKDirect link to heading(blockshelltask)

Set this variable to `true` to prevent the delegate from executing Shell Script step tasks. This blocks the `SCRIPT` and `SHELL_SCRIPT_TASK_NG` task types only. It does not block `WIN_RM_SHELL_SCRIPT_TASK_NG` tasks.

#### DELEGATE\TASK\CAPACITYDirect link to heading(delegatetaskcapacity)

Harness enables you to configure a maximum number of tasks for each delegate. This allows Harness Manager to use the task capacity to determine whether to assign a task to the delegate or queue it.

For example, if you set `DELEGATE_TASK_CAPACITY` to a value of 2 and execute 6 tasks in parallel, Harness Manager only executes 2 tasks at a time. If you do not configure `DELEGATE_TASK_CAPACITY`, Harness Manager executes all 6 tasks in parallel.

This functionality is currently behind the feature flag `DELEGATE_TASK_CAPACITY_CHECK` and is available for Harness NextGen only. Contact [Harness Support](mailto:support@harness.io) to enable the feature. When the feature flag is enabled, the task is broadcast every minute in Harness Manager until it expires.

#### DELEGATE\TYPEDirect link to heading(delegatetype)

The type of the delegate.

#### INIT\SCRIPTDirect link to heading(initscript)

Used to specify a script that runs when the delegate is initialized. You can use this environment variable to run scripts on the delegate but this is not a best practice. Delegate initialization should be built into the image; not determined on startup.

#### JAVA\OPTSDirect link to heading(javaopts)

Use the `JAVA_OPTS` environment variable to add or override JVM parameters. The delegate accepts the following JVM options.

#### MANAGER\HOST\AND\PORTDirect link to heading(managerhostandport)

The Harness SaaS manager URL. The specification of HTTPS in the URL indicates the use of port 443.

#### NEXT\GENDirect link to heading(nextgen)

Whether the delegate is registers in Harness NextGen or FirstGen. A value of `true` indicates that the delegate registers in Harness NextGen; a value of `false` indicates that the delegate registers in FirstGen.

#### POLL\FOR\TASKSDirect link to heading(pollfortasks)

Enables or disables polling for delegate tasks. By default, the delegate uses Secure WebSocket \(WSS\) for tasks. If the `PROXY\_\*` settings are used and the proxy or some intermediary does not allow WSS, then set `POLL\_FOR\_TASKS` to true to enable polling.

#### STACK\DRIVER\LOGGING\ENABLEDDirect link to heading(stackdriverloggingenabled)

Delegates send logs to Harness by default. Harness uses these logs for debugging and support. To disable this functionality, set this value to "false".

#### HARNESS\EPHEMERAL\DELEGATE\IMAGEDirect link to heading(harness-ephemeral-delegate-image)

Specifies the image that Harness adds to the step group pod when you run containerized step group steps in ephemeral delegate mode. The variable is required on Delegate 1.x and has no default value. It is optional on the Runner, which discovers the image automatically. For more information, see [Ephemeral delegate mode for containerized step groups](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/containerized-steps/ephemeral-delegate-mode.md).

#### PROXY\\Direct link to heading(proxy)

You can use delegate proxy settings to change how the delegate connects to Harness Manager.

The `secretKeyRef` values are named based on delegate name.

| [Previous Delegate Profile Scripts](../../../../../harness-ai/use-harness-platform/delegates/delegate/delegate-reference/common-delegate-profile-scripts.md) | [Next Docker Environment Variables](../../../../../harness-ai/use-harness-platform/delegates/delegate/delegate-reference/docker-delegate-environment-variables.md) |

Last updated 1 month ago

Was this helpful?
```
    - name: DELEGATE_NAMESPACE
     valueFrom:
      fieldRef:
       fieldPath: metadata.namespace
```
```
    - name: DELEGATE_TAGS
     value: "has_jq, has_gcloud"
```
```
  - name: DYNAMIC_REQUEST_HANDLING
   value: "true"
```
```
   - name: DELEGATE_CPU_THRESHOLD
    value: "80"
```
```
   - name: DELEGATE_MEMORY_THRESHOLD
    value: "80"
```
```
   - name: DELEGATE_CGROUP_MEMORY_THRESHOLD
    value: "80"
```
```
   - name: DELEGATE_RESOURCE_THRESHOLD
    value: "80"
```
```
    - name: BLOCK_SHELL_TASK
     value: "true"
```
```
    - name: DELEGATE_TASK_CAPACITY
     value: "2"
```
```
    - name: DELEGATE_TYPE
     value: "KUBERNETES"
```
```bash
    - name: INIT_SCRIPT
     value: |-
      echo "initializing Delegate"
      echo "Delegate initialized"
```
```bash
    - name: JAVA_OPTS
     value: "-XX:+UseContainerSupport -XX:MaxRAMPercentage=70.0 -XX:MinRAMPercentage=40.0 -XX:+HeapDumpOnOutOfMemoryError"
```
```
    - name: MANAGER_HOST_AND_PORT
     value: https://app.harness.io
```
```
    - name: NEXT_GEN
     value: "true"
```
```
    - name: POLL_FOR_TASKS
     value: "false"
```
```
    - name: STACK_DRIVER_LOGGING_ENABLED
     value: "false"
```
```
    - name: HARNESS_EPHEMERAL_DELEGATE_IMAGE
     value: "us-docker.pkg.dev/gar-prod-setup/harness-public/harness/delegate:3.9.0"
```
```
    - name: PROXY_HOST
     value: ""
    - name: PROXY_PORT
     value: ""
    - name: PROXY_SCHEME
     value: ""
    - name: NO_PROXY
     value: ""
    - name: PROXY_MANAGER
     value: "true"
    - name: PROXY_USER
     valueFrom:
      secretKeyRef:
       name: mydel-proxy
       key: PROXY_USER
    - name: PROXY_PASSWORD
     valueFrom:
      secretKeyRef:
       name: mydel-proxy
       key: PROXY_PASSWORD
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The following environment variables are available for use in the delegate manifest. Some of these variables are included in the YAML by default; you can specify others based on use case.