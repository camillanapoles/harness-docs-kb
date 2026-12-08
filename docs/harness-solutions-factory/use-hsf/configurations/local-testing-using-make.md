---
title: "local-testing-using-make"
path: /harness-solutions-factory/use-hsf/configurations/local-testing-using-make.md
depth: 3
in_degree: 5
out_degree: 2
images_b64: 0
---
### PrerequisitesDirect link to heading(prerequisites)

This document assumes that your local development environment has followed the steps outline in the [Developer Environment Setup](../../../harness-solutions-factory/use-hsf/configurations/developer-env-setup.md) guide. Please review those requirements to ensure that you have all the tools necessary to proceed.

### CommandsDirect link to heading(commands)

*Note: a local list of available target commands can be printed by running the command*`make help`

#### TERRAFORM CONTROLSDirect link to heading(terraform-controls)

Command

Description

Notes

init \[migrate\]

executes Terraform/Tofu `init`

If the command includes `migrate`, then any local `backed.tf` will be removed and a `-migrate-state` will be performed.

plan

Executes a Terraform/Tofu `plan`

plan\_output

Executes a Terraform/Tofu `plan` includes generating a tfplan file in the local directory

plan\_show

Executes a Terraform/Tofu `show` on a previously generated terraform.tfplan file and stores the file in human-readable format as terraform.tfplan.out

apply

Automatically runs a Terraform/Tofu `apply`

destroy

Automatically runs a Terraform/Tofu `destroy`

refresh

Refreshes the statefile

output \[RESOURCE\]

Display the Terraform/Tofu outputs

To return a single output, pass `RESOURCE=<terraform-output-name>`

fmt

Formats the Terraform files in the current directory

fmt\_all

Formats all Terraform files in the entire repository

testing\_cleanup

Removes the local `.terraform` and `.terraform.lock.hcl` files.

debug

Loads the current directory into the container to allow running commands locally

help

Prints all of the local targets

#### TERRAFORM Test SuitesDirect link to heading(terraform-test-suites)

cycle

Idempotency Check

Runs the commands - init, destroy, apply, and plan

teardown

Full Suite Cleanup

Runs the commands - destroy and testing\_cleanup

deploy \[dryrun\]

Applies the Terraform template

Runs the commands - init, plan, and apply. Note: If the argument `dryrun` is passed then the `apply` step is skipped.

all

End-to-end testing

Runs the commands - init, fmt, plan, apply, destroy, testing\_cleanup

version\_tests \[type\]

Runs an entire suite of executions for a template based on the chose type

Supported types: terraform or tofu - e.g `type=tofu`

full\_suite

Cycles a full End-to-end testing for all versions listed

Reads all versions in the .terraform\_verions and .tofu\_versions files.

#### SCAFFOLD CONTROLSDirect link to heading(scaffold-controls)

generate type=terraform \[name\]

Generate a new directory using a template type

The argument `name=<new-template-name>` needs to be passed along with this command

| [Previous Developer Environment Setup](../../../harness-solutions-factory/use-hsf/configurations/developer-env-setup.md) | [Next Local Development Using mise](../../../harness-solutions-factory/use-hsf/configurations/using-mise.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This document details the available Makefile commands. The goal is to simplify the various commands to rapid testing and prototyping.