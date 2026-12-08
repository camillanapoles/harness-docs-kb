---
title: "harness-create-with-ai"
path: /harness-ai/new-experience/new-to-harness-ai/getting-started/harness-create-with-ai.md
depth: 4
in_degree: 2
out_degree: 7
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you use these example prompts, ensure you have the following:
- **Harness AI enabled**: Harness AI must be active for your account. Go to [Overview of Harness AI](../../../../harness-ai/new-experience.md) for more information on activating Harness AI.
- **Project access**: Permission to create and manage resources \(, , , \) in your Harness project.
- **Connector names**: Know the names of your configured \(Git, Docker, Kubernetes, cloud providers\) to reference in prompts.
* * *

## Use promptsDirect link to heading(use-prompts)

Learn how to customize and use these example prompts effectively.

### For DevOps, pipeline, and platform automation use casesDirect link to heading(for-devops-pipeline-and-platform-automation-use-cases)
1. Navigate to your Harness project and open Harness AI.
2. Copy an example prompt from this page and adjust values such as connector names, namespaces, repository names, and deployment strategies.
3. Review the generated YAML configuration, save it, and run your pipeline.

**Recommendation**

Be specific in your prompt. Include details like deployment strategy, connector names, namespaces, and image tags for best results.

### For Cloud Cost Management use casesDirect link to heading(for-cloud-cost-management-use-cases)
1. Navigate to Harness AI in CCM.
2. Copy an example prompt and adjust parameters for your cloud environment.
3. Review the generated configuration before creating the perspective.
* * *

## Example prompts for DevOpsDirect link to heading(example-prompts-for-devops)

Use these example prompts to create pipelines, services, environments, connectors, and other DevOps resources.

### Create pipelinesDirect link to heading(create-pipelines)

Pipelines define how you build, test, and deploy applications. Harness AI can generate CI pipelines, CD pipelines, or hybrid flows with approvals and rollouts.

**Use case**: Combine security scanning into the CI/CD process for Python applications.

**Use case**: Enable GitHub PR validation and continuous delivery on merge events.

**Use case**: Generate a PR-triggered pipeline with conditional deployment.

**Use case**: Create a standard enterprise promotion pipeline with manual approvals and safer canary rollout.

**Use case**: Enable parallel testing across multiple Python versions plus Helm-based deployment.
* * *

### Create servicesDirect link to heading(create-services)

define what you deploy, including application configuration, runtime, and artifacts. Harness AI can generate service definitions for Kubernetes, ECS, Lambda, and more.

**Use case**: Standardize Kubernetes services using Helm.

**Use case**: Build serverless microservices with runtime and configuration.

**Use case**: Create an ECS-based deployment with resource settings and logging integrations.
* * *

### Create environmentsDirect link to heading(create-environments)

represent where applications run, such as dev, staging, and prod. Harness AI can generate environment definitions for you.

**Use case**: Create a non-prod environment to test services.

**Use case**: Create a production environment to deploy services.
* * *

### Create secretsDirect link to heading(create-secrets)

Create [secrets](../../../../harness-platform/new-experience/harness-platform-resources/secrets/secrets-management/harness-secret-manager-overview.md) to store sensitive information like credentials and tokens.

#### Important security notesDirect link to heading(important-security-notes)
- When creating secrets, Harness creates the secret object without a value.
- You must navigate to the created secret in the listing page to provide the value.
- Harness does not send secret values to the AI model. Sensitive data is stripped before any AI request.

**Use case**: Create a reusable DockerHub token secret for image pulls.
* * *

### Create connectorsDirect link to heading(create-connectors)

integrate Harness with external systems such as Git, Docker, AWS, and Vault. Harness AI can help generate connector definitions.

**Use case**: Automate DockerHub connector creation tied to secrets.

**Use case**: Simplify Vault integration for secret management.

**Use case**: Enable IRSA-based AWS authentication via Harness delegate.
* * *

### Create IaCM pipelinesDirect link to heading(create-iacm-pipelines)

Harness AI DevOps Agent can create [Infrastructure as Code Management](../../../../infrastructure-as-code-management/3.0_/index.md) \(IaCM\) pipelines for provisioning and managing infrastructure using Terraform and other IaC tools.

**Use case**: Provision cloud infrastructure with Terraform via an IaCM pipeline.

**Use case**: Manage a Terraform workspace through a pipeline.

**Use case**: Create a Terraform plan and apply workflow.
* * *

### Create multi-module pipelinesDirect link to heading(create-multi-module-pipelines)

Harness AI supports creating pipelines with stages from multiple Harness modules, including CI, CD, IaCM, IDP, SCS, STO, DB DevOps, and Chaos Engineering.

**Use case**: Create an end-to-end pipeline with security scanning.

**Use case**: Create a pipeline with chaos engineering validation.

**Use case**: Create a database migration pipeline.

**Use case**: Create a supply chain security pipeline.
* * *

### Reference pipeline templatesDirect link to heading(reference-pipeline-templates)

[Templates](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview.md) allow you to standardize steps and stages across multiple pipelines. Harness AI can reference existing templates by name.

**Referencing a stage template**:

**Referencing a pipeline template**:
* * *

### GitOps operationsDirect link to heading(gitops-operations)

Harness AI can manage 13 [GitOps](../../../../continuous-delivery/use-gitops/get-started/harness-git-ops-basics.md) resource types, including agents, applications, clusters, repositories, ApplicationSets, and more. You can query status, trigger syncs, create and update resources, inspect events and logs, and generate pipeline snippets. Go to for more information on all supported resource types and operations.

**Use case**: List agents and check their health.

**Use case**: Check application sync status across your environment.

**Use case**: Create a new GitOps application.

**Use case**: Sync an application with pruning.

**Use case**: Bulk sync multiple applications.

**Use case**: Create an ApplicationSet with a list generator.

**Use case**: Inspect events and troubleshoot.

**Use case**: View pod logs for a workload.

**Use case**: Discover and run Kubernetes resource actions.

**Use case**: View the GitOps dashboard summary.

**Use case**: Link a cluster to an environment.
* * *

### LimitationsDirect link to heading(limitations)

Harness AI does not currently support generating the following DevOps resources:
- Template creation and update
* * *

## Example prompts for efficiency and costDirect link to heading(example-prompts-for-efficiency-and-cost)

Use these example prompts to create Cloud Cost Management perspectives.

### Create cloud cost perspectivesDirect link to heading(create-cloud-cost-perspectives)

You can use Harness AI to create [Cloud Cost Management perspectives](https://app.gitbook.com/s/LgkNK1xq1Uj6rzIm2kum) to visualize and analyze cloud spending.

**Use case**: Create a perspective for application costs.

**Use case**: Create a perspective for environment costs.

**Use case**: Create a service or component cost perspective.

**Use case**: Create a team or department cost perspective to manage team spending.
* * *

## Next stepsDirect link to heading(next-steps)
- [Harness AI DevOps Agent](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/devops-agent.md): Create and manage Harness resources with AI.
- [Effective prompting](../../../../harness-ai/new-experience/new-to-harness-ai/getting-started/effective-prompting-ai.md): Write better prompts for Harness AI.

| [Previous Overview](../../../../harness-ai/new-experience/new-to-harness-ai/getting-started.md) | [Next Effective Prompting](../../../../harness-ai/new-experience/new-to-harness-ai/getting-started/effective-prompting-ai.md) |

Last updated 2 months ago

Was this helpful?
```csharp
Generate a Harness CI to CD pipeline that builds a Docker image and pushes to Dockerhub. Add a CD stage to deploy a Kubernetes service to namespace dev on cluster connector k8s-dev. Include variables for IMAGE_TAG and REPLICA_COUNT, and output only valid YAML
```
```
Create a pipeline that runs unit tests for python, builds with Dockerfile, scans image with semgrep and deploys to staging using a Rolling strategy. Use GitHub connector rohan-git, Docker connector harness docker hub, and K8s connector k8s-dev.
```
```
Generate a PR-triggered pipeline: on pull_request to main, run a pylint command plus python test command, post summary to GitHub Checks, and skip CD. On merge to main, promote image harness:latest and deploy to dev. Use runtime inputs for tag.
```
```
Create a multi-environment pipeline with a single CI stage and two CD stages: staging to production with a manual approval gate and canary rollout in prod. Parameterize SERVICE_NAME, IMAGE, REPLICAS.
```
```
Create a pipeline that uses cache, parallel matrix builds for python versions 2, 3, 3.2, publishes artifacts to harness:docker, and then deploys a Helm chart with values file values-dev.yaml.
```
```
Generate a Kubernetes service definition named portal using Helm with chart path /cd/chart/portal. Expose variables: IMAGE, TAG, REPLICA_COUNT. Include artifact reference to <+input> and config files section.
```
```
Create a serverless (AWS Lambda) service named router with runtime nodejs18.x, artifact from <+input>, and environment variables LOG_LEVEL, STAGE.
```
```ruby
Define an ECS service named payments using task def family prod-payment, container harness/payment, CPU 0.25/MEM 2GB, and image harness/payment:latest. Configure logging to CloudWatch group prod_log.
```
```
Generate an Environment named staging (type: PreProduction)
```
```
Create a Production environment named prod
```
```
Create a Secret Text named docker-hub-token. Store in default Secret Manager.
```
```
Generate a Docker Registry connector named canary-docker pointing to harness/canary with credentials from secret refs usernameRef: canary and passwordRef: docker-hub-token.
```
```
Create a HashiCorp Vault connector, called dev-vault and default the rest of the values
```
```
Produce an AWS connector using IRSA with role ARN and delegate selectors.
```
```
Create an IACM Pipeline that provisions AWS Infrastructure with the IACM Steps.
```
```
Build a pipeline with an IACM stage to manage my Terraform workspace.
```
```
Create a pipeline that runs Terraform plan and apply for my cloud infrastructure.
```
```
Create a pipeline with a CI stage to build my app, an STO stage to scan for vulnerabilities, and a CD stage to deploy to production.
```
```
Build a pipeline that deploys to staging, runs a Chaos Engineering experiment to validate resilience, then promotes to production with an approval gate.
```
```
Create a pipeline with a DB DevOps stage to run database migrations before deploying the application with a CD stage.
```
```
Create a pipeline with an SCS stage to generate SBOM and attestation, followed by a CD stage to deploy to production.
```
```
Create a Pipeline with the Deploy to K8s Stage Template.
```
```
Create a Pipeline with the Golden K8s Pipeline Template
```
```
List all healthy GitOps agents at account level
```
```
What applications are out of sync? How long have they been out of sync? Which project are the out-of-sync applications in?
```
```
Create a new app called guestbook pointing at the argocd-example-apps repo on cluster incluster
```
```
Sync the app my-app with pruning enabled
```
```
Bulk sync apps app1 and app2 on agent account.myagent
```
```
Create an ApplicationSet using a list generator with dev, staging, and prod environments
```
```
Show recent events for app my-app on agent account.myagent
```
```
Get the last 100 lines of logs from pod web-abc123 in app my-app
```
```
What actions can I run on the web Deployment in app my-app?
```
```
How many GitOps apps are healthy vs degraded?
```
```
Link cluster incluster to environment staging via agent myagent at account scope
```
```
Could you create a Cost Perspective rules based on Application costs?
```
```
Could you create a Cost Perspective rules based on Environment costs (dev/staging/prod)?
```
```
Could you create a Cost Perspective rules based on a service/component?
```
```
Could you create a Cost Perspective rules based on Team/Department costs?
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness AI lets you generate Harness platform resources like , , , , and [Cloud Cost Management \(CCM\) perspectives](https://app.gitbook.com/s/LgkNK1xq1Uj6rzIm2kum) using natural language prompts. Use these example prompts to quickly create configurations inside Harness by copying and adjusting values for your environment.