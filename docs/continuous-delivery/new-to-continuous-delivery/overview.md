---
title: "overview"
path: /continuous-delivery/new-to-continuous-delivery/overview.md
depth: 2
in_degree: 8
out_degree: 22
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How works and why teams adopt it.
- Why is needed in modern software delivery.
- What , including deployment automation, verification, GitOps, and enterprise features.
- The that form the building blocks of a Harness CD pipeline, including services, environments, connectors, and delegates.

## What is Continuous Delivery?Direct link to heading(what-is-continuous-delivery)

Continuous Delivery \(CD\) is a software development practice where code changes are automatically prepared for release to production. It extends Continuous Integration by deploying all code changes to a testing or staging environment after the build stage. When properly implemented, teams can deploy applications at any time with confidence.

At its core, CD automates the entire deployment process, enabling teams to release applications quickly, securely, and reliably. This automation spans from testing your code to pushing it through various environments, orchestrating complex multi-service deployments, and providing the safety net of quick rollbacks if something goes wrong. Throughout this process, you get complete visibility into deployment metrics and performance, allowing you to continuously improve your delivery pipeline.

## Why is Continuous Delivery needed?Direct link to heading(why-is-continuous-delivery-needed)

Modern software development demands speed, reliability, and quality, often all at the same time. Continuous Delivery addresses these challenges by fundamentally changing how teams think about releasing software.

The most immediate benefit is **speed to market**. Instead of waiting weeks or months for deployment windows, teams can deploy multiple times per day, responding to market demands and user feedback while opportunities are still fresh. This acceleration comes with **reduced risk** through a counterintuitive approach: deploying more frequently, but in smaller increments. When changes are small, they are easier to troubleshoot. Automated testing catches issues before production, and quick rollback capabilities minimize impact when problems do slip through.

**Quality improvements** compound over time through consistent, repeatable processes. Every change goes through the same automated validation, creating continuous feedback loops that help teams learn and improve. Automation also eliminates human error, eliminating missed steps during late-night deployments. Beyond the technical benefits, CD **transforms team collaboration** by breaking down silos between development and operations, creating shared responsibility and clear visibility into the deployment pipeline.

Finally, the **cost efficiency** often surprises organizations. While there is an upfront investment in automation, returns come quickly through reduced manual effort, fewer production incidents, and optimized resource utilization.

## What Harness CD offersDirect link to heading(what-harness-cd-offers)

Harness CD is a cloud-native software delivery platform designed to simplify and accelerate continuous delivery for modern applications. Whether you are deploying microservices to Kubernetes, serverless functions to the cloud, or traditional applications to VMs, Harness provides a unified platform that handles the complexity for you.

The platform's **intelligent deployment automation** stands out with its versatility. You can deploy to virtually any platform, including Kubernetes, serverless environments, VMs, or cloud services, using pre-built integrations. Harness supports multiple deployment strategies, including rolling updates, canary deployments, blue-green deployments, and even custom strategies you define yourself. With reusable deployment templates, teams can standardize their processes while still maintaining flexibility where needed.

What really sets Harness apart is its **built-in verification and governance**. The Continuous Verification \(CV\) feature uses machine learning to analyze data from your APM and logging tools, automatically detecting anomalies in your deployments. When something looks wrong, Harness can intelligently roll back your deployment before users are impacted. Beyond verification, you get OPA-based policy enforcement for governance and compliance, plus integrated approval workflows that work with tools like Jira and ServiceNow.

For teams embracing **GitOps**, Harness provides declarative deployments that treat Git as the single source of truth. ApplicationSets let you deploy to multiple clusters and environments simultaneously, while drift detection helps you identify and remediate when your actual state diverges from what is defined in Git. Pull request pipelines let you preview and validate changes before they are merged.

The **enterprise-grade features** ensure Harness scales with your organization. Fine-grained RBAC and SSO integration give you control over who can do what. Secrets management integrates with popular tools like HashiCorp Vault, AWS Secrets Manager, and Azure Key Vault. Complete audit trails provide visibility into all changes and deployments, and multi-tenancy support lets you organize everything across accounts, organizations, and projects.

Finally, the **observability and insights** capabilities help you understand and improve your deployments over time. Real-time deployment dashboards give you instant visibility, while DORA metrics help you track key performance indicators like deployment frequency, lead time, and failure rates. You can build custom dashboards for your specific needs and integrate notifications with Slack, MS Teams, email, and other tools your team already uses.

All of this works with major cloud providers, artifact repositories, monitoring tools, and deployment platforms, providing a unified platform for all your deployment needs.

## Key conceptsDirect link to heading(key-concepts)

Now that you understand what Continuous Delivery is and what Harness offers, the following sections explore the core concepts that underpin the Harness CD platform. These concepts define the building blocks you use to create and manage your deployment pipelines.

The following table shows how Harness CD concepts align with generic continuous delivery workflow components:

Generic CD workflow concept

Harness CD concept

What you deploy

Service and Service Definition

Where you deploy it

Environment and Infrastructure Definition

How you deploy it

Steps and Failure Strategy

When you deploy it

Triggers

Who approves the deployment

Approval Steps and Stages

For general Harness concepts, go to [Harness Platform key concepts](/docs/platform/new-to-harness-platform/overview).

The following sections describe each of these concepts in detail.

### DeploymentsDirect link to heading(deployments)

Deployments make developed artifacts available for use in test or production. They release applications for access by users or systems, and can be manual or automated. In Harness pipelines, deployments are modeled using services, environments, and execution steps.

Go to [Deployment concepts and strategies](../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-concepts.md) to review deployment concepts, and go to [Deploy services on different platforms](../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms.md) to see supported platforms.

**BEST PRACTICE**

Each deployment stage should only have one deployment step. Deploying more than once per stage could cause unexpected behavior.

### ServiceDirect link to heading(service)

A Harness Service is a logical construct that represents your microservices and other workloads. Each Service can be deployed, monitored, or changed independently.

Services represent what you are deploying. They contain a **Service Definition** that defines your deployment artifacts, manifests or specifications, configuration files, and service-specific variables. You can create services at an account, organization, or project level, and reuse them across multiple pipelines.

**PREREQUISITES**

Before you start deploying with Harness CD, ensure your artifacts are ready and available in a container registry \(Docker Hub, ECR, GCR, etc.\) or an artifact repository \(Artifactory, Nexus, S3, etc.\). Harness CD focuses on deployment: it pulls pre-built artifacts and deploys them to your infrastructure. If you need to build artifacts, consider using [Harness CI](/docs/continuous-integration/) or integrating with your existing CI tool.

When a Service is added to a stage in a Pipeline, you define its Service Definition. Service Definitions represent the real artifacts, manifests, and variables of a Service. They are the actual files and variable values. You can also propagate and override a Service in subsequent stages by selecting its name in that stage's Service settings.

**Key features of services:**
- Create services inside or outside pipelines
- Clone services across different scopes \(project, organization, account\)
- Store services inline in Harness or remotely in Git repositories
- Use runtime inputs and expressions for dynamic configuration
- Apply RBAC to control who can deploy specific services

Define one Harness Service for every microservice that you want to deploy. Do not overload a single Harness Service with multiple deployments.

Go to [Services overview](../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/services-overview.md) for detailed information about services.

For example, go to:
- [Kubernetes Services](../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-services.md)
- [Propagate and Override CD Services](../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/propagate-and-override-cd-services.md)

**Service Instance**

A logical service, when deployed on the infrastructure of choice, exists as service instances. For example, a Kubernetes service, when deployed with a replica count of 3, creates 3 service instances. Hence, the **Service Instance** term in Harness represents the number of instances of a service running at any given moment \(pods in the case of Kubernetes, hosts in the case of SSH-based deployments, etc.\).

Harness periodically tracks the count of running Service Instances every 10 minutes and stores it in the Harness database.

Harness uses a Service-based license model to charge Harness customers using its Continuous Delivery module.

Go to [Service-based Licensing and Usage for CD](../../continuous-delivery/troubleshooting-and-resources/resources/service-licensing-for-cd.md) for more information.

### EnvironmentDirect link to heading(environment)

Environments represent your deployment targets logically \(QA, Production, and so on\). They define where you are deploying your applications. You can add the same Environment to as many Stages as you need.

Each environment contains one or more **Infrastructure Definitions** that list your target clusters, hosts, namespaces, and other infrastructure details. You can create environments at an account, organization, or project level, and configure them with environment-specific settings.

**Key features of environments:**
- **Configuration**: Set default variables, manifests, specifications, and config files for the environment
- **Service Overrides**: Override specific service settings when deploying to this environment
- **Infrastructure Definitions**: Define the actual physical infrastructure \(clusters, hosts, namespaces\)
- **GitOps Clusters**: Integrate GitOps clusters as deployment targets
- **Environment Groups**: Group multiple environments for easier RBAC management

**Infrastructure Definition**

Infrastructure Definitions represent an Environment's infrastructure in physical terms. They are the actual target clusters, hosts, etc. An environment can have multiple infrastructure definitions, allowing you to deploy the same service to different infrastructure targets within the same environment.

You can also attach tags to infrastructure definitions to categorize them and use these tags in expressions throughout your pipeline for conditional logic.

Go to [Environments overview](../../continuous-delivery/use-continuous-delivery/cd-building-blocks/environments/environment-overview.md) for detailed information about environments.

For an example, see [Kubernetes Infrastructure](../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/define-your-kubernetes-target-infrastructure.md).

### PipelineDirect link to heading(pipeline)

A CD Pipeline is a series of Stages, each deploying a Service to an Environment. It can perform many additional CD operations, including, but not limited to:
- Propagating Services and their definitions across Stages.
- Approvals using integrations like Jira and ServiceNow.
- Synchronizing stage deployments using barriers.
- Notifications.
- and many other operations.

**Stage**

A CD Stage is a subset of a Pipeline that contains the logic for a major segment of the deployment process. Stages are based on the milestones in your release process, such as dev, QA, and prod releases, as well as approvals.

Go to the following platform docs to configure stages:
- [Add a Stage](/docs/platform/pipelines/add-a-stage)
- [Add a Stage Template Quickstart](/docs/platform/templates/add-a-stage-template)
- [Stage and Step Conditional Execution Settings](/docs/platform/pipelines/step-skip-condition-settings)

**Step**

Steps in a Harness CD stage perform deployment operations. These operations include applying a manifest, requesting approval, and rolling back. Harness adds the steps required by your selected deployment strategy. You can add steps for other operations, run steps in parallel, and apply execution conditions and failure strategies.
- [Create a Kubernetes Rolling Deployment](../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-executions/create-a-kubernetes-rolling-deployment.md)
- [Create a Kubernetes Canary Deployment](../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-executions/create-a-kubernetes-canary-deployment.md)
- [Create a Kubernetes Blue Green Deployment](../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-executions/create-a-kubernetes-blue-green-deployment.md)
- [Shell Script step](../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md)
- [HTTP step](../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/http-step.md)

### ConnectorsDirect link to heading(connectors)

Connectors contain the information necessary to integrate and work with third-party tools such as Git providers, artifact repos, and target infrastructure.

Harness uses Connectors at Pipeline runtime to authenticate and perform operations with a third-party tool.

These connections are always done through a for deployment operations.

For example, a GitHub Connector authenticates with a GitHub account and repo and fetches files as part of a deploy Stage.
- [Add a Kubernetes Cluster Connector](/docs/platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector)
- [Docker Connector Settings Reference](/docs/platform/connectors/cloud-providers/ref-cloud-providers/docker-registry-connector-settings-reference)
- [Git Connector Settings Reference](/docs/platform/connectors/code-repositories/ref-source-repo-provider/git-connector-settings-reference)

**Permissions**

The third-party credentials used in Harness connectors require different permissions depending on your deployment type \(Kubernetes, ECS, Serverless, etc\) and the tasks your pipelines will perform in those platforms.

For example, if your Pipeline deploys a Docker image to a Kubernetes cluster, you will need a Connector that can pull the images and any related manifests from their repositories. Also, you will need another Connector to push the image to the target cluster and create any objects you need \(Secrets, Deployments, etc.\).

**Secrets**

Harness offers built-in secret management for the encrypted storage of sensitive information. Secrets are decrypted as needed, and only the private-network-connected Harness Delegate has access to the key management system. You can also integrate your own secret management solution. Go to [Secrets Management](/docs/platform/secrets/secrets-management/harness-secret-manager-overview) to learn more about secrets in Harness.

Do not store secrets in plain text, objects, or any other Harness construct other than a secret or secret manager. Doing so could leave you vulnerable to security risks.

### DelegatesDirect link to heading(delegates)

The Harness Delegate is a software service you install in your environment that connects to the Harness Manager and performs tasks using your container orchestration platforms, artifact repositories, monitoring systems, etc.

For deployment operations, a Harness Delegate will always be used.

For more information about Delegates, go to:
- [Delegate overview](/docs/platform/delegates/delegate-concepts/delegate-overview)
- [Install a delegate](/docs/platform/delegates/install-delegates/overview)
- [Delegate types](/docs/platform/delegates/delegate-concepts/delegate-overview#delegate-types)

**Credentials and permissions**

The Delegate uses the credentials set up in the Connectors used by the Pipeline to perform deployment tasks.

The Delegate also needs permissions in the target environment to execute deployment tasks. These permissions are granted in the Delegate config file or the environment account you use when installing the Delegate.

### VariablesDirect link to heading(variables)

Pipeline and Stage variables are custom variables you can add and reference in your Pipeline and Stage. They are available across the Pipeline. You can propagate and override their values in later stages.

Go to [Built-in Harness Variables Reference](/docs/platform/variables-and-expressions/harness-variables) for more information.

### TriggersDirect link to heading(triggers)

You can run your Pipelines manually or use triggers to initiate their execution.

You can trigger a Pipeline based on Git events, manifest changes, schedules, new artifacts, etc.
- [Trigger Pipelines on a New Artifact](/docs/platform/triggers/trigger-on-a-new-artifact)
- [Trigger Pipelines on New Helm Chart](/docs/platform/triggers/trigger-pipelines-on-new-helm-chart)
- [Trigger Pipelines using Git Events](/docs/platform/triggers/triggering-pipelines)

### Advanced settingsDirect link to heading(advanced-settings)

Pipelines, Stages, and steps have advanced settings to control the flow of operations.

**Input sets and overlays**

Harness input sets are collections of runtime inputs for a pipeline provided before execution.

Overlays are groups of input sets. Overlays enable you to provide several input sets when executing a pipeline.

With input sets and overlays, you can create a single pipeline template that works across multiple scenarios. Each scenario can be defined in an input set or overlay and selected at runtime.

Go to [Input sets and overlays](/docs/platform/pipelines/input-sets) for more information.

**Conditional executions**

You can set conditions on when you run Stages and steps. For example, `Execute This Stage Only if Prior Pipeline or Stage Failed`.

The stage Conditional Execution applies to all steps that do not have their own Conditional Execution. A step's Conditional Execution overrides its stage's Conditional Execution.

Go to [Define conditional executions for stages and steps](/docs/platform/pipelines/step-skip-condition-settings) for more information.

**Failure strategies**

A failure strategy defines how your Stages and steps handle different failure conditions.

The failure strategy contains error conditions that must be met for the strategy to apply, and actions to take when those conditions occur.

Failure strategies are a critical component of pipeline design that determine what fails at a step or stage and what to do when a failure occurs.

Go to [Step and Stage Failure Strategy References](/docs/platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps) for more information.

### GitOpsDirect link to heading(gitops)

GitOps is an approach to managing and automating the deployment and management of infrastructure and applications using Git. The desired state of the apps and infrastructure is stored in a Git repo as code. Harness automation tools monitor the Git repo for changes and synchronize the actual state with the desired state.

Go to [Harness GitOps basics](../../continuous-delivery/use-gitops/get-started/harness-git-ops-basics.md) for more information.

**Why are Deployments and GitOps different?**

In GitOps, changes are managed via Git files and Agents, without requiring pipelines. Deployments refer to executed pipelines in Harness.

This difference is why you see **Deployments** and **GitOps** separated in the Harness UI.

Go to [GitOps vs CD Services](../../continuous-delivery/use-gitops/gitops-entities/service/gitops-vs-cd-service.md) for a detailed comparison of these two approaches, including workflow differences and when to use each model.

## Next stepsDirect link to heading(next-steps)

Now that you understand the basics of Continuous Delivery and Harness CD concepts, you can:
- **Get started**: [CD and GitOps tutorials](../../continuous-delivery/troubleshooting-and-resources/tutorials/cd-gitops-tutorials.md)
- **Learn more**: [CD onboarding guide](../../continuous-delivery/troubleshooting-and-resources/resources/new-user.md)
- **Explore integrations**: [Supported integrations](../../continuous-delivery/new-to-continuous-delivery/cd-integrations.md)
- **Get certified**: [CD certification guide](../../continuous-delivery/troubleshooting-and-resources/resources/onboarding-guide.md)

## FAQsDirect link to heading(faqs)
- [CD and GitOps FAQs](../../continuous-delivery/troubleshooting-and-resources/faqs.md)

| [Previous Continuous Delivery & GitOps Documentation](../../continuous-delivery.md) | [Next Getting Started](../../continuous-delivery/new-to-continuous-delivery/getting-started.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides an overview of Continuous Delivery, its importance in modern software development, and the key concepts you need to know when working with Harness Continuous Delivery.