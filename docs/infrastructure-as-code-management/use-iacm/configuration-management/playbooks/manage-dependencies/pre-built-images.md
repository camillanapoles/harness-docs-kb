---
title: "Start from Harness Ansible base image"
path: /infrastructure-as-code-management/use-iacm/configuration-management/playbooks/manage-dependencies/pre-built-images.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
# Start from Harness Ansible base image
FROM plugins/harness_ansible:<version>

# Switch to harness user (required for pip)
USER harness

# Install tabulate Python package
# Pin version for reproducibility
RUN pip install --user tabulate==0.9.0

# Verify it's installed
RUN python3.11 -c "import tabulate; print('✓ tabulate installed:', tabulate.__version__)"
```
```bash
# Build the image
docker build -t myorg/ansible-ee-tabulate:1.0.0 .

# Verify the package is installed
docker run --rm myorg/ansible-ee-tabulate:1.0.0 \

python3.11 -c "import tabulate; print('✓ tabulate version:', tabulate.__version__)"

# Expected output:
# ✓ tabulate version: 0.9.0

# Push to your registry
docker push myorg/ansible-ee-tabulate:1.0.0
```
```go
---
- name: Test tabulate package
hosts: localhost
gather_facts: false

tasks:
  - name: Format data as table using tabulate
ansible.builtin.shell: |
python3.11 << 'EOF'
from tabulate import tabulate

data = [
["Name", "Age", "City"],
["Alice", 30, "New York"],
["Bob", 25, "San Francisco"],
["Charlie", 35, "Boston"],
]

print(tabulate(data, headers="firstrow", tablefmt="grid"))
EOF
register: table_output
changed_when: false
  - name: Display formatted table
ansible.builtin.debug:
msg: "{{ table_output.stdout }}"
```
```bash
# Test with custom image (should work)
docker run --rm \

-v "$(pwd):/runner" \

-w /runner \

myorg/ansible-ee-tabulate:1.0.0 \

ansible-playbook test-tabulate.yml
```
```javascript
TASK [Display formatted table] *************************************************
ok: [localhost] => {
"msg": "+----------+-------+-----------------+\n| Name | Age | City |\n+==========+=======+=================+\n| Alice | 30 | New York |\n+----------+-------+-----------------+\n| Bob | 25 | San Francisco |\n+----------+-------+-----------------+\n| Charlie | 35 | Boston |\n+----------+-------+-----------------+"
}
```
```bash
# Test with base image (should fail)
docker run --rm \

plugins/harness_ansible \

```
fatal: [localhost]: FAILED! => {
  "msg": "non-zero return code",
  "stderr": "Traceback (most recent call last):\n File \"<stdin>\", line 1, in <module>\nModuleNotFoundError: No module named 'tabulate'"
}
```
```
- step:
  type: IACMAnsiblePlugin
  name: Run Ansible with custom image
  identifier: run_ansible
  spec:
   command: run
   connectorRef: dockerhub
   image: myorg/ansible-ee-tabulate:1.0.0
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Custom images pre-install dependencies in a Docker image, eliminating installation time on every pipeline run. Execution environments are containerized runtime environments for executing Ansible playbooks in Harness IaCM. By building custom images, you can package Ansible Core, Python dependencies, system packages, and Ansible collections into a reusable container that runs faster and provides consistent, reproducible builds across all pipeline executions.
* * *

## Why build custom imagesDirect link to heading(why-build-custom-images)

Custom execution environment images provide several benefits over installing dependencies at runtime:
- **Faster pipelines:** Pre-install dependencies once instead of downloading them on every pipeline run.
- **Python packages pre-installed:** Required by Ansible plugins, filters, and custom modules.
- **Ansible collections and roles bundled:** Include collections in the image instead of downloading at runtime.
- **Include system packages:** Add OS-level tools not in the base image, such as `sshpass`, `rsync`, or `jq`.
- **Reproducible builds:** Lock dependency versions for consistent environments across development, testing, and production.
- **Isolation:** Different projects can have different images with different dependencies.
* * *

## Build a custom imageDirect link to heading(build-a-custom-image)

This example demonstrates adding the `tabulate` Python package to format data as tables. The formatting code runs inside the Ansible container and requires the `tabulate` package.

### Create the DockerfileDirect link to heading(create-the-dockerfile)

Create a `Dockerfile` that extends the Harness Ansible base image:

### Build and push the imageDirect link to heading(build-and-push-the-image)

Run the following commands to build, verify, and push your custom image:
* * *

## Test the custom image locally \(optional\)Direct link to heading(test-the-custom-image-locally-optional)

You can optionally test your custom image locally before using it in Harness to verify the package works correctly.

### Create a test playbookDirect link to heading(create-a-test-playbook)

Create `test-tabulate.yml` with the following content:

### Run the test with your custom imageDirect link to heading(run-the-test-with-your-custom-image)

Run the test playbook using your custom image:

#### Expected outputDirect link to heading(expected-output)

### Verify it fails without the custom imageDirect link to heading(verify-it-fails-without-the-custom-image)

Confirm the package is required by testing with the base image:

#### Expected outputDirect link to heading(expected-output-1)

This confirms your custom execution environment is working correctly.
* * *

## Use the custom image in HarnessDirect link to heading(use-the-custom-image-in-harness)

After you verify your custom image works locally, reference it in your Harness pipeline.

### Update your pipeline YAMLDirect link to heading(update-your-pipeline-yaml)

In your pipeline YAML, update the `IACMAnsiblePlugin` step to reference your custom image:

Make sure your playbook in the Harness workspace uses the `tabulate` package as shown in the test example.

| [Previous Runtime Installation for Ansible](../../../../../infrastructure-as-code-management/use-iacm/configuration-management/playbooks/manage-dependencies/runtime-installation.md) | [Next Output Variables for Ansible](../../../../../infrastructure-as-code-management/use-iacm/configuration-management/output-variables-for-ansible.md) |

Last updated 1 month ago

Was this helpful?
```