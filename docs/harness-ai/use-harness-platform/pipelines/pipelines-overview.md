---
title: "pipelines-overview"
path: /harness-ai/use-harness-platform/pipelines/pipelines-overview.md
depth: 3
in_degree: 2
out_degree: 28
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How pipelines work in Harness and how to
- Understand including stages, steps, and configuration
- How to such as inputs, triggers, variables, and notifications
- How to use like DAG pipelines, chaining, and annotations
* * *

### Before you beginDirect link to heading(before-you-begin)
- **Harness account and project**: You need access to a Harness account and project. If you are new to Harness, go to [Harness Platform overview](../../../harness-ai/new-to-harness-platform/overview.md) to get started.
- **Basic DevOps concepts**: Familiarity with source code, builds, artifacts, deployments, and Git can help you understand pipeline examples.
* * *

### What is a pipeline?Direct link to heading(what-is-a-pipeline)

A pipeline is the top-level workflow in Harness. It contains the stages and steps that define the work you want Harness to perform.

A pipeline can be used to:
- Build and test code.
- Build and publish an artifact.
- Deploy a service or other workload.
- Run security scans.
- Provision and manage infrastructure.
- Run feature flag operations.
- Run other tasks as part of an automated workflow.

A pipeline can contain one or more stages. Each stage contains the logic for one part of the workflow.
* * *

### Access and permissionsDirect link to heading(access-and-permissions)

Pipeline access is controlled through Harness role-based access control \(RBAC\). Your permissions determine which pipeline resources you can view, create, edit, and execute.

Go to [RBAC in Harness](../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) to configure pipeline permissions.
* * *

### Pipelines across Harness modulesDirect link to heading(pipelines-across-harness-modules)

Pipelines are a core Harness platform construct used across multiple modules. Depending on the module and stage type, you can build, deploy, provision infrastructure, run security checks, manage databases, operate feature flags, and automate other workflows.

You can combine stages from different modules in a single pipeline when the workflow requires it.

Module

Typical pipeline use

[**Continuous Integration \(CI\)**](../../../continuous-integration/index.md)

Build and test code and publish artifacts.

[**Continuous Delivery & GitOps \(CD\)**](../../../continuous-delivery/index.md)

Deploy services and other workloads.

[**Infrastructure as Code Management \(IaCM\)**](../../../infrastructure-as-code-management.md)

Provision and manage infrastructure through pipeline workflows.

[**Internal Developer Portal \(IDP\)**](../../../internal-developer-portal/index.md)

Automate developer workflows and self-service operations.

[**Supply Chain Security \(SCS\)**](../../../software-supply-chain-assurance/index.md)

Secure software supply chain workflows through pipelines.

[**Security Testing Orchestration \(STO\)**](../../../security-testing-orchestration/index.md)

Run security scans and use scan results in pipeline workflows.

[**Database DevOps \(DB DevOps\)**](../../../database-devops/index.md)

Orchestrate database changes through pipeline workflows.

[**Chaos Engineering**](https://app.gitbook.com/s/lSkpbpeYJ3rfGUkIrcyQ)

Run chaos experiments as steps in supported pipeline stages.

[**Feature Management & Experimentation \(FME\)**](../../../feature-management-experimentation/index.md)

Run feature flag operations as part of a pipeline.

The exact stages and steps available to you depend on the modules enabled for your project and your permissions.
* * *

### Pipeline storageDirect link to heading(pipeline-storage)

Pipelines can be stored in Harness or in your Git repository. Storing pipelines in Git enables version control, code reviews, and collaboration through your existing Git workflows. Go to [Git Experience](../../../harness-ai/use-harness-platform/git-experience/git-experience-overview.md) to configure Git-stored pipelines.
* * *

### Pipeline studioDirect link to heading(pipeline-studio)

Pipeline Studio is the visual editor in Harness where you create and configure pipelines. It provides a drag-and-drop canvas for adding stages and steps, and a YAML editor for advanced configuration. You can switch between visual and YAML views at any time. Go to [Write pipelines in YAML](https://app.gitbook.com/s/iHCl4N3pQkjhOYjQoOs7/harness-platform-resources/pipelines/harness-yaml-quickstart) to edit a pipeline directly in YAML.
* * *

### Pipeline structureDirect link to heading(pipeline-structure)

A pipeline is the top-level workflow in Harness. It belongs to a project and can span multiple Harness modules.

Each pipeline has:
- A **name** and a unique **identifier** \(ID\). The ID is set when the pipeline is created and cannot be changed after saving.
- The **organization** and **project** it belongs to.
- One or more **stages**, and each stage contains steps.
- Optional **variables**, **input sets**, **triggers**, **notifications**, and **policy sets**.

### StagesDirect link to heading(stages)

A stage is a major segment of a pipeline. Stages are often based on workflow milestones such as building, approving, and deploying. Every stage has a type that determines its available settings and steps.

Go to [Add a stage](../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md) to add and configure a stage.

Each stage has configuration organized across tabs. The tabs available depend on the stage type.
- **Overview**: Name, identifier, description, tags, and stage variables.
- **Infrastructure** \(Build and Deploy stages\): Where the stage runs. Options include Harness Cloud, a Kubernetes cluster, a VM, or a cloud provider runtime.
- **Execution**: The steps that run inside the stage, arranged on the execution canvas.
- **Advanced**: Looping strategy \(matrix, repeat, parallelism\), conditional execution \(`when`\), failure strategy, and delegate selector.

#### Stage variablesDirect link to heading(stage-variables)

Stage variables are values defined at the stage level that can be referenced within the stage and in later stages. You can use stage variables to pass data between stages or parameterize stage configuration. Go to to add a stage variable.

#### ServicesDirect link to heading(services)

A service represents the application or workload you want to deploy. Services are primarily used in CD Deploy stages and define what you deploy, including artifacts, manifests, and configuration files.

#### Environment and InfrastructureDirect link to heading(environment-and-infrastructure)

An environment represents where you deploy your service, such as development, staging, or production. Infrastructure defines the actual target, such as a Kubernetes cluster or cloud provider account, where the deployment runs.

#### Execution strategiesDirect link to heading(execution-strategies)

Execution strategies determine how Harness deploys your service to the target infrastructure. Common strategies include rolling, canary, and blue-green deployments. Each strategy has different rollout behavior and rollback capabilities. Go to [Deployment concepts](../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-concepts.md) to compare the available strategies.

#### Advanced settingsDirect link to heading(advanced-settings)

You can configure advanced settings at both the stage and step level to control execution behavior, handle failures, and integrate with external systems.

**Conditional execution**

Conditional execution lets you skip a stage or step based on the outcome of previous stages or steps, or based on an expression. For example, you can configure a stage to run only when a previous stage succeeds. Go to [Define conditional executions for stages and steps](../../../harness-ai/use-harness-platform/pipelines/step-skip-condition-settings.md) to configure conditional execution.

**Looping strategy**

Looping strategies allow you to run a stage or step multiple times using matrix, repeat, or parallelism configurations. This is useful for deploying to multiple environments or testing multiple configurations in parallel. Go to [Looping strategies](../../../harness-ai/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) to configure a looping strategy.

**Failure strategy**

A failure strategy defines what Harness does when a stage or step fails, such as retrying the step, marking it as successful, or rolling back changes. You can configure different strategies for different error types. Go to [Define failure strategies](../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md) to configure a failure strategy.

**Send status to Git**

The Send Status to Git setting allows Harness to send the stage execution status to your Git provider for pipelines triggered by Git events. This displays the stage status as a check on pull requests and commits. Go to [Git Experience](../../../harness-ai/use-harness-platform/git-experience/git-experience-overview.md) to configure Git-stored pipelines.
* * *

### StepDirect link to heading(step)

A step is a single task within a stage's execution. Steps are the smallest unit of work in a pipeline. Examples include running a shell script, building and pushing a Docker image, deploying a Kubernetes manifest, or sending a Slack notification.

Steps can use inputs, expressions, variables, connectors, secrets, and other configuration depending on the step type.

Each step has:
- A **name** and unique **identifier**.
- A **type** that determines what the step does and what settings it exposes.
- Optional **timeout**, **conditional execution**, and **failure strategy** settings.

Available step types depend on the stage type and the modules you have licensed. For example, the **Run** step is available in CI Build stages, while the **K8s Rolling Deploy** step is available in CD Deploy stages.

Go to the following step references for the steps available in each module:
- [CI steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md): Steps available in CI Build stages, such as Run, Build and Push, and Git Clone.
- [CD steps](../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps.md): Steps available in CD Deploy stages, such as Kubernetes, Helm, and Terraform deployment steps.

#### Step groupDirect link to heading(step-group)

A step group is a collection of steps organized under a single named group. Step groups let you run multiple steps in parallel or sequentially, apply shared failure strategies, and reuse groups as templates. Go to [Organize steps in step groups](../../../harness-ai/use-harness-platform/pipelines/use-step-groups.md) to create a step group.
* * *

### Pipeline templatesDirect link to heading(pipeline-templates)

Pipeline templates let you create reusable pipeline configurations that can be shared across projects and teams. Templates enforce standardization and reduce duplication by defining common pipeline patterns once and using them multiple times. Go to [Templates](../../../harness-ai/use-harness-platform/templates/template.md) to create a pipeline template.
* * *

### Pipeline configurationDirect link to heading(pipeline-configuration)

You can configure pipeline-level settings in addition to stages and steps. The available settings depend on your Harness modules, permissions, and pipeline configuration.

#### Inputs and input setsDirect link to heading(inputs-and-input-sets)

Inputs allow you to parameterize pipelines with runtime values. Input sets save collections of runtime input values for reuse across multiple executions. Go to [Input sets and overlays](../../../harness-ai/use-harness-platform/pipelines/input-sets.md) to create an input set.

#### TriggersDirect link to heading(triggers)

Triggers start pipelines automatically based on events such as Git commits, pull requests, webhooks, or schedules. You can configure triggers to run pipelines without manual intervention. Go to [Triggers overview](../../../harness-ai/use-harness-platform/triggers/triggers-overview.md) to configure a trigger.

#### VariablesDirect link to heading(variables)

Variables store and reference values across stages and steps in a pipeline. You can define variables at the pipeline, stage, or step level and use expressions to reference them. Go to [Add and reference variables](../../../harness-ai/use-harness-platform/variables-and-expressions/add-a-variable.md) to add a variable.

#### NotificationsDirect link to heading(notifications)

Notifications send alerts on pipeline events such as success, failure, or approval requests. You can send notifications to Slack, email, PagerDuty, or Microsoft Teams. Go to [Notifications](../../../harness-ai/use-harness-platform/notifications-alerts-and-banners/notifications.md) to configure a notification.

#### Flow controlDirect link to heading(flow-control)

Flow control features let you coordinate execution across stages and steps. This includes barriers for synchronizing parallel stages, conditional execution for skipping stages based on conditions, and looping strategies for running stages multiple times. Go to [Barriers](../../../harness-ai/use-harness-platform/pipelines/barriers.md) to configure a barrier.

#### Execution settingsDirect link to heading(execution-settings)

Execution settings configure pipeline-level defaults such as timeouts, concurrency limits, and execution behavior. These settings apply to all stages unless overridden at the stage level. Go to [Pipeline settings](../../../harness-ai/use-harness-platform/pipelines/pipeline-settings.md) to configure execution settings.

#### Policy setsDirect link to heading(policy-sets)

Policy sets enforce governance rules on pipelines using Open Policy Agent. You can define policies that validate pipeline configuration, control deployments, and enforce organizational standards. Go to [Harness governance overview](../../../harness-ai/use-harness-platform/governance/policy-as-code/harness-governance-overview.md) to configure a policy set.

#### Advanced configurationsDirect link to heading(advanced-configurations)

The Advanced Options panel in Pipeline Studio provides additional pipeline-level settings for timeout, stage execution, re-run behavior, and access control.
- **Pipeline timeout**: Set a maximum execution time for the entire pipeline.
- **Selective stage execution**: Allow users to select which stages to run during manual execution.
- **Re-run settings**: Control whether input data is editable when re-running a failed pipeline.
- **Delegate selector**: Specify which delegates can execute the pipeline using delegate tags and selectors.
- **Public access**: Mark a pipeline for public viewing without requiring authentication.

Go to [Pipeline settings](../../../harness-ai/use-harness-platform/pipelines/pipeline-settings.md) to configure these options.
* * *

### Additional pipeline capabilitiesDirect link to heading(additional-pipeline-capabilities)

Advanced pipeline features provide additional capabilities for complex workflows and enterprise requirements.

#### AnalyticsDirect link to heading(analytics)

Pipeline analytics provide visibility into pipeline performance, success rates, execution times, and resource usage. You can use dashboards and reports to track trends and identify bottlenecks. Go to [Dashboards](../../../harness-ai/use-harness-platform/harness-dashboards/dashboard-legacy/dashboards-overview.md) to build a dashboard.

#### Execution historyDirect link to heading(execution-history)

Execution history shows all past runs of a pipeline, including status, duration, inputs, and logs. You can view, compare, and re-run previous executions from the history view. Go to [View and compare pipeline executions](../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/view-and-compare-pipeline-executions.md) to compare past runs.

#### DAG pipelinesDirect link to heading(dag-pipelines)

DAG pipelines use directed acyclic graphs to define stage dependencies and execution order. Instead of sequential or parallel execution, you can specify exactly which stages must complete before others start. Go to [DAG pipelines](../../../harness-ai/use-harness-platform/pipelines/dag-pipelines.md) to configure stage dependencies.

#### Pipeline chainingDirect link to heading(pipeline-chaining)

Pipeline chaining lets you run one pipeline as a stage inside another pipeline. This allows you to break complex workflows into smaller reusable pipelines and control execution order between them. Go to [Pipeline chaining](../../../harness-ai/use-harness-platform/pipelines/pipeline-chaining.md) to chain pipelines together.

#### AnnotationsDirect link to heading(annotations)

Annotations let you publish custom summaries and reports to a dedicated Annotations tab in the pipeline execution view. You can use annotations to surface test results, security scan findings, or deployment notes. Go to [Pipeline annotations](../../../harness-ai/use-harness-platform/pipelines/harness-annotations.md) to publish an annotation.

#### ReconciliationDirect link to heading(reconciliation)

Reconciliation updates a pipeline when a referenced entity such as a template, environment, or service changes. Harness prompts you to reconcile the pipeline so it reflects the updated entity. Go to [Templates](../../../harness-ai/use-harness-platform/templates/template.md) to manage pipeline templates.
* * *

### FAQs and TroubleshootingDirect link to heading(faqs-and-troubleshooting)

Go to the following resources for common questions and troubleshooting guidance.
- [Pipeline FAQs](../../../harness-ai/knowledge-base-and-faqs/pipeline-faq.md): Browse common questions about pipeline configuration, triggers, templates, variables, and API usage.
- **Troubleshoot pipelines**: Go to [Troubleshoot pipeline executions](../../../harness-ai/use-harness-platform/pipelines/troubleshoot-pipeline-executions.md) to diagnose execution failures.
* * *

### Next stepsDirect link to heading(next-steps)
- [Quickstart: Create your first pipeline](https://app.gitbook.com/s/iHCl4N3pQkjhOYjQoOs7/harness-platform-resources/pipelines/harness-yaml-quickstart): Follow a step-by-step walkthrough to create and run a pipeline in the visual editor.
- [Write pipelines in YAML](https://app.gitbook.com/s/iHCl4N3pQkjhOYjQoOs7/harness-platform-resources/pipelines/harness-yaml-quickstart): Explore the full YAML schema for pipelines, stages, steps, triggers, and input sets.
- [Add a stage](../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md): Learn how to add and configure different stage types in your pipeline.
- [Troubleshoot pipeline executions](../../../harness-ai/use-harness-platform/pipelines/troubleshoot-pipeline-executions.md): Diagnose and resolve common execution, delegate, trigger, and YAML issues.

| [Previous Pipelines](../../../harness-ai/use-harness-platform/pipelines.md) | [Next Create your first pipeline](../../../harness-ai/use-harness-platform/pipelines/create-pipeline-quickstart.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Harness pipeline is a workflow that defines a sequence of stages and steps. You can use a pipeline to build and test code, deploy services, run security checks, manage infrastructure, or perform other tasks in a workflow.

This topic introduces the basic pipeline concepts and shows how they fit together.

All pipeline configurations and examples in this documentation use YAML version v0.