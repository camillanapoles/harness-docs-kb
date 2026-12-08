---
title: "deploy"
path: /harness-platform/new-experience/harness-pipelines/overview/overview/deploy.md
depth: 5
in_degree: 3
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What a Deploy stage is and when to use one over a blank canvas stage
- How to add a Deploy stage with the six-step flow
- How to choose where the stage runs: Harness Cloud, a delegate, or an ephemeral Kubernetes pod
- How to route a stage to specific delegates with delegate tags

## What deploy stages are used forDirect link to heading(what-deploy-stages-are-used-for)
- Deploying services to Kubernetes, ECS, Lambda, VMs, and other targets
- Running rolling, blue-green, and canary deployment strategies
- Executing Helm chart deployments and GitOps syncs
- Provisioning infrastructure with Terraform or CloudFormation as part of a deployment
- Running pre-deployment and post-deployment validation steps

## Add a Deploy stageDirect link to heading(add-a-deploy-stage)

To start the flow, select the **\+** button on the canvas, and then select **Deploy** in the **Add stage** panel. The panel lists the six steps on the left. Select **Back** to return to the previous step.

1

### Specify detailsDirect link to heading(specify-details)
1. In **Name**, enter a name for the stage. Harness suggests an **Id** from the name. Select the pencil icon next to the **Id** to edit it.
2. In **Deployment target**, select a target. This field is required. Enter a name in **Search** to filter the list. The list includes:

Category

Deployment targets

Kubernetes and Helm

**Kubernetes**, **Native Helm**

Virtual machines

**SSH**, **WinRM**

AWS

**Serverless AWS Lambda**, **AWS SAM**, **AWS ECS**, **AWS ASG**, **AWS Lambda**, **AWS Agent Core**

Azure

**Azure Function**, **Azure Web App**

Google Cloud

**Google Cloud Function**, **Google Cloud Run**, **Google Agent Runtime**

Other platforms

**Tanzu Application Service**, **Spot Elastigroup**

2

### Configure servicesDirect link to heading(configure-services)

Select the service that the stage deploys. Go to [Services and environments](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/deploy/services.md) to define services and to deploy more than one service in a stage.

3

### Configure environmentsDirect link to heading(configure-environments)

Select the environment that the stage deploys to. The **Infrastructure selection method** controls which infrastructure the stage uses. For example, **Deploy to all**.

Go to [Services and environments](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/deploy/services.md) to define environments and to deploy to more than one environment.

4

### Choose deployment strategyDirect link to heading(choose-deployment-strategy)

Select a deployment strategy:

Strategy

Description

**K8s Blue Green Deploy Strategy**

Deploys to Kubernetes with a blue-green strategy.

**K8s Rolling Deploy Strategy**

Deploys to Kubernetes with a rolling strategy.

**K8s Canary Deploy Strategy**

Deploys to Kubernetes with a canary strategy.

**Blank canvas**

Starts without a strategy so you can add steps yourself.

5

### RuntimeDirect link to heading(runtime)

Select where the stage runs:

Option

**Run on Harness Cloud**

Runs the stage on Harness managed infrastructure. No cluster or delegate setup is required.

**Run on Delegate**

Runs the stage on a Harness delegate that you install.

**Run as Ephemeral Pod \(Kubernetes\)**

Runs the stage as pods on a Kubernetes cluster that you specify.

Each option shows different settings:
- **Run on Harness Cloud**: no additional settings.
- **Run on Delegate**: shows the **Delegate tag** setting.
- **Run as Ephemeral Pod \(Kubernetes\)**: shows the required **Credentials** setting and the required **Delegate tag** setting.

**Credentials for an ephemeral pod**

**Credentials** controls how Harness connects to the Kubernetes cluster that hosts the pods. Select one option:

Credentials

**Leverage from Delegate Auth**

Uses the authentication of the delegate that you specify.

**Specify Explicit Credentials**

Uses the namespace and the connector of a Kubernetes cluster that you specify.

**Delegate tag**

**Delegate tag** selects which delegates orchestrate the tasks for the stage. For **Run on Delegate**, select one option. For **Run as Ephemeral Pod \(Kubernetes\)**, select **\+ Add** to add the tags.

**Any Delegate**

Uses any available delegate.

**Delegate with tags**

Uses a delegate that has the tags you specify.

The delegate tag does not change where steps run. It only controls which delegate manages the execution. Go to [Delegates](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md) to install and tag a delegate.

For the YAML that each runtime produces, go to [Infrastructure and runtimes](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/infrastructure.md). For the ephemeral pod runtime in a Kubernetes deployment, go to [View pod status and logs](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-executions/view-pod-status-and-logs.md) in the Continuous Delivery module documentation.

6

### Review and add stageDirect link to heading(review-and-add-stage)

The final step summarizes your choices for each of the previous steps: **Specify details**, **Configure services**, **Configure environments**, **Choose deployment strategy**, and **Runtime**. Select the pencil icon on a summary card to change that step. Select **Add stage** to add the stage to the canvas.

## Edit a Deploy stageDirect link to heading(edit-a-deploy-stage)

After you add the stage, select **Edit** from the stage menu to open the **Edit stage** panel. Go to to review its sections, and go to to change where the stage runs.

The **Deploy** section contains:
- **Service**: the Harness service definition that describes what is deployed \(artifact, manifests, and configuration\)
- **Environment**: the target environment, such as development, staging, or production, and its infrastructure
- **Infrastructure definition**: the connection details for the deployment target, such as the cluster, namespace, account, or region
- **Execution**: the deployment strategy \(rolling, blue-green, or canary\) and any pre-deployment or post-deployment steps

All other stage sections \(**Inputs & outputs**, **Execution controls**, **Runtime Environment**\) are also available and work the same way as in any other stage type.

## Full documentationDirect link to heading(full-documentation)

For full documentation on services, environments, deployment strategies, rollback, and verification, go to the [Continuous Delivery documentation](../../../../../continuous-delivery/new-experience.md).

## Next stepsDirect link to heading(next-steps)
- Go to [Stage overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to understand how stages work and how to add them to a pipeline.
- Go to [Blank canvas](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/blank-canvas.md) to start a stage without any pre-configured sections.
- Go to [Services and environments](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/deploy/services.md) for the YAML definition of services and environments.
- Go to [Infrastructure and runtimes](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/infrastructure.md) for the YAML configuration of each runtime type.
- Go to the [Continuous Delivery documentation](../../../../../continuous-delivery/new-experience.md) for full deployment configuration, strategies, and rollback.

| [Previous Build](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/build.md) | [Next Services and environments](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/deploy/services.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A **Deploy** stage is a guided starting point for deploying services to environments. When you select **Deploy** in the **Add stage** panel, Harness walks you through six steps: deployment target, services, environments, deployment strategy, runtime, and review.

The Deploy type is not a restriction. You can run scripts, build artifacts, or trigger notifications from within a Deploy stage. The label describes intent, not capability.