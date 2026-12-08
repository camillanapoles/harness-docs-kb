---
title: "ebpf-deployment-using-the-harness-cd-pipeline"
path: /web-application-and-api-protection/data-collection/ebpf/ebpf-deployment-using-the-harness-cd-pipeline.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Before starting the deployment, ensure that you have:
- **Access to Harness CD** with permission to create connectors, services, and pipelines.
- **A running Harness Delegate** in your environment.
If a delegate is not available, you must install one during the connector setup.
- **A valid Traceable token** and the environment details provided by Traceable.
- **Helm chart repository details** for Traceable:
 - **Helm Repo URL**: `https://helm.traceable.ai`
 - **Authentication**: None \(unless otherwise specified by your organization\)
- **Namespaces for instrumentation**: know which Kubernetes namespaces require eBPF instrumentation.
* * *

## Deployment stepsDirect link to heading(deployment-steps)

This procedure has four main steps. First, you create a Helm connector in Harness to access the Traceable Helm repository. Next, you store the Traceable agent configuration in the Harness File Store. You then create a Harness service that references the Helm chart and configuration file. Finally, you add the service to a pipeline and deploy it.
* * *

### Step 1: Create a Helm ConnectorDirect link to heading(step-1-create-a-helm-connector)

The Helm connector in Harness provides access to the Traceable Helm repository.
1. In your Harness project, go to **Project Settings → Connectors**.
2. Click **New Connector** and select **HTTP Helm Repository**.
3. Configure the connector:
  - **Name**: `traceable-helm-connector`
  - **Helm Repo URL**: `https://helm.traceable.ai`
  - **Authentication**: None
4. Select an existing delegate or install a new one.
5. Click **Test Connection** and then **Finish**.

For more details, refer to the Harness documentation: [HTTP Helm Repo Connector Settings Reference](../../../harness-platform/use-harness-platform/connectors/code-repositories/ref-source-repo-provider/http-helm-repo-connector-settings-reference.md).
* * *

### Step 2: Create a file configurationDirect link to heading(step-2-create-a-file-configuration)

You now create a YAML configuration file for the Traceable agent and store it in the Harness File Store.
1. In your Harness project, go to **Project Settings > File Store**.
2. Click **Create New File** and configure:
  - **Name**: `traceable-agent-values`
  - **File Usage**: Manifest
  - **Contents**: YAML configuration, for example:

Replace `<your-token>`, `<your-env-name>`, and `<namespace>` with your actual values.
* * *

### Step 3: Create a serviceDirect link to heading(step-3-create-a-service)

The service in Harness defines how the Traceable agent is deployed.
1. Go to the **Services** section and click **New Service**.
2. Enter:
  - **Name**: `traceable-agent`
  - **Service Definition Type**: Inline
  - **Deployment Type**: Kubernetes
3. In the **Manifests** section, click **Add Manifest** and configure:
  - **Manifest Type**: Helm Chart
  - **Specify Helm Chart Store**: HTTP Helm
  - **Helm Connector**: Select `traceable-helm-connector`
  - **Manifest Identifier**: `traceable`
  - **Chart Name**: `traceable-agent`
4. Add the configuration file as an override:
  - Click **Add Additional Override File**
  - Select **Values YAML** and **Harness**
  - **Manifest Identifier**: `config`
  - **File Path**: Select the `traceable-agent-values` file created in Step 2.
* * *

### Step 4: Add the service to a pipelineDirect link to heading(step-4-add-the-service-to-a-pipeline)

Finally, integrate the Traceable agent service into a deployment pipeline.
1. Open an existing pipeline or create a new one.
2. Add a **Deploy** stage or edit an existing stage.
3. Select the **traceable-agent** service created in Step 3.
4. Configure the stage as required and save the pipeline.

For details, go to [Harness Pipeline Execution Walkthrough](../../../continuous-delivery/troubleshooting-and-resources/resources/new-user/pipeline-execution-walkthrough.md).

| [Previous eBPF with SCC on OpenShift](../../../web-application-and-api-protection/data-collection/ebpf/ebpf-with-scc-on-openshift.md) | [Next eBPF and custom selectors](../../../web-application-and-api-protection/data-collection/ebpf/ebpf-and-custom-selectors.md) |

Last updated 1 month ago

Was this helpful?
```csharp
token: <your-token>
environment: <your-env-name>
endpoint: api-<traceable-env>.traceable.ai
logLevel: info
daemonSetMirroringEnabled: true
ebpfCaptureEnabled: true
ebpfRunAsPrivileged: true
ebpfDeployOnMaster: true
daemonSetMirroring:
  matchSelectors:
    - field_selectors:
        - "metadata.namespace=<namespace that needs instrumentation>"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can deploy the Traceable eBPF agent in your Kubernetes environment using a Harness Continuous Delivery \(CD\) pipeline. This deployment uses the Traceable Helm chart and is integrated into your Harness project. The process involves:
- Creating a Helm connector to access the Traceable Helm repository.
- Storing the agent configuration in the Harness File Store.
- Creating a Harness service for the Traceable agent.
- Adding the service to a Harness deployment pipeline.

Once set up, this approach enables consistent, automated deployments of the Traceable eBPF agent across environments.