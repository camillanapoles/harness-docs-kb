---
title: "ssm-chaos-by-id"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-id.md
depth: 5
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Custom in-instance chaos:** Run a shell script \(`AWS-RunShellScript` or a custom document\) that fails a custom subsystem not covered by another fault.
- **Filesystem corruption:** Use a custom document that truncates or corrupts a specific application data file.
- **Kernel-level chaos:** Trigger kernel panic or specific syscall failures via a custom document.
- **One-off pre-prod failures:** Use a one-shot SSM document to validate a hypothesis without authoring a new dedicated fault.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **SSM document available:** `DOCUMENT_NAME` is a valid SSM document name in `REGION` \(AWS-managed like `AWS-RunShellScript`, or a custom document you authored\). The document must be readable by the chaos pod's IAM principal.
- **Target instance is reachable via SSM:** The instance has the SSM Agent running and an instance profile with `AmazonSSMManagedInstanceCore`.

### PermissionsDirect link to heading(permissions)
- `ssm:GetDocument` and `ssm:DescribeDocument` resolve `DOCUMENT_NAME`.
- `ssm:SendCommand` and `ssm:GetCommandInvocation` send the command and read the result.
- `ssm:CancelCommand` is used to roll back if the experiment is aborted.
- `ssm:DescribeInstanceInformation` confirms the SSM Agent is online before the fault starts.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`EC2_INSTANCE_ID`

ID of the target EC2 instance \(or a comma-separated list of IDs\).

`REGION`

AWS region that hosts the target instance.

**Chaos**

`DOCUMENT_NAME`

Name of the SSM document to run \(for example `AWS-RunShellScript` or a custom document\).

`""`

`PLUGIN_NAME`

Name of the plugin inside the document to execute. Required when the document defines multiple plugins.

`""`

`PARAMETERS`

JSON-encoded parameters passed to the SSM document. The format depends on the document's parameter schema.

`""`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The chaos pod waits this long for the command to complete.

`60`

`CHAOS_INTERVAL`

Delay between successive runs of the document \(in seconds\).

`SEQUENCE`

Order in which multiple instances are processed: `parallel` or `serial`.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

**Store custom documents in source control**

Custom SSM documents executed via the fault should live in source control \(CloudFormation, Terraform, or your IaC of choice\). This makes the chaos surface auditable and lets reviewers trace exactly what runs on the target instance.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault calls `SendCommand` on `DOCUMENT_NAME` \(with `PLUGIN_NAME` and `PARAMETERS`\) against `EC2_INSTANCE_ID` in `REGION`, waits up to `TOTAL_CHAOS_DURATION` seconds for the command to complete, and reads the result with `GetCommandInvocation`.
- AWS sends the document to the target instance via the SSM control channel.
- The SSM Agent on the instance runs the document with the specified plugin and parameters.
- The chaos pod polls `GetCommandInvocation` until the command exits or `TOTAL_CHAOS_DURATION` is reached.
- The exact effect on the instance depends entirely on the document and parameters supplied.

### Signals to watchDirect link to heading(signals-to-watch)

The signals depend on the document. For shell-based chaos \(`AWS-RunShellScript`\), useful signals include:
- **Command status:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ssm get-command-invocation --command-id <id> --instance-id <id>` to read the exit code and stdout/stderr.
- **Application-side metrics:** Use Prometheus probes appropriate to whatever the document is exercising.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. List in-flight SSM commands on the instance.
2. Read the result after the command finishes.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The chaos pod stops polling and exits.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio calls `CancelCommand` to abort the in-flight SSM command.
- **Manual recovery:** Side effects of the document \(files, processes, configuration changes\) are not automatically reverted. Either author the document to clean up on exit, or run a follow-up document that reverts the changes.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Document fidelity:** The fault is only as predictable as the document. Untested documents may have unintended effects.
- **No automatic rollback:** Side effects persist after the fault ends unless the document includes cleanup.
- **SSM Agent required:** Instances without the SSM Agent online cannot be targeted.
- **Single document per fault:** One fault runs one document. Chain experiments to run multiple documents.
- **Timeouts:** Long-running documents may exceed `TOTAL_CHAOS_DURATION` and be cancelled before they complete.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

SSM chaos by ID fails with InvalidDocument

The `DOCUMENT_NAME` you supplied does not exist in `REGION`, or the chaos pod's IAM principal lacks `ssm:GetDocument` permission for it. Confirm with `aws ssm describe-document --name <document-name> --region <region>`. For custom documents, ensure they were created in `REGION` and the IAM principal has access.

SSM chaos by ID fails with InvocationDoesNotExist

The SSM Agent on the target instance is not online, or the instance does not have an instance profile with `AmazonSSMManagedInstanceCore`. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

SSM chaos by ID times out before the document completes

`TOTAL_CHAOS_DURATION` is shorter than the document's runtime. Increase `TOTAL_CHAOS_DURATION`, or restructure the document into smaller steps. For documents that intentionally run long \(a long-running stress test\), set `TOTAL_CHAOS_DURATION` larger than the longest expected runtime plus buffer.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [SSM chaos by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-tag.md): Run an SSM document against instances selected by tag.
- [EC2 process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md): Use a dedicated process-kill fault instead of a custom document.
- [EC2 CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md): Use a dedicated CPU stress fault instead of a custom document.

| [Previous SSM](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm.md) | [Next SSM Chaos by Tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-tag.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeInstances",
    "ec2:DescribeInstanceStatus"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ssm:SendCommand",
    "ssm:CancelCommand",
    "ssm:GetCommandInvocation",
    "ssm:DescribeInstanceInformation",
    "ssm:GetDocument",
    "ssm:DescribeDocument"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ssm list-command-invocations \

 --region <region> \

 --details \

 --query "CommandInvocations[?Status=='InProgress'].[CommandId,DocumentName,Status]"
```
```bash
aws ssm get-command-invocation \

 --command-id <command-id> \

 --instance-id <id>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

SSM chaos by ID runs an arbitrary AWS Systems Manager document against a target EC2 instance selected by instance ID. Use the fault when you need to inject custom chaos that is not covered by a dedicated EC2 fault, by providing your own SSM document \(`DOCUMENT_NAME`\), plugin name \(`PLUGIN_NAME`\), and parameters \(`PARAMETERS`\).

Use SSM chaos by ID to extend the chaos surface area: run a custom shell script for a fault not yet built natively, exercise a domain-specific failure \(filesystem corruption, kernel panic\), or run a pre-approved AWS-managed document such as `AWS-RunShellScript` against a specific instance.

**Generic-purpose fault**

SSM chaos by ID gives the chaos pod the ability to run any SSM document on a target instance. Use a dedicated fault \(`ec2-cpu-hog`, `ec2-network-latency`, etc.\) when one exists. Reserve the fault for genuinely custom scenarios and review the SSM document under version control before each run.

Property

Value

**Fault ID**

`ssm-chaos-by-id`

**Target**

EC2 instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Partial. Whether the change is reverted depends on the SSM document you provide.