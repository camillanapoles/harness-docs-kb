---
title: "Create a Step template"
path: /harness-solutions-factory/use-hsf/template-library/creating-new-template-custom-htl.md
depth: 3
in_degree: 3
out_degree: 14
images_b64: 0
---
# Create a Step template
resource "harness_platform_template" "stp_my_step" {
lifecycle {
create_before_destroy = true
}

identifier = "my_step_template"
name = "My Custom Step"
org_id = local.common_template_vars["ORGANIZATION_ID"]
project_id = local.common_template_vars["PROJECT_ID"]
version = "v1"
is_stable = true

template_yaml = templatefile(
"${path.module}/templates/steps/stp_my_step.yaml",
merge(local.common_template_vars, {
TEMPLATE_IDENTIFIER = "my_step_template"
TEMPLATE_NAME = "My Custom Step"
TEMPLATE_DESC = "A custom step that does X"
TEMPLATE_VERSION = "v1"
TAGS = yamlencode(local.common_tags)
MY_CONNECTOR = var.my_connector_ref
})
)

tags = local.common_tags_tuple
}

# A brief pause lets the step fully register before the stage references it,
# because the Harness API returns immediately and is eventually consistent.
# 5 seconds matches the value used across the library and is sufficient for
# Harness SaaS. On self-hosted or slower environments, increase it to 10 or 15 seconds.
resource "time_sleep" "wait_for_step" {
create_duration = "5s"
destroy_duration = "5s"
depends_on = [harness_platform_template.stp_my_step]
}

# Create a Stage template that uses the step above
resource "harness_platform_template" "sta_my_stage" {
lifecycle {
create_before_destroy = true
}

identifier = "my_stage_template"
name = "My Custom Stage"
org_id = local.common_template_vars["ORGANIZATION_ID"]
project_id = local.common_template_vars["PROJECT_ID"]
version = "v1"
is_stable = true

template_yaml = templatefile(
"${path.module}/templates/stages/sta_my_stage.yaml",
merge(local.common_template_vars, {
TEMPLATE_IDENTIFIER = "my_stage_template"
TEMPLATE_NAME = "My Custom Stage"
TEMPLATE_DESC = "A stage that runs my custom step"
TEMPLATE_VERSION = "v1"
TAGS = yamlencode(local.common_tags)
STEP_TEMPLATE_REF = "${local.tier_handler}${harness_platform_template.stp_my_step.identifier}"
STEP_TEMPLATE_VERSION = harness_platform_template.stp_my_step.version
STAGE_INFRASTRUCTURE = templatefile(
"${path.module}/templates/stages/snippets/infrastructure.yaml",
local.infrastructure_config
)
})
)

tags = local.common_tags_tuple
depends_on = [time_sleep.wait_for_step]
}
```
```
output "step_template" {
description = "The created step template"
value = {
id = harness_platform_template.stp_my_step.id
version = harness_platform_template.stp_my_step.version
}
}

output "stage_template" {
description = "The created stage template"
value = {
id = harness_platform_template.sta_my_stage.id
version = harness_platform_template.sta_my_stage.version
}
}

output "template_organization_info" {
description = "Organization information (if provided)"
value = var.organization_id != null ? { id = data.harness_platform_organization.this[0].id } : null
}
```
```
pipeline.stages.Provision.spec.execution.steps.Provision.steps.apply.output.outputVariables.<output_name>
```
```
# Harness Platform URL
harness_platform_url = "https://app.harness.io/gateway"

# Harness Platform Account ID (Required)
harness_platform_account = # Required

# Organization ID. Leave null for account-level deployment.
organization_id = null

# Project ID. Leave null for org or account-level deployment.
# Note: if you set project_id, you must also set organization_id.
project_id = null

# Tags
tags = {}

# Kubernetes connector. Set to "skipped" to use Harness Cloud.
kubernetes_connector = "skipped"

# Kubernetes namespace
kubernetes_namespace = "default"

# Node selectors
kubernetes_node_selectors = {}

# Image connector override
kubernetes_override_image_connector = "skipped"

# Connector reference for my integration (Required)
my_connector_ref = # Required

# Enable my custom feature
my_feature_enabled = true
```
```typescript
apiVersion: harness.io/v1
kind: Workflow
name: Deploy My Custom Template
identifier: mycustomtemplate
type: harness_factory
owner: group:account/HSF_Admins
metadata:
description: Deploys my custom Harness templates for X use case
tags:
  - solutions-factory
  - harness

spec:
parameters:

# Page 1: Your template's configuration
# The token field MUST be on this first page
  - title: Configure My Template
properties:
token:
title: Harness Token
type: string
ui:widget: password
ui:field: HarnessAuthToken

build_infrastructure_type:
title: Choose your build infrastructure
type: string
default: build_farm
enum: [build_farm, cloud, custom]
enumNames:
      - Central Build Farm
      - Harness Cloud
      - Self-Hosted Kubernetes

infra_defaults:
title: infra_defaults
type: object
ui:widget: hidden
properties:
kubernetes_connector:
type: string
default: account.buildfarm_infrastructure
kubernetes_namespace:
type: string
default: default
kubernetes_override_image_connector:
type: string
default: ""
kubernetes_node_selectors:
type: string
default: ""

dependencies:
build_infrastructure_type:
allOf:
      - if:
properties:
build_infrastructure_type:
const: "custom"
then:
required: [kubernetes_connector, kubernetes_namespace]
properties:
kubernetes_connector:
title: Kubernetes Connector Reference
type: string
pattern: '^account.*$'
kubernetes_namespace:
title: Kubernetes Namespace
type: string
kubernetes_override_image_connector:
title: Override Image Connector Reference
type: string
kubernetes_node_selectors:
title: Node Selectors (key:value JSON)
type: object
additionalProperties:
type: string

# Page 2: Template-specific inputs
  - title: Template Options
properties:
my_connector_ref:
title: Connector Reference
type: string
description: Enter your connector reference. Must exist before execution.
my_feature_enabled:
title: Enable my custom feature?
type: boolean
default: true

# Last page: Solutions Factory connection
# All fields are hidden and populated from account-level variables set during HSF deployment
  - title: Solutions Factory Connection
properties:
solutions_factory_details:
title: Solutions Factory Details
type: object
required:
      - harness_account_url
      - harness_account_id
      - harness_org_id
      - harness_project_id
      - template_library_connector
      - template_library_repo
      - template_library_branch
      - template_library_directory
properties:
harness_account_url:
type: string
default: <+variable.account.solutions_factory_endpoint>
ui:widget: hidden
harness_account_id:
type: string
default: <+account.identifier>
ui:widget: hidden
harness_org_id:
type: string
default: <+variable.account.solutions_factory_org>
ui:widget: hidden
harness_project_id:
type: string
default: <+variable.account.solutions_factory_project>
ui:widget: hidden
template_library_connector:
type: string
default: <+variable.account.custom_template_library_connector>
ui:widget: hidden
template_library_repo:
type: string
default: <+variable.account.custom_template_library_repo>
ui:widget: hidden
template_library_branch:
type: string
default: main
ui:widget: hidden
template_library_directory:
type: string
default: my-new-template # Your directory name from Step 1
ui:widget: hidden
solutions_factory_opts:
type: object
required: [repo_source, workspace_type]
properties:
repo_source:
type: string
default: custom
ui:widget: hidden
workspace_type:
type: string
default: my-new-template # Your directory name from Step 1
ui:widget: hidden
is_ephemeral:
type: string
default: "false"
ui:widget: hidden
requires_approval:
type: string
default: "false"
ui:widget: hidden
use_mini_factory:
type: string
default: "false"
ui:widget: hidden

steps:
  - id: configure_workspace
name: Configure Harness workspace
action: trigger:harness-custom-pipeline
input:
url: ${{ parameters.solutions_factory_details.harness_account_url }}/ng/account/${{ parameters.solutions_factory_details.harness_account_id }}/all/orgs/${{ parameters.solutions_factory_details.harness_org_id }}/projects/${{ parameters.solutions_factory_details.harness_project_id }}/pipelines/Create_and_Manage_IACM_Workspaces/pipeline-studio?storeType=INLINE
inputset:
GIT_REPOSITORY_CONNECTOR: ${{ parameters.solutions_factory_details.template_library_connector }}
GIT_REPOSITORY_NAME: ${{ parameters.solutions_factory_details.template_library_repo }}
GIT_REPOSITORY_BRANCH: ${{ parameters.solutions_factory_details.template_library_branch }}
GIT_REPOSITORY_PATH: ${{ parameters.solutions_factory_details.template_library_directory }}
RESOURCE_NAME: MY_CUSTOM_TEMPLATE
RESOURCE_OWNER: group:account/HSF_Admins
RESOURCE_VARS:
kubernetes_connector: ${{ "skipped" if (parameters.build_infrastructure_type == "cloud") else ( parameters.infra_defaults.kubernetes_connector if (parameters.build_infrastructure_type == "build_farm") else parameters.kubernetes_connector ) }}
kubernetes_namespace: ${{ "default" if (parameters.build_infrastructure_type == "cloud") else ( parameters.infra_defaults.kubernetes_namespace if (parameters.build_infrastructure_type == "build_farm") else parameters.kubernetes_namespace ) }}
kubernetes_node_selectors: ${{ "{}" if (parameters.build_infrastructure_type == "cloud") else ( parameters.kubernetes_node_selectors if parameters.kubernetes_node_selectors else parameters.infra_defaults.kubernetes_node_selectors ) }}
kubernetes_override_image_connector: ${{ "skipped" if (parameters.build_infrastructure_type == "cloud") else ( parameters.kubernetes_override_image_connector if parameters.kubernetes_override_image_connector else parameters.infra_defaults.kubernetes_override_image_connector ) }}
my_connector_ref: ${{ parameters.my_connector_ref }}
my_feature_enabled: ${{ parameters.my_feature_enabled }}
RESOURCE_VARS_SECRETS: {}
RESOURCE_VARS_ENVS: {}
RESOURCE_VARS_ENVS_SECRET: {}
INCLUDE_HARNESS_ENVS: "true"
WORKSPACE_TAGS:
source: ${{ parameters.solutions_factory_opts.repo_source }}
type: ${{ parameters.solutions_factory_opts.workspace_type }}
IS_EPHEMERAL: ${{ parameters.solutions_factory_opts.is_ephemeral }}
REQUIRES_APPROVAL: ${{ parameters.solutions_factory_opts.requires_approval }}
apikey: ${{ parameters.token }}
showOutputVariables: true

output:
links:
   - title: View Deployed Templates
url: ${{ parameters.solutions_factory_details.harness_account_url }}/ng/account/${{ parameters.solutions_factory_details.harness_account_id }}/all/settings/templates?page=0
text:
   - title: Deployment Summary
content: |
Templates deployed successfully.
step_template: ${{ steps.configure_workspace.output['pipeline.stages.Provision.spec.execution.steps.Provision.steps.apply.output.outputVariables.step_template'] }}
stage_template: ${{ steps.configure_workspace.output['pipeline.stages.Provision.spec.execution.steps.Provision.steps.apply.output.outputVariables.stage_template'] }}
```
```
cd my-new-template
cp terraform.tfvars.example terraform.tfvars
```
```
make plan
```
```
make apply
```
```
make cycle
```
```
make teardown
```
```
mise run deploy:dryrun
```
```
mise run deploy
```
```
mise run cycle
```
```
mise run teardown
```
```bash
terraform-docs markdown table --anchor=false .
```
```
terraform-docs tfvars hcl .
```
```
mise run docs
```
```bash
git add my-new-template/
git commit -m "feat: add my-new-template"
git push origin feature/my-new-template
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In this tutorial you will build a new template for the Harness Solutions Factory \(HSF\) Template Library from scratch. You start from the Terraform scaffold, author the Harness YAML templates, test the module locally, and finish with a registered workflow that any user can run from the Harness Internal Developer Portal \(IDP\).
* * *

### What will you learn?Direct link to heading(what-will-you-learn)
- **Scaffold a template:** Generate the standard Terraform directory structure in your Custom Harness Template Library repo.
- **Write the Terraform module:** Define providers, variables, locals, data sources, resources, and outputs using the HSF conventions.
- **Author Harness YAML templates:** Build the pipeline, stage, step, and step group definitions that Terraform renders.
- **Test locally:** Validate, deploy, and tear down your module before it reaches IDP.
- **Register the workflow:** Publish your `catalog_template.yaml` so users can run it from the IDP catalog.
* * *

### Before you beginDirect link to heading(before-you-begin)
- **Custom Harness Template Library repo:** When HSF is deployed into your account, it automatically creates a repository called `custom-harness-template-library` in the **Harness Platform Management** organization. Navigate to **Harness Platform Management** > **Repositories**, then clone `custom-harness-template-library` locally. Go to [Using your own SCM for Custom Harness Template Library](../../../harness-solutions-factory/use-hsf/template-library/setup-custom-htl.md) to use your own SCM provider instead.
- **Harness account access:** You need access to the Harness account where HSF is deployed. Go to [Getting started with Harness Platform](../../../harness-platform/new-to-harness-platform/get-started.md) to create or access an account.
- **Template permissions:** You need **View**, **Create**, and **Edit** for at the scope where you deploy \(account, org, or project\).
- **Pipeline permissions:** You need **View** and **Execute** for on the **Solutions Factory** project, so you can trigger the IACM workspace pipeline.
- **IDP workflow permissions:** You need **View**, **Create / Edit**, and **Execute** for in IDP. Go to [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md) and [Manage roles](../../../harness-platform/use-harness-platform/platform-access-control/add-manage-roles.md) to have an administrator assign a role that includes these permissions.
- **Harness API token:** The IDP workflow submits your token when it triggers the provisioning pipeline. Go to [Manage API keys](../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a token with the permissions listed above.
- **Account-level HSF variables:** The last page of your catalog workflow reads these account variables, which HSF creates during deployment. Navigate to **Account Settings** > **Account Resources** > **Variables** and confirm all five exist with non-empty values: `solutions_factory_endpoint`, `solutions_factory_org`, `solutions_factory_project`, `custom_template_library_connector`, and `custom_template_library_repo`.
 If any of these variables are missing or empty, the hidden fields in your workflow pass empty strings, and the provisioning pipeline fails with no clear error. Verify them before you author `catalog_template.yaml` in Step 10.
- **Local tools:** Terraform or OpenTofu, `git`, and optionally Docker and `mise`. Go to [Developer Environment Setup](../../../harness-solutions-factory/use-hsf/configurations/developer-env-setup.md) to install them, or open the repo in the bundled `.devcontainer/` and select **Reopen in Container** to get every tool preinstalled.
- **Optional,**`mise`**:** `mise` \(mise-en-place\) is a task runner and tool version manager. It reads `.mise.toml` at the repo root and gives you consistent commands across operating systems. Every step below also gives the `make` equivalent, so `mise` is not required. Go to [Local Development Using mise](../../../harness-solutions-factory/use-hsf/configurations/using-mise.md) to set it up, then run `mise tasks` to list the available tasks.
* * *

#### Step 1: Create a branch and scaffoldDirect link to heading(step-1-create-a-branch-and-scaffold)

Always start on a new branch.

Generate the template scaffold, replacing `my-new-template` with your chosen name.

**NAMING RULES**

Use lowercase letters and hyphens only, for example `maven-cicd-k8s` or `delegate-fleet-management`. Be descriptive and concise. Go to [Naming Convention Standards](../../../harness-solutions-factory/troubleshooting-and-resources/best-practices/naming-convention-standards.md) to review the full conventions.

The scaffold creates the following structure:

The `snippets/` subdirectory is not always created by the scaffold. If your stage templates need it, create it manually:

#### Step 2: Set provider versionsDirect link to heading(step-2-set-provider-versions)

Open `terraform.tf`. This file declares which providers your template needs. Copy the standard configuration into it:

**WHY THE TIME PROVIDER?**

The Harness API is eventually consistent, so it sometimes needs a brief pause between resource creates. The `time_sleep` resource used in Step 7 handles this. Include the provider by default even if you are not sure you need it yet.

#### Step 3: Define your variablesDirect link to heading(step-3-define-your-variables)

Open `variables.tf`. Every input to your template goes here. The library uses three standard groups. Copy them in order.

**Group 1: Platform configuration \(always required\)**

**Group 2: Build infrastructure \(include if your template creates CI or STO pipelines\)**

**THE "SKIPPED" CONVENTION**

HSF uses the string `"skipped"` as a "not provided" signal throughout the library. When `kubernetes_connector = "skipped"`, the template automatically switches to Harness Cloud infrastructure. The same pattern appears in the YAML conditionals in Step 6.

**Group 3: Your custom variables**

Add any inputs specific to your template below the standard groups:

#### Step 4: Add computed values in locals.tfDirect link to heading(step-4-add-computed-values-in-localstf)

`locals.tf` holds the logic that turns raw variables into values ready for use in resources. Copy the standard block into the file, then add any custom locals below it.

Use `length(var.kubernetes_node_selectors) > 0` rather than comparing the map to `{}`. Direct map comparison is unreliable for `map(any)` types and can silently evaluate the wrong branch.

#### Step 5: Add data sourcesDirect link to heading(step-5-add-data-sources)

Create a `data.tf` file if your template targets an existing organization or project. These lookups confirm that the organization and project actually exist before Terraform tries to create anything inside them, which turns a confusing `apply` failure into a clear `plan` failure with a helpful error message.

If you provide a `project_id`, you must also provide an `organization_id`. The project data source uses the org to locate the project, so a `project_id` without an `organization_id` causes a Terraform index error at plan time.

#### Step 6: Author the Harness YAML template filesDirect link to heading(step-6-author-the-harness-yaml-template-files)

The files inside `templates/` define the actual Harness resources: pipelines, stages, steps, and step groups. Terraform renders them through the [`templatefile()`](https://developer.hashicorp.com/terraform/language/functions/templatefile) function, so they use interpolation placeholders rather than plain YAML.

Go to [Configuring Stage Infrastructure](../../../harness-solutions-factory/use-hsf/configurations/configuring-stage-infra.md) to review examples of inputs and templates with stage infrastructure details blended in.

To reduce the potential for errors, copy these files from a template that Harness Template Library already provides, then adapt them.

**Naming convention**

Prefix every file based on its type, with an underscore separating the prefix from the name.

Prefix

Type

Example filename

`pipe_`

Pipeline

`pipe_my_pipeline.yaml`

`sta_`

Stage

`sta_my_stage.yaml`

`stp_`

Step

`stp_my_step.yaml`

`stg_`

Step Group

`stg_my_step_group.yaml`

Always use the `.yaml` extension, not `.yml`. Go to [Naming Convention Standards](../../../harness-solutions-factory/troubleshooting-and-resources/best-practices/naming-convention-standards.md) to review the full prefix list and the directory layout used across the factory.

#### Step 7: Create Terraform resources in main.tfDirect link to heading(step-7-create-terraform-resources-in-maintf)

Connect the YAML templates to Terraform resources using `harness_platform_template`.

**SCOPE AND TIER\_HANDLER**

All templates in a single module must live at the same scope: account, org, or project. You cannot mix scopes, for example a step at account level referenced by a stage at project level. `local.tier_handler` injects the correct scope prefix automatically based on the `organization_id` and `project_id` variables you provide.

#### Step 8: Define outputsDirect link to heading(step-8-define-outputs)

Open `outputs.tf`. Always expose the IDs and versions of every template you create. These values are returned to the IDP workflow and shown to the user after deployment.

**How outputs surface in IDP**

The IDP workflow reads Terraform outputs through this path pattern:

Each top-level key in your `outputs.tf` becomes the `<output_name>` at the end of the path. In the example above, `step_template` and `stage_template` are the output names. If you add more outputs, for example `pipeline_template`, reference them in `catalog_template.yaml` using the same path with your new output name substituted at the end. Step 10 shows where these paths are consumed in the workflow `output` block.

#### Step 9: Complete terraform.tfvars.exampleDirect link to heading(step-9-complete-terraformtfvarsexample)

Users copy this file when they configure the template themselves, so every variable must appear here with its description as a comment.

#### Step 10: Create the IDP catalog workflowDirect link to heading(step-10-create-the-idp-catalog-workflow)

This is the most important file, because it defines the form users see in IDP. Open `.harness/catalog_template.yaml` and apply these rules before you write anything.

**Rule 1:**`token`**must be on the first page.** The `ui:field: HarnessAuthToken` field type is a built-in plugin that ships with HSF and auto-populates the user's token. If it renders as a plain text box, confirm the Harness IDP backend plugin is enabled in your account.

**Rule 2:**`Solutions Factory Connection`**must be the last page, with all fields hidden.** Users never see this page. Every field is populated from the account-level variables you verified in . If those variables are missing, the fields silently pass empty strings and the pipeline fails.

**Rule 3: Set**`template_library_directory`**and**`workspace_type`**to your directory name.** These two fields tell HSF which folder in your repo to run Terraform from. They must match the directory name you chose in Step 1.

**About**`infra_defaults`**:** The hidden default `account.buildfarm_infrastructure` is a Kubernetes connector created by the Central Build Farm Setup factory. If you have not run that factory, the **Central Build Farm** option in the form does not work, but **Harness Cloud** and **Self-Hosted Kubernetes** still function correctly. Go to [Central Build Farm Workflow](../../../harness-solutions-factory/use-hsf/workflows/central-build-farm-workflow.md) to deploy it.

**About**`RESOURCE_NAME`**:** This is the unique identifier for the IACM workspace that runs your Terraform. Two deployments with the same `RESOURCE_NAME` share, and potentially overwrite, the same workspace state. Use a descriptive constant that is unique to this template. If your template needs to be deployed multiple times independently, make this a user-provided input.

**About**`RESOURCE_OWNER`**:** `HSF_Admins` is a user group created automatically during HSF deployment, so you do not need to create it manually. Reference it consistently as `group:account/HSF_Admins`.

#### Step 11: Test locallyDirect link to heading(step-11-test-locally)

Test your Terraform module directly before you touch IDP. This confirms the Terraform code is correct without merging or registering anything.

`make apply` and `mise run deploy` create real resources in the Harness account named in your `terraform.tfvars`. Run the plan first, and use a non-production account if one is available.

Create your local configuration file:

Edit `terraform.tfvars` with real values from your account, then run the following sequence.
1. Run a plan to confirm no resources are created yet:
2. Apply, then confirm your templates appear under **Account Settings** > **Templates**:
3. Check idempotency. The `cycle` target runs `init`, `destroy`, `apply`, and `plan`, and the final plan must propose no changes:
4. Tear down when you are finished. The `teardown` target runs `destroy` and `testing_cleanup`:

Go to [Local Testing Using Make](../../../harness-solutions-factory/use-hsf/configurations/local-testing-using-make.md) to review every available target.
1. Run a dry run to confirm no resources are created yet:
2. Deploy, then confirm your templates appear under **Account Settings** > **Templates**:
3. Check idempotency. Run the cycle task and confirm the final plan proposes no changes:
4. Tear down when you are finished:

Run `mise tasks` to confirm these task names exist in your copy of the repo.

#### Step 12: Generate the README and commitDirect link to heading(step-12-generate-the-readme-and-commit)

Generate the resources, inputs, and outputs tables for your README.

Install [terraform-docs](https://terraform-docs.io/user-guide/installation/), then run the following from your template directory:

To bootstrap `terraform.tfvars.example` from your variables, run:

Commit everything and push:

Open a pull request against `main`. Once it is merged, continue to Step 13.

#### Step 13: Register the IDP workflowDirect link to heading(step-13-register-the-idp-workflow)

After your changes are merged to `main`, register the workflow by running the **Register Custom IDP Templates** pipeline in the **Solutions Factory** project.
1. In Harness, navigate to **Harness Platform Management** > **Solutions Factory** > **Pipelines**.
2. Find **Register Custom IDP Templates**, then click **Run**.
3. When the pipeline succeeds, navigate to **Internal Developer Portal** > **Workflows** and confirm your workflow appears with the `name` you set in `catalog_template.yaml`.
4. Run your workflow. A successful execution creates an IACM workspace named after your `RESOURCE_NAME`, applies your Terraform, and returns the output values in the **Deployment Summary** block. Confirm your new templates are listed under **Account Settings** > **Templates**.

**RE-REGISTERING AFTER CHANGES**

Any time you update `catalog_template.yaml` and merge to `main`, run the **Register Custom IDP Templates** pipeline again. It handles re-registration automatically.
* * *

### Next stepsDirect link to heading(next-steps)

You have built, tested, and registered a custom template that any user in your account can deploy from the IDP catalog. Extend it by adding stage infrastructure options, or use the same pattern to build additional templates in your library.
- [Configuring Stage Infrastructure](../../../harness-solutions-factory/use-hsf/configurations/configuring-stage-infra.md): Blend build infrastructure details into your stage templates.
- [How to customize an existing template using Custom Harness Template Library](../../../harness-solutions-factory/use-hsf/template-library/customizing-using-custom-htl.md): Modify a template Harness already ships instead of starting from scratch.
- [Create new Terraform templates](../../../harness-solutions-factory/use-hsf/template-library/new-terraform-templates.md): Review the scaffold file reference in more detail.
- [Execute a workflow](../../../harness-solutions-factory/use-hsf/workflows/execute-a-workflow.md): Run your registered workflow and interpret its output.

| [Previous How to Customize an Existing Template Using Custom Harness Template Library](../../../harness-solutions-factory/use-hsf/template-library/customizing-using-custom-htl.md) | [Next Create New Terraform Templates](../../../harness-solutions-factory/use-hsf/template-library/new-terraform-templates.md) |

Last updated 2 months ago

Was this helpful?
```bash
git checkout -b feature/my-new-template
```
```
make generate type=terraform name=my-new-template
```
```
mise run template my-new-template
```
```
my-new-template/
├── .harness/
│ ├── catalog_template.yaml # The IDP form users see
│ ├── pipe_hsf_hub.yaml
│ ├── rb_hsf_hub.yaml
│ └── rg_hsf_hub.yaml
├── templates/
│ ├── pipelines/
│ ├── stages/
│ │ └── snippets/
│ ├── steps/
│ └── step_groups/
├── main.tf
├── locals.tf
├── variables.tf
├── outputs.tf
├── providers.tf
├── terraform.tf
├── terraform.tfvars.example
├── Makefile
└── README.md
```
```bash
mkdir -p my-new-template/templates/stages/snippets
```
```
terraform {
required_providers {
harness = {
source = "harness/harness"
version = ">= 0.31"
}
time = {
source = "hashicorp/time"
version = "~> 0.9.1"
}
}
}
```
```
variable "harness_platform_url" {
type = string
description = "Harness Platform URL. Defaults to Harness SaaS."
default = "https://app.harness.io/gateway"
}

variable "harness_platform_account" {
type = string
description = "Harness Platform Account ID (Required)."
}

variable "organization_id" {
type = string
description = "Optional: Existing Organization ID. Must exist before execution."
default = null
}

variable "project_id" {
type = string
description = "Optional: Existing Project ID. Must exist before execution."
default = null
}

variable "tags" {
type = map(any)
description = "Optional: Tags to associate with Harness resources."
default = {}
}
```
```csharp
variable "kubernetes_connector" {
type = string
description = "Kubernetes connector. Set to 'skipped' for Harness Cloud."
default = "skipped"
}

variable "kubernetes_namespace" {
type = string
description = "Optional: Kubernetes namespace for pipeline execution."
default = "default"
}

variable "kubernetes_node_selectors" {
type = map(any)
description = "Optional: Kubernetes node selectors."
default = {}
}

variable "kubernetes_override_image_connector" {
type = string
description = "Optional: Container registry connector override."
default = "skipped"
}
```
```
variable "my_connector_ref" {
type = string
description = "Required: Connector reference. Must exist before execution."
}

variable "my_feature_enabled" {
type = bool
description = "Optional: Enable my custom feature."
default = true
}
```
```
locals {
required_tags = {
created_by = "Terraform"
harnessSolutionsFactory = "true"
managedResource = "true"
}

common_tags = merge(var.tags, local.required_tags)
common_tags_tuple = [for k, v in local.common_tags : "${k}:${v}"]

# Determines the scope prefix used when one template references another.
# Account-level templates are referenced as "account.<id>"
# Org-level templates are referenced as "org.<id>"
# Project-level templates are referenced with no prefix
tier_handler = (
var.project_id != null ? "" :
var.organization_id != null ? "org." : "account."
)

common_template_vars = {
ORGANIZATION_ID = var.organization_id != null ? data.harness_platform_organization.this[0].id : null
PROJECT_ID = var.project_id != null ? data.harness_platform_project.this[0].id : null
}

infrastructure_config = {
KUBERNETES_CONNECTOR = var.kubernetes_connector
KUBERNETES_NAMESPACE = var.kubernetes_namespace
KUBERNETES_NODESELECTORS = length(var.kubernetes_node_selectors) > 0 ? yamlencode(var.kubernetes_node_selectors) : "skipped"
KUBERNETES_IMAGE_CONNECTOR = var.kubernetes_override_image_connector
}
}
```
```
data "harness_platform_organization" "this" {
count = var.organization_id == null ? 0 : 1
identifier = var.organization_id
}

data "harness_platform_project" "this" {
count = var.project_id == null ? 0 : 1
identifier = var.project_id
org_id = data.harness_platform_organization.this[0].id

lifecycle {
precondition {
condition = var.project_id == null || var.organization_id != null
error_message = "organization_id must be set when project_id is provided."
}
}
}
```
```