---
title: "managing-large-outputs"
path: /infrastructure-as-code-management/use-iacm/configuration-management/managing-large-outputs.md
depth: 3
in_degree: 3
out_degree: 3
images_b64: 0
---
## View Ansible outputDirect link to heading(view-ansible-output)

Ansible execution results are available in multiple locations:
- **Pipeline Run:** Execution logs and summary statistics
- **Playbook/Inventory Activity History:** Historical execution data
- **Host View:** Per-host task results and status
- **Custom Export:** Full output to file. Go to to configure file-based output.
- **Output Variables:** Export data for use in subsequent pipeline steps. Go to [Output variables for Ansible](../../../infrastructure-as-code-management/use-iacm/configuration-management/output-variables-for-ansible.md) to configure output variables.
* * *

## Automatic truncationDirect link to heading(automatic-truncation)

The Ansible plugin applies two levels of truncation to manage output size.

### Message truncation \(per-task\)Direct link to heading(message-truncation-per-task)

**Applies to:** Individual task `msg` and `skip_reason` fields exceeding 1000 characters

**Action:** Truncates to 1000 characters with `" ... [truncated]"` suffix

#### ConfigurationDirect link to heading(configuration)

#### ExampleDirect link to heading(example)
* * *

### Circuit breaker \(payload size limit\)Direct link to heading(circuit-breaker-payload-size-limit)

**Trigger:** Final JSON payload exceeds 5 MB

#### BehaviorDirect link to heading(behavior)
- Removes all `tasks` arrays from host results
- Preserves host-level stats \(changed, failures, ok, rescued, skipped, unreachable\)
- Preserves metadata \(playbook, inventory, status, duration\)

#### Example outputDirect link to heading(example-output)

#### What's preservedDirect link to heading(whats-preserved)
* * *

## Export full output to fileDirect link to heading(export-full-output-to-file)

When truncation occurs, detailed task information is removed from telemetry. Export full output to a file for debugging complex failures, compliance and audit requirements, or long-term archival.

### Configure file exportDirect link to heading(configure-file-export)

Set the `ANSIBLE_OUTPUT_FILE` environment variable to specify the output file path:

### File export behaviorDirect link to heading(file-export-behavior)
1. Writes complete structured output before any truncation
2. Includes all hosts, tasks, and messages in full
3. Pretty-printed JSON format
4. Truncation still applies to telemetry payload

### Example outputDirect link to heading(example-output-1)
* * *

## Upload output to object storageDirect link to heading(upload-output-to-object-storage)

When `ANSIBLE_OUTPUT_FILE` is configured, the output file can be uploaded to cloud storage \(S3, GCS, Azure Blob\) as a subsequent pipeline step.

Go to [Build and upload artifacts](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-upload-an-artifact.md) to review configuration options for uploading artifacts to object storage.
* * *

## Log output examplesDirect link to heading(log-output-examples)

### No truncationDirect link to heading(no-truncation)

### With truncationDirect link to heading(with-truncation)
* * *

## Configuration referenceDirect link to heading(configuration-reference)

Variable

Default

Description

`ANSIBLE_MAX_TASK_MSG_SIZE`

1000

Maximum characters for task message fields

`ANSIBLE_OUTPUT_FILE`

\(unset\)

Path to write full output before truncation
* * *

## FAQDirect link to heading(faq)

Why is my task output truncated?

Individual task messages exceeding 1KB are automatically truncated. Set the ANSIBLE\_OUTPUT\_FILE environment variable to preserve full output to a file.

Why do I not see task details in the UI?

When payload exceeds 5MB, task arrays are removed and only host-level stats are sent. Set the ANSIBLE\_OUTPUT\_FILE environment variable to capture full details to a file.

Can I increase the 5MB limit?

The 5MB limit is fixed to ensure system stability. Use ANSIBLE\_OUTPUT\_FILE to capture full output to a file instead.

Does truncation affect billing?

No. Host-level stats are always preserved and used for usage tracking.

Where should I store the output file?

The /harness/ directory is recommended. The file persists within the step execution and can be uploaded to object storage in a subsequent pipeline step.
* * *

## Related conceptsDirect link to heading(related-concepts)
- Go to [Output variables for Ansible](../../../infrastructure-as-code-management/use-iacm/configuration-management/output-variables-for-ansible.md) to export data from playbooks to other pipeline steps.

| [Previous Output Variables for Ansible](../../../infrastructure-as-code-management/use-iacm/configuration-management/output-variables-for-ansible.md) | [Next Enforce OPA Policies on Ansible Pipelines](../../../infrastructure-as-code-management/use-iacm/configuration-management/opa-policies.md) |

Last updated 1 month ago

Was this helpful?
```
ANSIBLE_MAX_TASK_MSG_SIZE=1000 # Default: 1000 characters
```
```
{
 "name": "Install packages",
 "status": "ok",
 "msg": "Long command output... [truncated]",
 "duration_ms": 5432
}
```
```
⚠️ WARNING: Ansible payload exceeds maximum size limit:
  Payload size: 5.5 MB
  Limit: 5 MB
  Hosts: 100
  Sending summary-only payload to server for telemetry.

Summary payload size: 12.57 KB (original: 5.47 MB)
```
```
{
 "playbook": "deploy-app",
 "inventory": "prod-inventory",
 "status": "success",
 "duration_ms": 45320,
 "hosts": {
  "web-01": {
   "address": "10.0.1.5",
   "stats": {
    "ok": 150,
    "changed": 20,
    "failures": 0,
    "skipped": 5
   }
  }
 }
}
```
```
ANSIBLE_OUTPUT_FILE=ansible-output.json
```
```
Writing full output to file: ansible-output.json
📝 Full ansible output written to: /harness/ansible-output.json (8.42 MB)
  Inventory: prod-inventory | Playbook: deploy-app
```
```
Payload size: 2.34 MB (limit: 5 MB)
```
```
⚠️ WARNING: Ansible payload exceeds maximum size limit:
  Payload size: 25.8 MB
  Limit: 5 MB
  Hosts: 200
  Sending summary-only payload to server for telemetry.

Summary payload size: 82.45 KB (original: 25.80 MB)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Ansible plugin automatically manages large playbook outputs through truncation and file export options. This ensures reliable telemetry while preserving access to full execution details.