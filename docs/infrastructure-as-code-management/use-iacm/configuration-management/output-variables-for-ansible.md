---
title: "output-variables-for-ansible"
path: /infrastructure-as-code-management/use-iacm/configuration-management/output-variables-for-ansible.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
## Export variables from an Ansible playbookDirect link to heading(export-variables-from-an-ansible-playbook)

To export variables from an Ansible playbook, write key-value pairs to the `DRONE_OUTPUT` file using the `ansible.builtin.lineinfile` module.

### Example playbookDirect link to heading(example-playbook)

```
---
- name: Fetch system info from remote host and export to Harness
 hosts: all
 gather_facts: true

 tasks:
  - name: Show remote OS info
   ansible.builtin.debug:
    msg: "Remote host {{ inventory_hostname }} is running {{ ansible_distribution }} {{ ansible_distribution_version }}"
  - name: Export OS to Harness output variable
   ansible.builtin.lineinfile:
    path: "{{ lookup('ansible.builtin.env', 'DRONE_OUTPUT') }}"
    line: "REMOTE_OS={{ ansible_distribution }} {{ ansible_distribution_version }}"
    create: true
    insertafter: EOF
   delegate_to: localhost
   run_once: true
```
#### Key pointsDirect link to heading(key-points)
- **DRONE\_OUTPUT path:** Use `lookup('ansible.builtin.env', 'DRONE_OUTPUT')` to get the output file path.
- **Format:** Write variables as `VARIABLE_NAME=value`.
- **delegate\_to:** Use `delegate_to: localhost` to write to the file on the control node, not remote hosts.
- **run\_once:** Use `run_once: true` when exporting from multiple hosts to avoid duplicate writes.
* * *

## Export multiple variablesDirect link to heading(export-multiple-variables)

You can export multiple variables by writing additional lines to `DRONE_OUTPUT`:

Each variable will be available as a separate output variable in Harness.
* * *

## Reference output variablesDirect link to heading(reference-output-variables)

Once exported, output variables can be referenced in subsequent pipeline steps using Harness expressions.

### Within the same stageDirect link to heading(within-the-same-stage)

### Anywhere in the pipelineDirect link to heading(anywhere-in-the-pipeline)

### When step is inside a step groupDirect link to heading(when-step-is-inside-a-step-group)

To find the expression to reference your output variables, find the step in the pipeline execution, and click the **Output** tab.
* * *

## Example usageDirect link to heading(example-usage)

After running the playbook above, you can reference the `REMOTE_OS` variable in a subsequent step:
* * *

## Related conceptsDirect link to heading(related-concepts)
- Go to [Managing large outputs](../../../infrastructure-as-code-management/use-iacm/configuration-management/managing-large-outputs.md) to understand output truncation and file export.

| [Previous Pre-built Images for Ansible](../../../infrastructure-as-code-management/use-iacm/configuration-management/playbooks/manage-dependencies/pre-built-images.md) | [Next Managing Large Ansible Outputs](../../../infrastructure-as-code-management/use-iacm/configuration-management/managing-large-outputs.md) |

Last updated 1 month ago

Was this helpful?
```
- name: Export multiple variables
 ansible.builtin.lineinfile:
  path: "{{ lookup('ansible.builtin.env', 'DRONE_OUTPUT') }}"
  line: "{{ item }}"
  create: true
  insertafter: EOF
 loop:
  - "REMOTE_OS={{ ansible_distribution }} {{ ansible_distribution_version }}"
  - "REMOTE_IP={{ ansible_default_ipv4.address }}"
  - "REMOTE_ARCH={{ ansible_architecture }}"
  - "REMOTE_MEMORY_MB={{ ansible_memtotal_mb }}"
 delegate_to: localhost
 run_once: true
```
```
<+execution.steps.[step_id].output.outputVariables.[output_variable_name]>
```
```
<+pipeline.stages.[stage_id].spec.execution.steps.[step_id].output.outputVariables.[output_variable_name]>
```
```
<+pipeline.stages.[stage_id].spec.execution.steps.[step_group_id].steps.[step_id].build.[output_variable_name]>
```
```bash
- step:
  type: ShellScript
  name: Display Remote OS
  identifier: display_os
  spec:
   shell: Bash
   source:
    type: Inline
    spec:
     script: |
      echo "Deployed to: <+execution.steps.ansible_deploy.output.outputVariables.REMOTE_OS>"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Output variables allow you to export data from Ansible playbook execution to other steps in the stage or anywhere in the pipeline. This page explains how to configure output variables for Ansible playbooks in Harness.