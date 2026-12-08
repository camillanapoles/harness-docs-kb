---
title: "iacm"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/iacm.md
depth: 6
in_degree: 1
out_degree: 2
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- The available IaCM steps
- How to configure Terraform, OpenTofu, TFLint, and Tofu module test steps
- A complete IaCM pipeline example

## Available IaCM stepsDirect link to heading(available-iacm-steps)

Step

Template ID

Description

Terraform

`terraformStep@1.0.0`

Execute Terraform commands \(init, plan, apply, destroy, and more\)

OpenTofu

`openTofuStep@1.0.0`

Execute OpenTofu commands with full Terraform compatibility

TFLint

`tfLintStep@1.0.0`

Lint Terraform configurations for errors and best practice violations

Tofu Module Test

`tofuModuleTestStep@1.0.0`

Test OpenTofu modules for expected outputs and behavior

## Terraform stepDirect link to heading(terraform-step)

**Template:** `terraformStep@1.0.0` · Module: IaCM

Execute Terraform commands within your pipeline. Supports the full Terraform lifecycle including init, plan, apply, destroy, and more. Runs in the `plugins/harness_terraform_vm` container image.

### Supported commandsDirect link to heading(supported-commands)

`init`

Initialize Terraform working directory

`plan`

Create execution plan

`apply`

Apply changes to infrastructure

`destroy`

Destroy managed infrastructure

`plan-destroy`

Plan infrastructure destruction

`plan-refresh-only`

Plan with refresh only \(no changes\)

`apply-refresh-only`

`detect-drift`

Detect configuration drift

`validate`

Validate configuration files

`migrate-state`

Migrate state between backends

`import`

Import existing infrastructure

### InputsDirect link to heading(inputs)

Input

Type

Required

`command`

select

Yes

Terraform command to execute

`target`

array

No

Target resources \(visible when `command=plan`\)

`replace`

Resources to replace \(visible when `command=plan`\)

list \(grid\)

Import resources with ID and Address \(visible when `command=import`\)

`image`

string

Plugin image \(default: `plugins/harness_terraform_vm`\)

### Provider authenticationDirect link to heading(provider-authentication)

The Terraform step automatically handles authentication for major cloud providers:

Provider

Supported Methods

AWS

Access key, secret key, session token, assume role, OIDC

GCP

OIDC token, project ID, workload pool, service account

Azure

Client ID, tenant ID, client secret, client certificate

Git Repository

HTTP/SSH for remote state and modules

**Automatic credential injection**

The Terraform step automatically inherits cloud provider credentials from connectors configured in your IaCM workspace. You do not need to manually pass AWS keys or GCP service accounts; they are injected as environment variables at runtime.

### ExamplesDirect link to heading(examples)
* * *

## OpenTofu stepDirect link to heading(opentofu-step)

**Template:** `openTofuStep@1.0.0` · Module: IaCM

Execute OpenTofu commands within your pipeline. OpenTofu is the open-source fork of Terraform and is fully compatible with Terraform configurations.

The OpenTofu step mirrors the Terraform step interface: same supported commands, same inputs, same cloud provider authentication. It uses a different plugin image optimized for OpenTofu.

**Migrating between Terraform and OpenTofu**

OpenTofu and Terraform steps share the same interface. Migrating between them requires only changing the step template reference, no changes to inputs or configuration.
* * *

## TFLint stepDirect link to heading(tflint-step)

**Template:** `tfLintStep@1.0.0` · Module: IaCM

Run TFLint to lint Terraform configurations for potential errors, best practice violations, and deprecated syntax. Best used before plan and apply steps to catch issues early.
* * *

## Tofu module test stepDirect link to heading(tofu-module-test-step)

**Template:** `tofuModuleTestStep@1.0.0` · Module: IaCM

Test OpenTofu modules to verify they produce expected outputs and behavior.
* * *

## Complete IaCM pipeline exampleDirect link to heading(complete-iacm-pipeline-example)

A typical IaCM pipeline follows the pattern: **Lint → Plan → Approve → Apply**. Use the TFLint step first, then Terraform/OpenTofu plan, add an approval gate, and finally apply.

## Next stepsDirect link to heading(next-steps)
- Go to [Step library](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/steps.md) to browse the other step categories.
- Go to [Step YAML reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) to review the common step properties.

Last updated 5 days ago

Was this helpful?
terraform-plan.yaml

```
steps:
 - name: Terraform Plan
  uses: terraformStep@1.0.0
  with:
   command: plan
   target:
    - aws_instance.web
```
terraform-apply.yaml

```
steps:
 - name: Terraform Apply
  uses: terraformStep@1.0.0
  with:
   command: apply
```
terraform-import.yaml

```
steps:
 - name: Import Resources
  uses: terraformStep@1.0.0
  with:
   command: import
   import:
    - id: i-1234567890abcdef0
     address: aws_instance.web
```
terraform-drift.yaml

```
steps:
 - name: Detect Drift
  uses: terraformStep@1.0.0
  with:
   command: detect-drift
```
opentofu-plan-apply.yaml

```
steps:
 - name: OpenTofu Plan
  uses: openTofuStep@1.0.0
  with:
   command: plan
 - name: OpenTofu Apply
  uses: openTofuStep@1.0.0
  with:
   command: apply
```
tflint.yaml

```
steps:
 - name: Lint Terraform
  uses: tfLintStep@1.0.0
```
tofu-module-test.yaml

```
steps:
 - name: Test Module
  uses: tofuModuleTestStep@1.0.0
```
iacm-pipeline.yaml

```
pipeline:
 stages:
  - name: Infrastructure
   spec:
    steps:
     - name: Lint
      uses: tfLintStep@1.0.0
     - name: Plan
      uses: terraformStep@1.0.0
      with:
       command: plan
     - name: Approval
      type: approval
      spec:
       type: harness
       message: "Review Terraform plan before applying"
     - name: Apply
      uses: terraformStep@1.0.0
      with:
       command: apply
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness New Experience provides native IaCM steps for Terraform and OpenTofu, enabling infrastructure provisioning directly within pipelines. These steps support the full lifecycle of infrastructure management, from planning and validation to deployment and teardown.