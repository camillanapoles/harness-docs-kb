---
title: "ssm-chaos-by-tag"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-tag.md
depth: 5
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Custom in-instance chaos across a tier:** Run a shell script that fails a custom subsystem on every instance tagged for a specific service.
- **Filesystem corruption across replicas:** Use a custom document that truncates a specific application data file on a percentage of tagged hosts.
- **Tag-scoped one-off failures:** Validate hypotheses on a tagged fleet without authoring a new dedicated fault.
- **Blast-radius validation:** Confirm `INSTANCE_AFFECTED_PERC` keeps custom-chaos impact within the planned scope.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **SSM document available:** `DOCUMENT_NAME` is a valid SSM document in `REGION` \(AWS-managed or custom\). Readable by the chaos pod's IAM principal.
- **Target instances are reachable via SSM:** At least one instance carrying the tag in `EC2_INSTANCE_TAG` in `REGION` has the SSM Agent running and an instance profile with `AmazonSSMManagedInstanceCore`.

### PermissionsDirect link to heading(permissions)

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`EC2_INSTANCE_TAG`

Tag selector in `key:value` format \(for example `app:frontend`\).

`REGION`

AWS region that hosts the target instances.

**Chaos**

`DOCUMENT_NAME`

Name of the SSM document to run.

`""`

`PLUGIN_NAME`

Name of the plugin inside the document to execute.

`""`

`PARAMETERS`

JSON-encoded parameters passed to the SSM document.

`""`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances to target. `0` targets one instance.

`0`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`CHAOS_INTERVAL`

Delay between successive runs of the document \(in seconds\).

`DEFAULT_HEALTH_CHECK`

When `true`, the fault performs default health checks against the targeted instances.

`false`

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

**Tag selector \+ INSTANCE\_AFFECTED\_PERC defines your blast radius**

The combination of `EC2_INSTANCE_TAG` and `INSTANCE_AFFECTED_PERC` decides how many instances the document runs on. Start with a narrow tag and a low percentage when piloting a new document.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault resolves the tag in `EC2_INSTANCE_TAG` to a list of instance IDs in `REGION`, calls `SendCommand` on `DOCUMENT_NAME` \(with `PLUGIN_NAME` and `PARAMETERS`\) for the chosen percentage \(`INSTANCE_AFFECTED_PERC`\), and polls `GetCommandInvocation` until each command completes or `TOTAL_CHAOS_DURATION` is reached.
- AWS sends the document to each selected instance via the SSM control channel.
- The SSM Agent on each instance runs the document with the specified plugin and parameters.
- The chaos pod polls `GetCommandInvocation` for each instance until the command exits or `TOTAL_CHAOS_DURATION` is reached.
- The exact effect on each instance depends entirely on the document.

### Signals to watchDirect link to heading(signals-to-watch)

The signals depend on the document. Typically:
- **Command status per instance:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that lists in-flight `SendCommand` invocations matching the experiment's command ID.
- **Tag-scoped application metrics:** Use Prometheus probes filtered to the tagged instances to confirm the impact stays within scope.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. List the tagged instances and confirm the fault matched the expected set.
2. List in-flight SSM commands across those instances.
3. Read a result for one instance after completion.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The chaos pod stops polling and exits.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio calls `CancelCommand` for in-flight invocations on every targeted instance.
- **Manual recovery:** Side effects on each instance are not automatically reverted. Either author the document to clean up on exit, or run a follow-up document that reverts the changes.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Document fidelity:** The fault is only as predictable as the document. Untested documents may have unintended effects multiplied across the fleet.
- **No automatic rollback:** Side effects persist after the fault ends unless the document includes cleanup.
- **SSM Agent required:** Instances without the SSM Agent online are skipped silently.
- **Tag must resolve to at least one reachable instance:** If `EC2_INSTANCE_TAG` matches nothing in `REGION`, the fault fails fast.
- **Per-instance timeouts:** Long-running documents may exceed `TOTAL_CHAOS_DURATION` and be cancelled before they complete on some instances but succeed on others.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

SSM chaos by tag selects zero instances

The most common causes are: `EC2_INSTANCE_TAG` is misformatted \(correct form is `key:value`\); the tag has a typo; the tag exists in a different region than `REGION`; or no matching instances have the SSM Agent online. Verify with `aws ec2 describe-instances --filters "Name=tag:<key>,Values=<value>"`, then `aws ssm describe-instance-information` to confirm SSM reachability.

SSM chaos by tag ran the document on more instances than expected

`INSTANCE_AFFECTED_PERC` was higher than intended, or the tag selector matched more instances than expected. List the matched instances with `aws ec2 describe-instances --filters "Name=tag:<key>,Values=<value>"` before re-running. Reduce `INSTANCE_AFFECTED_PERC` and narrow the tag to constrain blast radius.

SSM chaos by tag succeeded on some instances and timed out on others

The document took longer than `TOTAL_CHAOS_DURATION` on some hosts \(heterogeneous load, slow disks, etc.\). Increase `TOTAL_CHAOS_DURATION`, or restructure the document to short-circuit when it sees pre-existing chaos already in place. To force serial execution and observe per-host behaviour, set `SEQUENCE=serial`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [SSM chaos by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-id.md): Run an SSM document against a specific instance by ID.
- [EC2 process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-process-kill.md): Use a dedicated process-kill fault instead of a custom document.
- [EC2 stop by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md): Stop tagged instances entirely instead of running a custom document on them.

| [Previous SSM Chaos by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ssm/ssm-chaos-by-id.md) | [Next FIS](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fis.md) |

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
aws ec2 describe-instances \

 --region <region> \

 --filters "Name=tag:<key>,Values=<value>" \

 --query "Reservations[].Instances[].[InstanceId]"
```
```bash
aws ssm list-commands \

 --filters "key=Status,value=InProgress" \

 --query "Commands[].[CommandId,DocumentName,Status]"
```
```bash
aws ssm get-command-invocation \

 --command-id <command-id> \

 --instance-id <instance-id>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

SSM chaos by tag runs an arbitrary AWS Systems Manager document against EC2 instances selected by tag. Use the fault when you need to apply custom chaos that is not covered by a dedicated EC2 fault to a logical group of instances \(an environment, a service, a tier\).

Use SSM chaos by tag to extend the chaos surface across a tagged fleet: run a custom shell script across a service tier, exercise a domain-specific failure on every replica of a workload, or run an AWS-managed document such as `AWS-RunShellScript` against every instance carrying a tag.

**Generic-purpose fault**

SSM chaos by tag gives the chaos pod the ability to run any SSM document on every matching instance. Use a dedicated fault when one exists, and constrain blast radius with `INSTANCE_AFFECTED_PERC` and a narrow tag selector. Review the SSM document under version control before each run.

Property

Value

**Fault ID**

`ssm-chaos-by-tag`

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