---
title: "environment-groups"
path: /continuous-delivery/new-experience/deployment-entities/environment/environment-groups.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
## Create an environment groupDirect link to heading(create-an-environment-group)

In the Harness application, expand **Deployments** in the left navigation, select **Environments**, then select the **Environment Groups** tab. To create a group, select **\+ Create environment group** and complete the following steps.
1. Enter a **Name** for the environment group, or select the name Harness suggests.
2. Optionally, add **Metadata**, such as a description and tags.
3. Under **Environments**, add the environments you want in the group. You can select existing environments scoped at the project, organization, or account level, or create a new environment inline.
4. Optionally, turn on **Deploy environments in parallel** to deploy to every environment in the group at the same time instead of one after another.
5. Select **Create**.
* * *

## Use an environment group in a pipelineDirect link to heading(use-an-environment-group-in-a-pipeline)

When you configure the environments for a pipeline stage, Harness asks you to choose between **Environment** and **Environment group**. **Environment** deploys to one or more environments you select individually. **Environment group** deploys to every environment in a group you select.

For example, if an environment group contains ten environments, selecting that group deploys the service to all ten.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Environment](../../../../continuous-delivery/new-experience/deployment-entities/environment.md) to review the environment entity and how to create individual environments.
- Go to [Infrastructure definitions](../../../../continuous-delivery/new-experience/deployment-entities/environment/infrastructure-definitions.md) to create and manage the infrastructure definitions within an environment.

| [Previous Environment](../../../../continuous-delivery/new-experience/deployment-entities/environment.md) | [Next Infrastructure definitions](../../../../continuous-delivery/new-experience/deployment-entities/environment/infrastructure-definitions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An environment group is a set of environments that a pipeline stage targets together. Instead of selecting environments one by one, you select the group, and Harness deploys the service to every environment in it.