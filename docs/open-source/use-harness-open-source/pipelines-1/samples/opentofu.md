---
title: "opentofu"
path: /open-source/use-harness-open-source/pipelines-1/samples/opentofu.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
## Plan and apply exampleDirect link to heading(plan-and-apply-example)

This pipeline supports a common workflow where **Push** and **Pull Request** [triggers](../../../../open-source/use-harness-open-source/pipelines-1/triggers.md) have been enabled.

The [init](https://opentofu.org/docs/cli/commands/init/) step always runs.

The [plan](https://opentofu.org/docs/cli/commands/plan/) step always runs.

The [apply](https://opentofu.org/docs/cli/commands/apply/) step uses [conditions](../../../../open-source/use-harness-open-source/pipelines-1/conditions.md) to ensure it only runs on `manual` or `push` events for the `main` branch.

```bash
kind: pipeline
spec:
 stages:
  - type: ci
   spec:
    envs:
     TF_CLI_ARGS: -no-color
    steps:
     - name: init
      type: run
      spec:
       container: ghcr.io/opentofu/opentofu:1.6
       script: |
        tofu init
     - name: plan
      type: run
      spec:
       container: ghcr.io/opentofu/opentofu:1.6
       script: |
        tofu plan
     - name: apply
      type: run
      spec:
       container: ghcr.io/opentofu/opentofu:1.6
       script: |
        tofu apply -auto-approve
      when:
       build.source == "main"
       and
       build.event matches "manual|push"
```
Note that [TF\_CLI\_ARGS](https://opentofu.org/docs/cli/config/environment-variables/#tf_cli_args-and-tf_cli_args_name) is set as .

## AuthenticationDirect link to heading(authentication)

The `plan` and `apply` steps will likely need to authenticate with [providers](https://opentofu.org/docs/language/providers/) and the [backend](https://opentofu.org/docs/language/settings/backends/configuration/) defined in your configuration.

Add any sensitive values as [secrets](../../../../open-source/use-harness-open-source/pipelines-1/secrets.md) and reference them in required steps.

For example, these steps set `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` , which are required by the [AWS](https://github.com/opentofu/terraform-provider-aws/) provider and the [s3 backend](https://opentofu.org/docs/language/settings/backends/s3/).

## Check formattingDirect link to heading(check-formatting)

Optionally add an initial step to run [fmt](https://opentofu.org/docs/cli/commands/fmt/).

If your configuration does not follow OpenTofu's [style conventions](https://opentofu.org/docs/language/syntax/style/), the step will fail.

| [Previous Node](../../../../open-source/use-harness-open-source/pipelines-1/samples/node.md) | [Next Perl](../../../../open-source/use-harness-open-source/pipelines-1/samples/perl.md) |

Last updated 7 days ago

Was this helpful?
```bash
     - name: plan
      type: run
      spec:
       container: ghcr.io/opentofu/opentofu:1.6
       envs:
        AWS_ACCESS_KEY_ID: ${{ secrets.get("AWS_ACCESS_KEY_ID") }}
        AWS_SECRET_ACCESS_KEY: ${{ secrets.get("AWS_SECRET_ACCESS_KEY") }}
       script: |
        tofu plan
     - name: apply
      type: run
      spec:
       container: ghcr.io/opentofu/opentofu:1.6
       envs:
        AWS_ACCESS_KEY_ID: ${{ secrets.get("AWS_ACCESS_KEY_ID") }}
        AWS_SECRET_ACCESS_KEY: ${{ secrets.get("AWS_SECRET_ACCESS_KEY") }}
       script: |
        tofu apply -auto-approve
```
```bash
     - name: fmt
      type: run
      spec:
       container: ghcr.io/opentofu/opentofu:1.6
       script: |
        tofu fmt -check -diff
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The [apply](https://opentofu.org/docs/cli/commands/apply/) step uses [conditions](../../../../open-source/use-harness-open-source/pipelines-1/conditions.md) to ensure it only runs on `manual` or `push` [events](../../../../open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md) for the `main` [branch](../../../../open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md).

This guide covers how to use [OpenTofu](https://opentofu.org/) in pipelines.

OpenTofu's [state locking](https://opentofu.org/docs/language/state/locking/) features can help ensure multiple pipeline executions can't write to the [state](https://opentofu.org/docs/language/state/) at once.

Alternatively, you can set to `1`, so your Harness Open Source instance will only execute one pipeline at a time.