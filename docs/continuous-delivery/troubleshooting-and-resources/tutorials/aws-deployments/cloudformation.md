---
title: "cloudformation"
path: /continuous-delivery/troubleshooting-and-resources/tutorials/aws-deployments/cloudformation.md
depth: 4
in_degree: 4
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to provision an EKS cluster with the CloudFormation **Create Stack** step in a **Custom stage**
- How to configure Harness secrets, connectors, a delegate, an environment, and a service for the tutorial
- How to roll back provisioned infrastructure with the CloudFormation **Rollback Stack** step

[Sign up today to unleash the potential of intelligent Harness CD](https://app.harness.io/auth/#/signup/?module=cd&utm_source=website&utm_medium=harness-developer-hub&utm_campaign=cd-plg&utm_content=tutorials-cd-provision-cloudformation).

## Provision with CloudFormation Create StackDirect link to heading(provision-with-cloudformation-create-stack)

This section provisions resources in a **Custom stage** using the CloudFormation **Create Stack** step.

### Before you beginDirect link to heading(before-you-begin)

Verify that you have the following:
1. **A Kubernetes cluster** in CloudFormation: Create a **stack** in CloudFormation to provision an **EKS cluster** to be used as **deployment infrastructure**.
2. **A GitHub personal access token with the repo scope**. Go to the GitHub documentation on [creating a personal access token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).
3. Fork the [**harnesscd-example-apps**](https://github.com/harness-community/harnesscd-example-apps/fork) repository through the GitHub website, which contains the **CF template** file.
4. A functioning **Harness pipeline** that deploys an application on your cluster using a manifest. Go to this [get started tutorial](../../../../continuous-delivery/troubleshooting-and-resources/tutorials/kubernetes-container-deployments/manifest.md) to set it up.

### Harness project setupDirect link to heading(get-started)

Complete the following steps:
1. Log into [Harness](https://app.harness.io/).
2. Select **Projects**, and then select **Default Project**.

### SecretsDirect link to heading(secrets)
1. Under **Project Setup**, select **Secrets**.
  - Select **New Secret**, and then select **Text**.
  - Enter the secret name `harness_gitpat`.
  - For the secret value, paste the GitHub personal access token you saved earlier.
  - Select **Save**.

### AWS connectorDirect link to heading(aws-connector)
1. Copy the contents of [aws-connector.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/cloudformation/aws-connector.yml).
2. In your Harness project in the Harness Manager, under **Project Setup**, select **Connectors**.
3. Select **Create via YAML Builder** and paste the copied YAML.
4. Replace the `accessKey` placeholder with the [AWS access key](https://docs.aws.amazon.com/powershell/v5/userguide/creds-idc.md) for the AWS user you created \(with the required policies\).
5. Add the permanent secret key in `secretKeyRef`.
6. This tutorial assumes the `region` for the secret key is `us-east-1`. Replace it with the appropriate region.
7. Add an active delegate under the `delegateSelectors`.
8. In `projectIdentifier`, replace the project identifier with yours, for example, `default`.
9. Select **Save Changes** and verify that the new connector named **harness\_awsconnector** is successfully created.
10. Finally, select **Connection Test** under **Connectivity Status** to ensure the connection is successful.

### GitHub connectorDirect link to heading(github-connector)

If you already have a Git connector that gives access to your forked [harnesscd-example-apps](https://github.com/harness-community/harnesscd-example-apps) repo, then proceed to creating a pipeline directly.
1. Create the **GitHub connector**.
  - Copy the contents of [github-connector.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/guestbook/harnesscd-pipeline/github-connector.yml).
  - In your Harness project in the Harness Manager, under **Project Setup**, select **Connectors**.
  - Select **Create via YAML Builder** and paste the copied YAML.
  - Assuming you have already forked the [harnesscd-example-apps](https://github.com/harness-community/harnesscd-example-apps/fork) repository mentioned earlier, replace **GITHUB\_USERNAME** with your GitHub account username in the YAML.
  - In `projectIdentifier`, verify that the project identifier is correct. You can see the Id in the browser URL \(after `account`\). If it is incorrect, the Harness YAML editor will suggest the correct Id.
  - Select **Save Changes** and verify that the new connector named **harness\_gitconnector** is successfully created.
  - Finally, select **Connection Test** under **Connectivity Status** to ensure the connection is successful.

### Create pipeline with custom stageDirect link to heading(create-pipeline-with-custom-stage)
1. In **Default Project**, select **Pipelines**.
  - Select **New Pipeline** or **Create a Pipeline**.
  - Enter the name `cf_provisioned_pipeline`.
  - Select **Inline** to store the pipeline in Harness.
  - Select **Start**.
2. In the pipeline studio, in **Select Stage Type**, select **Custom Stage**.
3. Name the stage `infra-provision` and select **Set Up Stage**.
4. Select **Add Step**, and select **CloudFormation Create Stack**.

### CloudFormation Create Stack stepDirect link to heading(cloudformation-create-stack-step)
1. Under **Step Parameters**, add the **Provision Identifier** as `demoprovision`.
2. Add the **AWS Connector** you created before and add the region for which your connector has permission to create the CloudFormation Stack.
3. Assuming you have already forked the **harness-cd-example** apps repo and have a functional GitHub connector, use the same connector to add the template file in the file store.
4. Select the **Git Fetch type** as `Latest from Branch`, add the **Branch** as `main`, set the **Template File Path** as `cloudformation/cf_template.yaml`, and select **Submit**.
5. Enter the **Stack Name** as `harness-provisoned-stack` and select **Apply Changes**.
6. Select **Save**, and then select **Run** to run the pipeline.

Go to the AWS Management Console for CloudFormation to verify that the new CloudFormation stack is created.

## Rollback provisioned infrastructure with the CloudFormation Rollback stepDirect link to heading(rollback-provisioned-infrastructure-with-the-cloudformation-rollback-step)

This section rolls back infrastructure using the **CloudFormation Rollback Stack** step in the **Rollback** section of your Deploy stage.

This section continues the previous section, which uses the **Create Stack** step in a **Custom stage**.

### Before you begin for rollbackDirect link to heading(before-you-begin-for-rollback)
1. You have a working Kubernetes cluster that will be used as the deployment infrastructure. Go to the previous section to provision it using CloudFormation.

### Harness CD setupDirect link to heading(getting-started-with-harness-cd)
1. Log into [Harness](https://app.harness.io/).
2. Select **Projects**, and then select the **Default Project** where you created the pipeline `cf_provisioned_pipeline` \(in the previous section\).
3. Create the following resources for the pipeline.

### DelegateDirect link to heading(delegate)
1. Under **Project Setup**, select **Delegates**.
  - Select **Tokens**.
   - Select **New Token**.
   - Name the token `delegate_token`.
   - Select **Apply**.
   - Copy the token value using the copy icon and store it somewhere.
   - Select **Close**.
  - Select **Delegates**.
   - Select **New Delegate**.
This tutorial shows how to install a delegate using Helm.
   - Add the Harness Helm chart repo to your local Helm registry using the following command.
   - Update the repo using the following command.
   - In the command provided, `ACCOUNT_ID` and `MANAGER_ENDPOINT` are auto-populated values that you can obtain from the delegate installation wizard.
   - Replace **DELEGATE\_TOKEN** in the following command with the token that you copied earlier, and then install the delegate.
   - Select **Verify** to verify that the delegate is installed successfully and can connect to the Harness Manager.

For more information on installing the delegate using the Harness Terraform Provider or a Kubernetes manifest, go to [Install Harness Delegate on Kubernetes or Docker](../../../../docs/platform/delegates/install-delegates/install-harness-delegate-on-kubernetes-or-docker.md).

### Secrets for rollbackDirect link to heading(secrets-for-rollback)

### ConnectorsDirect link to heading(connectors)

This tutorial uses the same EKS cluster that you provisioned in the **Provision with CloudFormation Create Stack** section.
1. Create the **Kubernetes connector**.
  - Copy the contents of [kubernetes-connector.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/guestbook/harnesscd-pipeline/kubernetes-connector.yml).
  - In your Harness project, under **Project Setup**, select **Connectors**.
  - Select **Create via YAML Builder** and paste the copied YAML.
  - Replace **DELEGATE\_NAME** with the installed delegate name. To obtain the delegate name, go to **Project Setup**, and then select **Delegates**.
  - Select **Save Changes** and verify that the new connector named **harness\_k8sconnector** is successfully created.
  - Finally, select **Connection Test** under **Connectivity Status** to verify the connection is successful.

### EnvironmentDirect link to heading(environment)
1. In your Harness project, select **Environments**.
  - Select **New Environment**, and then select **YAML**.
  - Copy the contents of [environment.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/guestbook/harnesscd-pipeline/environment.yml), paste it into the YAML editor, and select **Save**.
  - In your new environment, select the **Infrastructure Definitions** tab.
  - Select **Infrastructure Definition**, and then select **YAML**.
  - Copy the contents of [infrastructure-definition.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/guestbook/harnesscd-pipeline/infrastructure-definition.yml) and paste it into the YAML editor.
  - Select **Save** and verify that the environment and infrastructure definition are created successfully.

### ServicesDirect link to heading(services)
1. In your Harness project, select **Services**.
  - Select **New Service**.
  - Enter the name `harnessguestbook`.
  - Select **Save**, and then **YAML** \(on the **Configuration** tab\).
  - Select **Edit YAML**, copy the contents of [service.yml](https://github.com/harness-community/harnesscd-example-apps/blob/master/guestbook/harnesscd-pipeline/service.yml), and paste it into the YAML editor.
  - Select **Save**, and verify that the service **harness\_guestbook** is successfully created.

### Deploy stage and rollback the infrastructureDirect link to heading(deploy-stage-and-rollback-the-infrastructure)
1. In the `cf_provisioned_pipeline` you already created, add a new **stage** after the `infra_provision` Custom stage and, in **Select Stage Type**, select **Deploy**.
2. In the **Select Service** dropdown, select `harness_guestbook` and select **Continue**.
3. Specify the environment as `harnessdevenv` and select the infrastructure `harness_k8sinfra`.
4. Select **Continue**.
5. For the execution type, select the **Canary** strategy.
6. Select **Add Step**, and add the **CloudFormation Rollback** step.
7. In **Provisioner Identifier**, enter `demoprovision` and select **Apply Changes**.
8. Select **Save**, and then select **Run** to run the pipeline.

## Next stepsDirect link to heading(next-steps)
- Go to [CloudFormation provisioning with Harness](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/cloud-formation-provisioning-with-harness.md) to learn more about CloudFormation provisioning.
- Go to [Roll back provisioned infrastructure with the CloudFormation Rollback step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/cloudformation-infra/rollback-provisioned-infra-with-the-cloud-formation-rollback-step.md) to configure rollback in more detail.

| [Previous Deploy to AWS VMs](../../../../continuous-delivery/troubleshooting-and-resources/tutorials/aws-deployments/aws.md) | [Next Azure Deployments](../../../../continuous-delivery/troubleshooting-and-resources/tutorials/azure-deployments.md) |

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

 --set delegateDockerImage=harness/delegate:23.03.78904 \

 --set replicas=1 --set upgrader.enabled=false \

 --set delegateToken=DELEGATE_TOKEN
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This tutorial focuses on the usage of [AWS CloudFormation](https://aws.amazon.com/cloudformation/) as an infrastructure-as-code tool to provision Harness infrastructure within a Harness pipeline.