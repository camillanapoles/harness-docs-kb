---
title: "new-terraform-templates"
path: /harness-solutions-factory/use-hsf/template-library/new-terraform-templates.md
depth: 3
in_degree: 3
out_degree: 4
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

This document assumes that your local development environment has followed the steps outline in the [Developer Environment Setup](../../../harness-solutions-factory/use-hsf/configurations/developer-env-setup.md) guide. Please review those requirements to ensure that you have all the tools necessary to proceed.

### Walk-thruDirect link to heading(walk-thru)

*STOP: Before you proceed, make sure you review the* [*Naming Standards*](../../../harness-solutions-factory/troubleshooting-and-resources/best-practices/naming-convention-standards.md) *guide to ensure your new template will adhere to the project standards*
1. Open this repository in your local IDE tool
2. Open a terminal in this local path to this directory
3. Choose a new name for this template. *Don't forget to review* [*Naming Standards*](../../../harness-solutions-factory/troubleshooting-and-resources/best-practices/naming-convention-standards.md) *guide*
4. Create a new branch for your enhancement using the pattern - `feature/<name-for-template>`
5. Run the command `make generate type=terraform name=<name-for-template>` *Replace*`<name-for-template>`*with the name for the resource*

### Next StepsDirect link to heading(next-steps)

Once you add the new scaffold, it is time to start building the resources. The scaffold adds the following files to the repository:
- **main.tf** - *Should contain core resource declarations and data resources used throughout the template. Additional*`.tf`*files can be added to further organize the resources by grouping them together.*
- **locals.tf** - *Local variable declarations and configurations*
- **outputs.tf** - *All output variables should be declared along with their descriptions*
- **providers.tf** - *Contains the Harness provider configuration block and should include any other provider configuration blocks required*
- **terraform.tf** - *Terraform settings and provider version details*
- **terraform.tfvars.example** - *Example file leveraged by end-users to generate custom*`terraform.tfvars`*files*
- **variables.tf** - *All user-defined variables should be placed within this file*
- **templates \(directory\)** - *Any Terraform*`template_file`*source material - e.g. Yaml template files used to define a pipeline*
- **Makefile** - *Standard Makefile included which can be used to execute standard automation*
- **README.md** - *Fully documented user guide for the new template*

#### READMEDirect link to heading(readme)

To help generate the `resources`, `inputs`, and `outputs` section of the README you can use the [terraform-docs](https://terraform-docs.io/user-guide/installation/) tool to generate this for you: `terraform-docs markdown table --anchor=false .`

#### terraform.tfvars.exampleDirect link to heading(terraformtfvarsexample)

This file should include all the variables from your project, their description, and their defaults, so users can easily use this to bootstrap your template. You can again use [terraform-docs](https://terraform-docs.io/user-guide/installation/) to bootstrap this: `terraform-docs tfvars hcl .`

| [Previous Build Your Own Template](../../../harness-solutions-factory/use-hsf/template-library/creating-new-template-custom-htl.md) | [Next Best Practices](../../../harness-solutions-factory/troubleshooting-and-resources/best-practices.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This document will guide the user through the creation of new Terraform templates to be included in the Harness Template Library. The goal will be to guide the user through adding a new local development branch and base scaffold necessary to build a new Terraform Template.