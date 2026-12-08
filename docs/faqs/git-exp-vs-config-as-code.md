---
title: "git-exp-vs-config-as-code"
path: /faqs/git-exp-vs-config-as-code.md
depth: 1
in_degree: 3
out_degree: 10
images_b64: 0
---
### What is Git Experience in NextGen?Direct link to heading(what-is-git-experience-in-nextgen)
- With the Git Experience, you can store configurations for resources, like pipelines and templates, in one of the following:
 - Git repository
 - Harness database
- You can edit any configuration saved in Git using the Harness UI.
- You can store the following configurations in Git using the Git Experience in NextGen:
 - Pipelines
 - Templates
 - Input sets
 - Services
 - Environments
 - Infrastructure Definitions

In the Git Experience, Git acts as the primary source of truth. As a result, Harness does not keep a record of any resources other than the pipeline name, identifier, and configuration required to retrieve the pipeline from Git. Moreover, Harness does not perform reconciliation or cross-synchronization of resources. Instead, it leverages the native capabilities of Git, such as branching, managing files in different repositories, and prioritizing the state of the file in Git above all other sources.

For more information, go to [Git Experience](../harness-platform/use-harness-platform/git-experience.md).

### What is Configuration as Code in FirstGen?Direct link to heading(what-is-configuration-as-code-in-firstgen)

You can use Configuration as Code to configure pipelines, triggers, workflows, environments, and services and perform nearly all the same actions in YAML as in the Harness UI. With Configuration as Code, you can add and manage all configurations in Git. Harness stores your Git configuration in its database and automatically updates its local copy with any Git changes. Additionally, it receives updates from the UI and updates the database record, then synchronizes the changes with Git.

You cannot choose a non-default branch to test changes for any entity. Also, configurations can only be managed in a central Git repository.

**IMPORTANT**

Configuration as Code is not the same as Git Experience.

### Does the Configuration as Code support matrix include entities supported by Git Experience?Direct link to heading(does-the-configuration-as-code-support-matrix-include-entities-supported-by-git-experience)

Here is the comparison matrix for Harness FirstGen Continuous Deployment vs Harness NextGen Continuous Deployment:

**Feature**

**Configuration as Code**

**Git Experience**

**Service**

Yes

**Service Definition**

**Environment**

**Infrastructure Definition**

**Trigger**

No

**Pipeline**

**Input Set**

N/A

**Workflow**

**Templates**

**Application**

**Infrastructure Provisioner**

### How does the Harness Git Experience compare to other products?Direct link to heading(how-does-the-harness-git-experience-compare-to-other-products)

The nesting and relational constructs of Continuous Deployment entities make them difficult to manage as code. Correlations and changes between the interdependent entities are difficult to process and prone to user error. However, with Harness, you can manage your code and repositories as per your needs.

**Harness**

**Gitlab**

**Git Actions**

**Azure DevOps**

**Jenkins**

**Google Deploy**

**Template**

### What is the difference between Git Experience and Config as Code?Direct link to heading(what-is-the-difference-between-git-experience-and-config-as-code)

In FirstGen, Harness retained a copy of all the changes in its database to read all configurations. This means the changes you made in the UI or Git would first apply to the database before showing up in their respective destinations \(i.e. UI or Git\). These frequent changes caused sync conflicts with the Harness database and Git.

The Git Experience in NextGen is designed to have one source of truth which is Git. Harness only reads Git and pulls the latest or a specific branch. The Git Experience gives more flexibility in branching strategies and testing pipelines, templates, and input sets than the Configuration as Code experience in FirstGen.

### Why did Harness reduce the number of supported entities backed by Git?Direct link to heading(why-did-harness-reduce-the-number-of-supported-entities-backed-by-git)

There were Git sync issues with Configuration as Code while maintaining the correct and stable state of Harness entities like service, environment, infrastructure definitions, workflows, pipelines, and workflows. The Git state was overwritten by Harness' current state which was often not the correct state. Focusing on core platform entities like pipelines, templates, and input sets, the Git Experience provides multi-branch, multi-version support to manage your resources.

For more information, go to:
- [Pipelines](../harness-platform/use-harness-platform/git-experience/manage-a-harness-pipeline-repo-using-git-experience.md)
- [Input Set](../harness-platform/use-harness-platform/git-experience/manage-input-sets-in-simplified-git-experience.md)
- [Services](../harness-platform/use-harness-platform/git-experience/manage-services-using-git-experience.md)

### Why does Harness support the storage of only a few entities in Git?Direct link to heading(why-does-harness-support-the-storage-of-only-a-few-entities-in-git)

You can store the following configurations in Git using the Git Experience:
- Pipelines
- Templates
- Input sets
- Services
- Environment
- Infrastructure Definitions

Implementing pipelines as code is an industry standard. The most recommended practice for Continuous Integration and Continuous Deployment is to manage the pipeline state in Git.

Following are some benefits of implementing pipelines as code:
- Facilitates the sharing of pipeline configurations between different teams.
- Ability to manage configurations in Git and track changes using Git's commit and audit capabilities.
- Ability to test different versions of the pipeline before promoting to the main or stable version.

The above benefits apply to both Continuous Integration and Continuous Deployment. Harness extends these benefits to entities like templates and input sets because they are part of the pipeline. They would benefit from similar capabilities as pipeline as code.

### What is an alternative to managing other entities in Git?Direct link to heading(what-is-an-alternative-to-managing-other-entities-in-git)

Harness recommends leveraging the Harness Terraform Provider or APIs to automate the management of your configurations like services, environments, and infrastructure definitions. Terraform is the industry standard for managing and updating configurations. You can manage your Harness resources as code via corresponding Terraform configuration files through the Terraform Provider. Modules that generate and update services may use a `tfvars` file to pass in the proper and configurable parameters. Harness orchestrates the process to make the change reliably without conflict using pipelines. While the Harness database remains the source of truth, you can vet and publish changes through automation.

You can automate YAML configurations in Git and pass them to API calls for CRUD operations. Using pipelines, you can integrate Harness APIs or build your own onboarding and automation applications \(via a containerized application or serverless functions\).

For more information on Harness Terraform Provider, go to:
- [Terraform Provider Quickstart](../harness-platform/use-harness-platform/automation/terraform-provider/harness-terraform-provider-overview.md)
- [Terraform Provider Automated Onboarding Guide](../harness-platform/use-harness-platform/automation/terraform-provider/automate-harness-onboarding.md)
- [Terraform Provider Scaling Automation Guide](../harness-platform/use-harness-platform/automation/terraform-provider/advanced-terraform-onboarding.md)
- [Terraform Registry for Harness Provider](https://registry.terraform.io/providers/harness/harness/latest/docs)

For more information on Harness APIs, go to:
- [Get started with Harness APIs](../harness-platform/use-harness-platform/automation/api/api-quickstart.md)
- [API Docs](https://apidocs.harness.io/)

### How can I use the Git Experience with Terraform?Direct link to heading(how-can-i-use-the-git-experience-with-terraform)

Harness recommends using the Git Experience to manage pipelines, input sets, and templates. These are the core `Pipeline as Code` constructs Harness offers. You can update and track changes to these entities in Git and view them in the Harness UI. The state of the pipeline must have the proper contractual relationship between the template that it references and the input set when changes are made to one of these entities. Changes to the pipeline or template must be reflected in the input set and the location of other entities.

Harness recommends Terraform Provider for external resources managed separately from the pipeline. Using Terraform, you can manage and audit Harness Continuous Deployment configurations. Additionally, you can automate the definition of service, environment, and infrastructure life cycles via Harness pipelines.

For more information, go to [Terraform Provider Automated Onboarding Guide](../harness-platform/use-harness-platform/automation/terraform-provider/automate-harness-onboarding.md).

| [Previous Harness Delegate FAQs](../faqs/harness-delegate-faqs.md) | [Next Harness Security FAQs](../faqs/harness-security-faqs.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.