---
title: "ownapp"
path: /continuous-delivery/troubleshooting-and-resources/tutorials/kubernetes-container-deployments/ownapp.md
depth: 4
in_degree: 2
out_degree: 14
images_b64: 0
---
### What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)
- How to set up a , , , , , and to deploy your application.
- How to choose a rolling, canary, or Blue Green for your pipeline.
- How to install a and from your Git repository into your cluster using Argo CD.
- How to deploy your application using the Harness , , or .
* * *

### Before you beginDirect link to heading(before-you-begin)

Ensure you have the following. If you completed the [Kubernetes Manifest tutorial](../../../../continuous-delivery/troubleshooting-and-resources/tutorials/kubernetes-container-deployments/manifest.md), you can reuse its delegate and other resources.
- **GitHub personal access token**: A token with the `repo` scope. Go to [creating a personal access token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) to generate one.
- **Kubernetes cluster**: Use your own cluster, or install [K3D](https://k3d.io/v5.5.1/) to run Harness Delegates and the application in a local development environment. Go to [Delegate system and network requirements](../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-concepts/delegate-requirements.md) to review the requirements.
- **Helm CLI**: Install the [Helm CLI](https://helm.sh/docs/intro/install/) to install the Harness Helm delegate.
- **Forked example repository**: Fork the [harnesscd-example-apps](https://github.com/harness-community/harnesscd-example-apps/fork) repository through the GitHub web interface to use the Harness resource YAMLs.
- **Harness API token \(CLI or Terraform method only\)**: A token required to run the CLI or Terraform steps. Go to [creating a personal API token](../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to generate one.
* * *

### Deploy the applicationDirect link to heading(deploy-the-application)

Harness resources such as delegates, secrets, and connectors can be created at the Account, Organization, or Project scope. For simplicity, this tutorial uses Project-scoped resources throughout. If you use resources from a different scope, update the configuration accordingly when you create connectors, environments, services, and the deployment pipeline.

Go to [Organizations and projects](../../../../harness-platform/use-harness-platform/organizations-and-projects.md) to understand the Harness resource hierarchy and scopes.

You can deploy your application using either a Harness CD pipeline or a Harness GitOps workflow.

#### Deploy with a CD pipeline \{\getting-started-harness-cd-ui\}Direct link to heading(deploy-with-a-cd-pipeline-getting-started-harness-cd-ui)

Harness CD pipelines allow you to orchestrate and automate your deployment workflows and push updated application images to your target Kubernetes cluster. Pipelines allow extensive control over how you want to progress artifacts through various development, test, staging, or production clusters, when running a variety of scans and tests to ensure the quality and stability standards you and your team have defined.

You can proceed with the tutorial using either the Harness user interface \(UI\) or the command-line interface \(CLI\).

Perform the following steps to deploy your application using the Harness CD Pipeline UI:
1. Log in to [Harness Manager](https://app.harness.io/).
2. Select **Projects**, and then select **Default Project**.
3. After selecting the project, configure the core resources Harness requires to run a deployment, including a delegate, a secret, two connectors, an environment, a service, and a deployment pipeline, as explained in the following sections.

**Delegate**

You have the option to use the same delegate that you deployed during the Manifest tutorial, or to deploy a new delegate by following the steps below. However, remember to use a newly created delegate identifier when creating connectors.

Perform the following steps to set up a new delegate:
1. Log in to the [Harness UI](https://app.harness.io/). In **Project Setup**, select **Delegates**.
2. Select **Delegates**, and then select **Install delegate**. For this tutorial, install the delegate using Helm.
3. Add the Harness Helm chart repo to your local Helm registry.
4. Update the repo using the following command:
5. In the command provided, `ACCOUNT_ID`, `MANAGER_ENDPOINT`, and `DELEGATE_TOKEN` are auto-populated values that you can obtain from the delegate installation wizard. Run the install command:
6. Verify that the delegate is installed successfully and can connect to the Harness Manager.

You can also follow the [Install Harness Delegate on Kubernetes or Docker](../../../../harness-platform/troubleshooting-and-resources/tutorials/install-delegate.md) steps to install the delegate using the Terraform Helm Provider or a Kubernetes manifest.

If you plan to use your own Project, Organization, and custom names for Harness resources, update the resource YAMLs accordingly with these details.

**Secrets**

Harness offers built-in secret management for encrypted storage of sensitive information. Secrets are decrypted when needed, and only the private network-connected Harness Delegate has access to the key management system. You can also integrate your own secret manager. Go to [Harness Secret Manager Overview](../../../../harness-platform/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md) to understand secrets in Harness.

Perform the following steps to add a secret:
1. Under **Project Setup**, select **Secrets**.
2. Select **New Secret**, and then select **Text**.
3. Enter the secret name `ownappgitpat`.
4. For the secret value, paste the GitHub personal access token you saved earlier.
5. Select **Save**.

**Connectors**

Connectors in Harness enable integration with third party tools, providing authentication and operations during pipeline runtime. For instance, a GitHub connector facilitates authentication and fetching files from a GitHub repository within pipeline stages. Go to [Connectors](../../../../harness-platform/use-harness-platform/connectors.md) to explore connector how-tos.

**Set up the GitHub connector**

Perform the following steps to set up a GitHub connector:
1. Copy the contents of [github-connector.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/deploy-own-app/cd-pipeline/github-connector.yml).
2. In your Harness project in the Harness Manager, under **Project Setup**, select **Connectors**.
3. Select **Create via YAML Builder** and paste the copied YAML.
4. Replace `GITHUB_USERNAME` with your GitHub account username in the YAML \(assuming you have already forked the [harnesscd-example-apps](https://github.com/harness-community/harnesscd-example-apps/fork) repo as noted in Before you begin\).
5. In `projectIdentifier`, verify that the project identifier is correct. You can see the Id in the browser URL \(after `account`\). If it is incorrect, the Harness YAML editor will suggest the correct Id.
6. Select **Save Changes** and verify that the new connector named `ownapp_gitconnector` is successfully created.
7. Select **Connection Test** under **Connectivity Status** to ensure the connection is successful.

**Set up the Kubernetes connector**

Perform the following steps to set up a Kubernetes connector:
1. Copy the contents of [kubernetes-connector.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/deploy-own-app/cd-pipeline/kubernetes-connector.yml).
2. In your Harness project, under **Project Setup**, select **Connectors**.
3. Select **Create via YAML Builder** and paste the copied YAML.
4. Replace `DELEGATE_NAME` with the installed Delegate name. To obtain the Delegate name, navigate to **Project Setup**, and then **Delegates**.
5. Select **Save Changes** and verify that the new connector named `ownapp_k8sconnector` is successfully created.
6. Select **Connection Test** under **Connectivity Status** to verify the connection is successful.

**Environment**

Environments define the deployment location, categorized as **Production** or **Pre-Production**. Each environment includes infrastructure definitions for VMs, Kubernetes clusters, or other target infrastructures. Go to [Environments overview](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/environments/environment-overview.md) to understand environments.

Perform the following steps to set up an environment:
1. In your Harness project, select **Environments**.
2. Select **New Environment**, and then select **YAML**.
3. Copy the contents of [environment.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/deploy-own-app/cd-pipeline/environment.yml), paste it into the YAML editor, and select **Save**.
4. In your new environment, select the **Infrastructure Definitions** tab.
5. Select **Infrastructure Definition**, and then select **YAML**.
6. Copy the contents of [infrastructure-definition.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/deploy-own-app/cd-pipeline/infrastructure-definition.yml) and paste it into the YAML editor.
7. Select **Save** and verify that the environment and infrastructure definition are created successfully.

**Services**

In Harness, services represent what you deploy to an environment. You use services to configure variables, manifests, and artifacts. The **Services** dashboard provides service statistics such as deployment frequency and failure rate. Go to [Services overview](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/services-overview.md) to understand services.

Perform the following steps to set up a service:
1. In your Harness project, select **Services**.
2. Select **New Service** and enter the name `ownappservice`.
3. Select **Save**, and then select **YAML** on the **Configuration** tab.
4. Select **Edit YAML**, copy the contents of [service.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/deploy-own-app/cd-pipeline/service.yml), and paste it into the YAML editor.
5. Select **Save** and verify that the service `ownapp_service` is successfully created.

**Pipeline**

A pipeline is a comprehensive process encompassing integration, delivery, operations, testing, deployment, and monitoring. It can use CI for code building and testing, followed by CD for artifact deployment in production. A CD Pipeline is a series of stages where each stage deploys a service to an environment. Go to to understand CD pipelines.

Pick a deployment strategy from the following:

Perform the following steps to set up a pipeline with canary deployment:
1. In **Default Project**, select **Pipelines**.
2. Select **New Pipeline**.
3. Enter the name `ownapp_canary_pipeline`.
4. Select **Inline** to store the pipeline in Harness.
5. Select **Start** and, in the Pipeline Studio, toggle to **YAML** to use the YAML editor.
6. Select **Edit YAML** to enable edit mode, copy the contents of [canary-pipeline.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/deploy-own-app/cd-pipeline/canary-pipeline.yml), and paste it into the YAML editor.
7. Select **Save**.

Perform the following steps to set up a pipeline with Blue Green deployment:
1. In **Default Project**, select **Pipelines**.
2. Select **New Pipeline**.
3. Enter the name `ownapp_bluegreen_pipeline`.
4. Select **Inline** to store the pipeline in Harness.
5. Select **Start** and, in the Pipeline Studio, toggle to **YAML** to use the YAML editor.
6. Select **Edit YAML** to enable edit mode, copy the contents of [bluegreen-pipeline.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/deploy-own-app/cd-pipeline/bluegreen-pipeline.yml), and paste it into the YAML editor.
7. Select **Save**.

Perform the following steps to set up a pipeline with rolling deployment:
1. In **Default Project**, select **Pipelines**.
2. Select **New Pipeline**.
3. Enter the name `ownapp_rolling_pipeline`.
4. Select **Inline** to store the pipeline in Harness.
5. Select **Start** and, in the Pipeline Studio, toggle to **YAML** to use the YAML editor.
6. Select **Edit YAML** to enable edit mode, copy the contents of [rolling-pipeline.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/deploy-own-app/cd-pipeline/rolling-pipeline.yml), and paste it into the YAML editor.
7. Select **Save**.

Perform the following steps to install and access the Harness CLI:
1. Download and configure the Harness CLI.

a. Open Windows Powershell and run the command below to download the Harness CLI.

b. Extract the downloaded zip file and change directory to extracted file location.

c. Follow the steps below to make it accessible via terminal.

d. Restart terminal.
1. Clone the forked `harnesscd-example-apps` repo and change directory.
Replace `GITHUB_ACCOUNTNAME` with your GitHub Account name.
2. Log in to Harness from the CLI.
Replace `HARNESS_API_TOKEN` with Harness API Token that you obtained during the prerequisite section of this tutorial, and `HARNESS_ACCOUNT_ID` with your Harness account ID \(find it in the URL when logged into https://app.harness.io\).

For the pipeline to run successfully, follow all of the following steps as they are, including the naming conventions.

If you intend to use a private Git repository that hosts your manifest files, create a Harness secret containing the Git personal access token \(PAT\) with the name `ownappgitpat`. Subsequently, create a new Git connector using this secret.

**GitHub connector**
1. Replace `url` with your GitHub repo URL that hosts your manifest files in the `github-connector.yaml`.
2. Verify that the `projectIdentifier` and `orgIdentifier` are correct and the `tokenRef` value matches the Git PAT secret you created in the previous step.
3. Create the **GitHub connector** using the following CLI command:

**Kubernetes connector**

Use the same delegate that you deployed as part of the Manifest tutorial, or use the newly created delegate identifier to create the **Kubernetes connector** using the following CLI command:
1. Check the `environment.yml` file and run the following CLI command to create an **Environment** in your Harness project:
2. In the environment you created above, add an **Infrastructure Definition** using the `infrastructure-definition.yml` file. Run the CLI command to create the entity:

In Harness, services represent what you deploy to environments. You use services to configure variables, manifests, and artifacts. The **Services** dashboard provides service statistics like deployment frequency and failure rate. Go to [Services overview](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/services-overview.md) to understand services.

Verify the `service.yml` and run the following CLI command to create a **Service** in your Harness project:

Run the following CLI command for canary deployment:

You can switch to the **Visual** editor and confirm the pipeline stage and execution steps.

Run the following CLI command for blue-green deployment:

Run the following CLI command for rolling deployment:

#### Execute the deployment pipelinesDirect link to heading(execute-the-deployment-pipelines)

You can execute the pipeline deployment using any of the following:
- Manual - Start the pipeline on demand from the Harness UI whenever you want to perform a deployment.
- Automatic - Configure a trigger so the pipeline runs automatically in response to events such as Git commits, pull requests, or webhook notifications.

Every execution of a CD pipeline results in a deployment to the target environment.

**Manual deployment**

Perform the following steps to manually execute the deployment:
1. In the **Pipeline Studio**, select **Run**, and then select **Run Pipeline** to initiate the deployment.
2. Observe the execution logs as Harness deploys the workload and checks for steady state.
3. After a successful execution, you can check the deployment on your Kubernetes cluster using the following command:

**Automatic deployment**

**Using Triggers**

With [Pipeline Triggers](../../../../harness-platform/use-harness-platform/triggers.md), you can start automating your deployments based on events happening in an external system. This system could be a Source Repository, an Artifact Repository, or a third party system. Any Developer with Pipeline Create and Edit permissions can configure a trigger in Harness.

Follow the [Pipeline Triggers tutorial](../../../../harness-platform/use-harness-platform/triggers/tutorial-cd-trigger.md) to see triggers in action.

**Using API**

You can also use the [Harness API](../../../../harness-platform/use-harness-platform/automation/api/api-quickstart.md) to manage resources, view, create/edit, or delete them.

Go to the [Get started with Harness API](../../../../harness-platform/use-harness-platform/automation/api/api-quickstart.md) guide to learn how to use the API for automation.

#### Deploy with Harness GitOps \{\getting-started-harness-gitops\}Direct link to heading(deploy-with-harness-gitops-getting-started-harness-gitops)

Harness GitOps \(built on top of Argo CD\) watches the state of your application as defined in a Git repo, and can pull \(either automatically or on demand\) these changes into your Kubernetes cluster, leading to an application sync.
1. Log in to [Harness](https://app.harness.io/).
2. Select **Projects**, and then select **Default Project**.
3. Select **Deployments**, and then select **GitOps**.
4. Set up a GitOps Agent \(connects Harness to your cluster\), a Repository \(what to deploy\), a Cluster \(where to deploy it\), and an Application \(which ties the Agent, Repository, and Cluster as explained in the following sections.

**GitOps Agent**

You have the option to use the same agent that you deployed during the Manifest tutorial, or to deploy a new agent by following the steps below. However, remember to use a newly created agent identifier when creating repositories and clusters.

Perform the following steps to set up a GitOps Agent:
1. Select **Settings**, and then select **GitOps Agents**.
2. Select **New GitOps Agent**.
3. In **Do you have any existing Argo CD instances?**, select **Yes** if you already have an Argo CD instance, else select **No** to install the **Harness GitOps Agent**.

Perform the following steps:
1. Select **Start**.
2. In **Name**, enter the name for the new Agent `ownappagent`.
3. In **Namespace**, enter the namespace where you want to install the Harness GitOps Agent. Typically, this is the target namespace for your deployment. For this tutorial, use the `default` namespace to install the Agent and deploy applications.
4. Select **Continue**. The **Review YAML** settings appear. This is the manifest YAML for the Harness GitOps Agent. You will download this YAML file and run it in your Harness GitOps Agent cluster.
5. Select **Continue** and verify the Agent is successfully installed and can connect to Harness Manager.
1. Select **Start**.
2. In **Name**, enter the name for the existing Argo CD project.
3. In **Namespace**, enter the namespace where you want to install the Harness GitOps Agent. Typically, this is the target namespace for your deployment.
4. Select **Next**. The **Review YAML** settings appear. This is the manifest YAML for the Harness GitOps Agent. You will download this YAML file and run it in your Harness GitOps Agent cluster.
5. Once you have installed the Agent, Harness will start importing all the entities from the existing Argo CD Project.

**Repositories**

A Harness GitOps repository contains the declarative description of a desired state. The declarative description can be in Kubernetes manifests, Helm Chart, Kustomize manifests, and so on.

Perform the following steps to add a repository:
1. Select **Settings**, and then select **Repositories**.
2. Select **New Repository**.
3. Select **Git** and enter the following details:
  1. In **Repository**, enter the name `ownapp_repo`.
  2. In **GitOps Agent**, select the Agent that you installed in your cluster and select **Apply**.
  3. In **Git Repository URL**, enter `https://github.com/microservices-demo/microservices-demo`.
4. Select **Continue** and choose **Specify Credentials For Repository**.
  1. In **Connection Type**, select **HTTPS**.
  2. In **Authentication**, select **Anonymous \(no credentials required\)**.
  3. Select **Save & Continue** and wait for Harness to verify the connection.
  4. Select **Finish**.

**Clusters**

A Harness GitOps Cluster is the target deployment cluster that is compared to the desired state. Clusters are synced with the source manifests you add as GitOps Repositories.

Perform the following steps to add a new cluster:
1. Select **Settings**, and then select **Clusters**.
2. Select **New Cluster**.
3. In **Name**, enter a name for the cluster: `ownapp_cluster`.
4. In **GitOps Agent**, select the Agent you installed in your cluster, and then select **Apply**.
5. Select **Continue** and select **Use the credentials of a specific Harness GitOps Agent**.
6. Select **Save & Continue** and wait for Harness to verify the connection.
7. Select **Finish**.

**Applications**

GitOps Applications are how you manage GitOps operations for a given desired state and its live instantiation.

A GitOps Application collects the Repository \(**what you want to deploy**\), Cluster \(**where you want to deploy**\), and Agent \(**how you want to deploy**\). You define these entities and then select them when you set up your Application.

Perform the following steps to add a new application:
1. Select **Applications**, and then select **New Application**.
2. Enter the **Application Name**: `sockshop`.
3. In **GitOps Agent**, select the Agent that you installed in your cluster and select **Apply**.
4. Select **New Service** and toggle to **YAML** to use the YAML editor.
5. Select **Edit YAML**, paste the following, and then select **Save**.
**FEATURE FLAG:**`CDS_GITOPS_MERGE_K8S_SERVICES`
When the feature flag `CDS_GITOPS_MERGE_K8S_SERVICES` is enabled, the same service can be used in both CD stages and GitOps stages. You are responsible for populating the relevant fields in the service definition for your use case \(for example, a Release Repository for the Update Release Repo step, or an App Set Reference for Fetch Linked Apps\). Contact [Harness Support](mailto:support@harness.io) to enable the feature flag.
6. Select **New Environment** and toggle to **YAML** to use the YAML editor.
7. Select **Edit YAML**, paste the following, and then select **Save**.
8. Select **Continue**, keep the **Sync Policy** settings as is, and then select **Continue**.
9. In **Repository URL**, select the **Repository** you created earlier, and then select **Apply**.
10. Select `master` as the **Target Revision**, type `deploy/kubernetes` in the **Path**, and then click **Enter**.
11. Select **Continue** and select the **Cluster** created in the above steps.
12. In **Namespace**, enter the target namespace for Harness GitOps to sync the application. Enter `default` and select **Finish**.

**Synchronize the application**

After setting up the GitOps workflow, you can synchronize the application with your Kubernetes setup.
1. Select **Sync**, check the Application details, and then select **Synchronize** to initiate the deployment.
2. After a successful execution, you can check the deployment on your Kubernetes cluster using the following command:
3. Sock Shop is accessible via the master and any of the node URLs on port `30001`.

A successful application sync displays the status tree under **Resource View**.

Harness offers a [Terraform Provider](https://registry.terraform.io/providers/harness/harness/latest/docs) to help you declaratively manage Harness GitOps entities alongside your application and cluster resources. These steps walk through using Terraform to create and install the GitOps agent, define related Harness entities, and deploy a sample application to your cluster.

Before proceeding:
1. Generate a .
2. Make sure [Terraform](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/install-cli) is installed on a computer that can connect to your cluster.

**Harness Terraform Provider**

A Terraform Provider is a plugin that allows Terraform to define and manage resources using a particular software API. In this tutorial, these resources will be Harness entities.

Perform the following steps to set up the Harness Terraform Provider:
1. Clone or download the Harness [gitops-terraform-onboarding](https://github.com/harness-community/gitops-terraform-onboarding) project.
2. Initialize the Terraform configuration. This step will also install the Harness provider plugin.

**Input variables**

A Terraform module is a collection of files that define the desired state to be enforced by Terraform. These files normally have the `.tf` extension.
1. Open `terraform.tfvars`. This file contains example values for the Harness entities that will be created.
2. In `terraform.tfvars`, change the value of `repo_url` to the `https://github.com/microservices-demo/microservices-demo/` repository or to your own app repo. You can keep the other variable values as they are or rename them to suit your environment.
3. Set `account_id` and `harness_api_token` as Terraform environment variables. Your Account ID can be found in the URL after `account/` when you are logged into `app.harness.io`.

Never store your Harness API Key in a plain text configuration file or in version control. Use an environment variable or a dedicated secrets manager.

**Terraform module**
1. Open `agent.tf`. This file defines the GitOps agent in Harness and then deploys the agent manifest to your cluster. The agent is created using the `harness_platform_gitops_agent` resource.
If you have an *existing* Argo CD instance, change the `type` argument to `CONNECTED_ARGO_PROVIDER`. Otherwise leave as is.
2. If you have made changes to any configuration files, verify the syntax is still valid.
3. Preview the changes Terraform will make in Harness and your cluster.
4. Apply the Terraform configuration to create the Harness and cluster resources. Type `yes` to confirm when prompted.
Observe the output of `terraform apply` as your resources are created. It may take a few minutes for all the resources to be provisioned.

**Verify GitOps deployment**

Perform the following steps to verify the GitOps deployment:
1. Log in to the [Harness App](https://app.harness.io/). Select **Deployments**, then **GitOps**.
2. Select **Settings**, and then select **GitOps Agents**. Verify your GitOps agent is listed and displays a HEALTHY health status.
3. Navigate back to **Settings**, and then select **Repositories**. Verify your `harnesscd-example-apps` repo is listed with Active connectivity status.
4. Navigate back to **Settings**, and then select **Clusters**. Verify your cluster with its associated GitOps agent is listed with Active connectivity status.
5. Select **Application** from the top right of the page. Select the `sockshop` application. This is the application deployed from the `microservices-demo/microservices-demo/` repo.
6. Select **Resource View** to see the cluster resources that have been deployed. A successful Application sync will display the status tree.
7. Return to a local command line. Confirm you can see the GitOps agent and guestbook application resources in your cluster.
8. To access the Sockshop application deployed via Harness GitOps, you can check the deployment on your Kubernetes cluster using the following command:
Sock Shop is accessible via the master and any of the node URLs on port `30001`.

**Cleaning up**

If you no longer need the resources created in this tutorial, run the following command to delete the GitOps agent and associated Harness entities.

Since deleting the Sockshop application in Harness does not delete the deployed cluster resources themselves, you will need to manually remove the Kubernetes deployment.
1. Go to [Install and configure the Harness CLI](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9/use-harness-platform/automation/cli/install) to set up the CLI.
2. Clone the Forked `harnesscd-example-apps` repo and change directory.
Replace `GITHUB_ACCOUNTNAME` with your GitHub Account name.
1. Select **No**, and then select **Start**.
2. In **Name**, enter the name for the new Agent `ownappagent`.
3. In **Namespace**, enter the namespace where you want to install the Harness GitOps Agent. Typically, this is the target namespace for your deployment. For this tutorial, use the `default` namespace to install the Agent and deploy applications.
4. Select **Continue**. The **Review YAML** settings appear. This is the manifest YAML for the Harness GitOps Agent. You will download this YAML file and run it in your Harness GitOps Agent cluster.
5. Select **Continue** and verify the Agent is successfully installed and can connect to Harness Manager.
1. Select **Yes**, and then select **Start**.
2. In **Name**, enter the name for the existing Argo CD project.
3. In **Namespace**, enter the namespace where you want to install the Harness GitOps Agent. Typically, this is the target namespace for your deployment.
4. Select **Next**. The **Review YAML** settings appear. This is the manifest YAML for the Harness GitOps Agent. You will download this YAML file and run it in your Harness GitOps Agent cluster.
5. Once you have installed the Agent, Harness will start importing all the entities from the existing Argo CD Project.

Before proceeding, store the Agent Identifier value as an environment variable for use in the subsequent commands:

Replace `GITOPS_AGENT_IDENTIFIER` with GitOps Agent Identifier.

Create a **GitOps Repository** using the following CLI command:

If you intend to use a private Git repository that hosts your manifest files, create a Harness secret containing the Git personal access token \(PAT\). Subsequently, create a new GitOps Repository pointing to your private repo.

Create a **GitOps Cluster** using the following CLI command:

Create a **GitOps Application** using the following CLI command:

To deploy your own app, modify `repoURL` and `path` in the `application.yml`.
1. Navigate to **Harness UI > Default Project > GitOps > Applications**, and then select **gitops-application**. Select **Sync**, followed by **Synchronize** to kick off the application deployment.
2. Observe the Sync state as Harness synchronizes the workload under the **Resource View** tab.
3. After a successful execution, you can check the deployment on your Kubernetes cluster using the following command:
4. Sock Shop is accessible via the master and any of the node URLs on port `30001`.
* * *

### Next stepsDirect link to heading(next-steps)

You have deployed your own microservice application with Harness CD and GitOps.

Continue your learning journey with the following:
- [Pipeline triggers](../../../../harness-platform/use-harness-platform/triggers/tutorial-cd-trigger.md): Run your pipeline automatically in response to Git events.
- [Harness GitOps ApplicationSet and PR Pipeline Tutorial](../../../../continuous-delivery/use-gitops/applicationsets/harness-git-ops-application-set-tutorial.md): Create a GitOps ApplicationSet and PR pipeline.

| [Previous Deploy with Manifest](../../../../continuous-delivery/troubleshooting-and-resources/tutorials/kubernetes-container-deployments/manifest.md) | [Next Verify with Prometheus](../../../../continuous-delivery/troubleshooting-and-resources/tutorials/kubernetes-container-deployments/prometheus.md) |

Last updated 4 days ago

Was this helpful?
```
helm repo add harness-delegate https://app.harness.io/storage/harness-download/delegate-helm-chart/
```
```
helm repo update harness-delegate
```
```bash
helm upgrade -i helm-delegate --namespace harness-delegate-ng --create-namespace \
harness-delegate/harness-delegate-ng \

 --set delegateName=helm-delegate \

 --set accountId=ACCOUNT_ID \

 --set managerEndpoint=MANAGER_ENDPOINT \

 --set delegateDockerImage=harness/delegate:24.12.84702 \

 --set replicas=1 --set upgrader.enabled=true \

 --set delegateToken=DELEGATE_TOKEN
```
```bash
curl -LO https://github.com/harness/harness-cli/releases/download/v0.0.25-Preview/harness-v0.0.25-Preview-darwin-amd64.tar.gz
tar -xvf harness-v0.0.25-Preview-darwin-amd64.tar.gz
export PATH="$(pwd):$PATH"
echo 'export PATH="'$(pwd)':$PATH"' >> ~/.bash_profile
source ~/.bash_profile
harness --version
```
```bash
curl -LO https://github.com/harness/harness-cli/releases/download/v0.0.25-Preview/harness-v0.0.25-Preview-linux-arm64.tar.gz
tar -xvf harness-v0.0.25-Preview-linux-arm64.tar.gz
```
```bash
curl -LO https://github.com/harness/harness-cli/releases/download/v0.0.25-Preview/harness-v0.0.25-Preview-linux-amd64.tar.gz
tar -xvf harness-v0.0.25-Preview-linux-amd64.tar.gz
```
```bash
Invoke-WebRequest -Uri https://github.com/harness/harness-cli/releases/download/v0.0.25-Preview/harness-v0.0.25-Preview-windows-amd64.zip -OutFile ./harness.zip
```
```powershell
$currentPath = Get-Location
[Environment]::SetEnvironmentVariable("PATH", "$env:PATH;$currentPath", [EnvironmentVariableTarget]::Machine)
```
```
git clone https://github.com/GITHUB_ACCOUNTNAME/harnesscd-example-apps.git
cd harnesscd-example-apps/deploy-own-app/cd-pipeline
```
```bash
harness login --api-key HARNESS_API_TOKEN --account-id HARNESS_ACCOUNT_ID
```
--set delegateDockerImage=harness/delegate:23.03.78904 \

--set replicas=1 --set upgrader.enabled=false \

```bash
harness connector --file github-connector.yml apply --git-user <YOUR GITHUB USERNAME>
```
```bash
harness connector --file kubernetes-connector.yml apply --delegate-name DELEGATE_IDENTIFIER
```
```bash
harness environment --file environment.yml apply
```
```bash
harness infrastructure --file infrastructure-definition.yml apply
```
```bash
harness service -file service.yml apply
```
```bash
harness pipeline --file canary-pipeline.yml apply
```
```bash
harness pipeline --file bluegreen-pipeline.yml apply
```
```bash
harness pipeline --file rolling-pipeline.yml apply
```
```bash
kubectl get pods -n harness-delegate-ng
```
```bash
kubectl apply -f gitops-agent.yml -n default
```
```
service:
 name: ownapp_service
 identifier: ownappservice
 serviceDefinition:
  type: Kubernetes
  spec: {}
 gitOpsEnabled: true
```
```
environment:
 name: ownapp_env
 identifier: ownappenv
 description: ""
 tags: {}
 type: PreProduction
 orgIdentifier: default
 projectIdentifier: default_project
 variables: []
```
```bash
kubectl get pods -n sock-shop
```
```
git clone https://github.com/harness-community/gitops-terraform-onboarding.git
cd gitops-terraform-onboarding/
```
```
terraform init
```
```
project_id      = "default_project"
org_id        = "default"
agent_identifier   = "ownappagent"
agent_name      = "ownappagent"
agent_namespace    = "default"
repo_identifier    = "ownapprepo"
repo_name       = "ownapprepo"
repo_url       = "https://github.com/microservices-demo/microservices-demo/"
cluster_identifier  = "ownappcluster"
cluster_name     = "ownappcluster"
env_name       = "ownappenv"
service_name     = "ownappservice"
```
```
export TF_VAR_account_id="123abcXXXXXXXX"
export TF_VAR_harness_api_token="pat.abc123xxxxxxxxxx…"
```
```
resource "harness_platform_gitops_agent" "gitops_agent" {
 identifier = var.agent_identifier
 account_id = var.account_id
 project_id = var.project_id
 org_id   = var.org_id
 name    = var.agent_name
 type    = "MANAGED_ARGO_PROVIDER"
 metadata {
  namespace     = var.agent_namespace
  high_availability = false
 }
}
```
```
terraform validate
```
```
terraform plan
```
```
terraform apply
```
```bash
kubectl get deployment -n default
kubectl get svc -n default
kubectl get pods -n default
```
```
terraform destroy
```
```
git clone https://github.com/GITHUB_ACCOUNTNAME/harnesscd-example-apps.git
cd harnesscd-example-apps/deploy-own-app/gitops
```
```
export AGENT_NAME=GITOPS_AGENT_IDENTIFIER
```
```bash
harness gitops-repository --file deploy-own-app/gitops/repository.yml apply --agent-identifier $AGENT_NAME
```
```bash
harness gitops-cluster --file deploy-own-app/gitops/cluster.yml apply --agent-identifier $AGENT_NAME
```
```bash
harness gitops-application --file deploy-own-app/gitops/application.yml apply --agent-identifier $AGENT_NAME
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic explains how to deploy your own microservice application with Harness Continuous Delivery \(CD\). It continues from the [Kubernetes Manifest tutorial](../../../../continuous-delivery/troubleshooting-and-resources/tutorials/kubernetes-container-deployments/manifest.md), which deploys the Guestbook sample application.

Harness CD offers two ways to deploy your application:
- : You build a Harness pipeline that deploys your application to your target cluster.
- : You install a Harness GitOps Agent, connect it to your Git repo and target cluster, and let Harness \(using Argo CD\) sync the desired state from Git into your cluster.

[Sign up](https://app.harness.io/auth/#/signup/?module=cd&utm_source=website&utm_medium=harness-developer-hub&utm_campaign=cd-plg&utm_content=tutorials-cd-kubernetes-manifest) today to get started with Harness CD.