---
title: "aws-cdk-provisioning"
path: /continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/aws-cdk-provisioning.md
depth: 4
in_degree: 4
out_degree: 11
images_b64: 5
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How the runs your CDK steps.
- How to satisfy the and .
- How to , from the step group and image through Git Clone, dependency installation, optional Bootstrap, Diff, Synth, and Deploy.
- How to provisioned stacks and a failed deployment.
- How to configure the and common issues.
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you begin, make sure you have the following:
- **Harness account with Continuous Delivery module enabled**: You need access to Harness with the CD module entitled on your account. Go to [Getting started with Harness Platform](../../../../harness-platform/new-to-harness-platform/get-started.md) to set up your account.
- **Pipeline permissions**: You need **View**, **Create/Edit**, and **Execute** permissions for . An administrator must assign you a role that includes these permissions. Go to [RBAC in Harness](../../../../harness-platform/use-harness-platform/platform-access-control/configure-rbac.md) and [Manage roles](../../../../harness-platform/use-harness-platform/platform-access-control/add-manage-roles.md) to configure roles and permissions.
- **Environment permissions**: You need **View/Create**, **Edit**, **Access**, and **Delete** permissions for .
- **AWS account access**: You need access to an AWS account where CDK will provision infrastructure. The AWS CDK CLI must be able to authenticate with the desired AWS account and have the necessary permissions for provisioning. You can set access keys, secret keys, and region as environment variables or let the CDK CLI inherit the IAM role from the EKS cluster where the containerized steps run. If the step group infrastructure points to EKS, a Kubernetes ServiceAccount can be set in the step group **Service Account Name** field. This way all containers created in that step group inherit the IAM role permissions of the corresponding ServiceAccount. Go to [IAM roles for service accounts](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.md) to configure service account permissions.
- **Kubernetes cluster for containerized step groups**: AWS CDK steps run in containerized step groups, which require a Kubernetes cluster and namespace. You need a Harness Kubernetes Cluster connector configured for the cluster that will serve as the runtime infrastructure. Go to [Kubernetes Cluster connector settings reference](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/kubernetes-cluster-connector-settings-reference.md) to configure the Kubernetes connector.
- **Git repository containing CDK application**: You need a Git repository with your CDK application code. The CDK app defines the infrastructure resources to provision. Go to [Git connector settings reference](../../../../harness-platform/use-harness-platform/connectors/code-repositories/git-connector-settings-reference.md) to configure the Git connector.
- **Docker registry access \(optional\)**: Harness provides pre-built CDK plugin images on Docker Hub. If you want to use custom images, you need access to a Docker registry. Go to [Docker connector settings reference](../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/docker-registry-connector-settings-reference.md) to configure a Docker connector.
- **Delegate version**: AWS OIDC connectors are supported for CDK deployments starting with delegate version 85900 or later.
* * *

## Prepare the AWS environmentDirect link to heading(prepare-the-aws-environment)

CDK requires AWS environments to be bootstrapped before first use. Bootstrapping provisions the AWS resources \(such as the `CDKToolkit` CloudFormation stack\) that CDK needs to deploy into a specific account and region.

To check whether an account and region are already bootstrapped, run the following command in the AWS CLI:

The command returns one of two results:
- If the command returns stack details, the environment is bootstrapped and you can skip the Bootstrap step.
- If it returns an error that the stack does not exist, add the to your pipeline, or bootstrap manually.

Go to [Bootstrap your AWS environment](https://docs.aws.amazon.com/cdk/v2/guide/cli.md#cli-bootstrap) to bootstrap the environment.
* * *

## How AWS CDK provisioning worksDirect link to heading(how-aws-cdk-provisioning-works)

AWS CDK steps in Harness stages run inside a containerized step group. The steps cannot be selected outside of a containerized step group. Go to [Containerize step groups](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/containerized-steps/containerized-step-groups.md) to learn about containerized step settings.

The step group contains the Harness connector to a Kubernetes cluster and namespace hosted in your environment. When the pipeline runs, the step group creates a container inside the cluster. Inside the container, a pod is created for each step in the step group using the image you provide in the step. The steps share a common disk space and can reference the same paths.

The Harness AWS CDK steps map to the AWS CDK toolkit `cdk` commands and typically run in the logical order of those commands. Go to [AWS CDK Toolkit \(cdk command\)](https://docs.aws.amazon.com/cdk/v2/guide/cli.md) to review the CDK CLI commands.

![][img-1]

AWS CDK step group in the Execution tab showing the Git Clone, CDK Bootstrap, CDK Diff, CDK Synthesize, CDK Deploy, and CDK Destroy steps in order

The following video demonstrates AWS CDK provisioning in Harness:

The following AWS CDK steps run in the typical provisioning sequence:
1. **Git Clone step**: Clones the CDK application repository into the CD stage workspace, giving subsequent steps access to the code, scripts, and configuration.
2. **AWS CDK Bootstrap step \(optional\)**: Runs `cdk bootstrap` to set up the AWS resources CDK needs in a specific account and region. Run once per account and region. Skip this step if the environment is already bootstrapped.
3. **AWS CDK Diff step**: Runs `cdk diff` to compare the specified stack and its dependencies with the deployed stacks.
4. **AWS CDK Synth step**: Runs `cdk synthesize` to generate the CloudFormation template for one or more stacks.
5. **AWS CDK Deploy step**: Runs `cdk deploy` to deploy the infrastructure defined in the CDK application to the AWS account.

Two more steps handle post-deployment operations and are not part of the normal provisioning sequence:
- **AWS CDK Destroy step \(optional\)**: Runs `cdk destroy` to delete CloudFormation stacks previously created by the application.
- **AWS CDK rollback steps**: Restore the Git revision from the last successful deployment and roll the provisioned resources back to their last successful state.
* * *

## Build the AWS CDK pipelineDirect link to heading(build-the-aws-cdk-pipeline)

Build the pipeline by creating a containerized step group and then adding the CDK steps inside it, in the order they run:

Bootstrap is required only if the target AWS account and region have not already been bootstrapped. Go to to bootstrap the AWS environment before running the pipeline.

Each of the following sections adds one part of this structure.

**Where do the CDK steps go?**
- **Ad hoc provisioning**: Use a Custom stage and add the containerized step group under **Execution**.
- **Dynamic provisioning**: Use a Deploy stage, select **AWS CDK** as the provisioner from the **Environment** configuration, and add the provisioning steps there.

The individual CDK step settings are the same in both modes unless noted otherwise. The following sections focus on building the CDK flow manually.

### Create the containerized step groupDirect link to heading(create-the-containerized-step-group)

AWS CDK steps run inside a containerized step group. The step group connects to a Kubernetes cluster and namespace, creates a container in that cluster when the pipeline runs, and starts a pod for each step using the image you provide. The steps share a common disk space so later steps can access files that earlier steps produced.

Perform the following steps to create the step group:
1. In the stage **Execution** \(ad hoc\) or **Environment** \(dynamic\) section, select **Add Step**, then select **Add Step Group**.
2. Enable **Enable container based execution**.
3. In **Kubernetes Cluster**, select the Harness Kubernetes Cluster connector for the runtime infrastructure.
4. In **Namespace**, enter the namespace to run the step pods in, for example `aws-cdk`.
5. Save the step group. Add the CDK steps inside it in the following sections.

Step group YAML

### Choose the CDK plugin imageDirect link to heading(choose-the-cdk-plugin-image)

Each CDK step is containerized. In the **Container Registry** and **Image** settings of every CDK step, provide a Harness connector to a container registry and an image for the pod the step uses.

Harness provides the `aws-cdk-plugin` base image and custom images for different runtimes \(Java, .NET, Python, Go, and others\) on the Docker Hub registry [aws-cdk-plugin](https://hub.docker.com/r/harness/aws-cdk-plugin/tags). Choose an image using the following rule:
- **CDK app in Node.js or TypeScript**: Use the base image \(for example, `harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-arm64`\). The base image already includes Node.js, JavaScript, and the CDK CLI.
- **CDK app in Java, .NET, Python, or Go**: Use the language-specific image \(for example, `harness/aws-cdk-plugin:1.3.0-java-linux-arm64`\). Each includes the language runtime and the CDK CLI.
- **Custom runtime or newer CDK version**: Build your own image from a Harness base image. Do not override the entry point. Go to [Build your own CDK image](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/cdk-image-build.md) to create a custom CDK plugin image.

If you are uncertain, start with the base or language-specific image. To pin a specific tag, expand the following reference for example tags by runtime.

Example image tags by runtime

Version numbers are examples only. Check the Docker Hub links for the current tags.

**Runtime**

**Example base image**

**Example unified pipeline image**

**CDK version**

dotnet

[`harness/aws-cdk-plugin:1.4.0-2.1027.0-dotnet-linux-arm64`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.4.0-2.1027.0-dotnet-linux-arm64/images/sha256-6fc6bc95619746bb5e61b7351baf7e984b4fff2f971742944598b022003f1545)

[`harness/aws-cdk-plugin:1.4.0-2.1027.0-dotnet-linux-arm64-unified`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.4.0-2.1027.0-dotnet-linux-arm64-unified/images/sha256-649411a67e39f127736a262b5d97bbcf8928ba78815cc85ef5dbcda3c481be55)

2.1027.0

python

[`harness/aws-cdk-plugin:1.4.0-2.1027.0-python-linux-arm64`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.4.0-2.1027.0-python-linux-arm64/images/sha256-0b4ee6e368b27adb0f2a1daa1d7c7adb4f7a20cc1bd1ab7b637075b302d07336)

[`harness/aws-cdk-plugin:1.4.0-2.1027.0-python-linux-arm64-unified`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.4.0-2.1027.0-python-linux-arm64-unified/images/sha256-9176098ce5f9d9c8ba05ed47ed220191a3be48624eb083b451712ea07ecd7c74)

java

[`harness/aws-cdk-plugin:1.3.0-java-linux-arm64`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.3.0-java-linux-arm64/images/sha256-bdec2192e5655939cb084a991339dac7251546e50fe811918cc347cda55d37b7)

[`harness/aws-cdk-plugin:1.3.0-java-linux-arm64-unified`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.3.0-java-linux-arm64-unified/images/sha256-dc6fddeadd4d640e905ae4e557fe3b998138cc640014c7e4e9c019c74b19b026)

2.1016.1

go

[`harness/aws-cdk-plugin:1.4.0-2.1027.0-go-linux-arm64`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.4.0-2.1027.0-go-linux-arm64/images/sha256-fc54740abfb1fcfeef649ae133ba42f8709f4cc8578868c12575a59ed5b02d3b)

[`harness/aws-cdk-plugin:1.4.0-2.1027.0-go-linux-arm64-unified`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.4.0-2.1027.0-go-linux-arm64-unified/images/sha256-4f95dcec76ab0037d6ea7b986adcf7fb4ac9329b23ef86de6fa19ded463630d4)

linux

[`harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-arm64`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.4.0-2.1027.0-linux-arm64/images/sha256-7a3b4136519eebf5dd112ab755bb58b2e8fe2fec7a349e47d94b8727a4e5c1ba)

[`harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-arm64-unified`](https://hub.docker.com/layers/harness/aws-cdk-plugin/1.4.0-2.1027.0-linux-arm64-unified/images/sha256-386370b163d75e05909d7a632bb859494f70c3ba469d363f7e8fc5ce29cf3a07)

Unified pipeline images include additional tools for use in unified pipelines. Harness also supports the `amd64` architecture \(for example, `harness/aws-cdk-plugin:1.3.0-2.1019.2-linux-amd64-unified`\); find the corresponding tags on [Docker Hub](https://hub.docker.com/r/harness/aws-cdk-plugin/tags?name=amd64).

You can also access the images from Google Artifact Registry \(GAR\): [GAR image repository for AWS CDK Plugin \(Europe\)](https://console.cloud.google.com/artifacts/docker/gar-prod-setup/europe/harness-public/harness%2Faws-cdk-plugin?inv=1&invt=Ab5cNA).

Harness releases new AWS CDK plugin images once every three months. To use a newer CDK version, build your own image with the [AWS CDK plugin image builder](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/cdk-image-build.md).

### Add the Git Clone stepDirect link to heading(add-the-git-clone-step)

The Git Clone step clones the repository containing your CDK application into the shared container space so that all subsequent steps can access the code, scripts, and configuration.

**Flexible source management**

The Git Clone step is the standard approach, but you can also add app files to the shared container space using a Shell Script step or other custom methods.

Perform the following steps to add and configure the Git Clone step. Go to [Git Clone step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/containerized-steps/git-clone-step.md) to configure the step.
1. Inside the containerized step group, select **Add Step**, then select **Git Clone**.
2. Configure the following settings:
  - **Connector**: Select or add a Harness Git connector for the source control provider hosting the CDK app code repository that you want to use.
  - **Repository name**: If the connector's is **Repository**, then **Repository Name** is automatically populated based on the repository defined in the connector's configuration. If the connector's **URL Type** is **Account**, then you must specify the name of the code repository that you want to clone into the stage workspace.
  - **Build type**: Select **Git Branch** if you want the step to clone code from a specific branch within the repository, or select **Git Tag** or **Commit SHA** if you want the step to clone code from a specific commit. Based on your selection, specify a **Branch Name**, **Tag Name**, or **Commit SHA**. You can use [fixed values, runtime input, or variable expressions](../../../../harness-platform/use-harness-platform/variables-and-expressions/runtime-inputs.md) for the branch and tag names. For example, you can enter `<+input>` to supply a branch or tag name at runtime.
  - **Clone directory**: An optional target path in the stage workspace where you want to clone the repository.
  - **Depth**: The number of commits to fetch when the step clones the repository. The default depth is 0, which fetches all commits from the relevant branch. Go to [git clone documentation](https://git-scm.com/docs/git-clone) to review depth options.
  - **SSL Verify**: If you set this to **True**, which is the default value, the pipeline verifies your Git SSL certificates. The stage fails if the certificate check fails. Set this to **False** only if you have a known issue with the certificate and you are willing to run your stages anyway.
3. Configure the , then save the step.

When the step runs, it clones the repository into the shared container space so that the later CDK steps can read the app code from the **App Path**.

Git Clone step YAML

### Add the Install dependencies stepDirect link to heading(add-the-install-dependencies-step)

The CDK plugin image already includes the CDK CLI and language runtime. This step installs your CDK application's own dependencies, such as the packages listed in `package.json`. Add this step immediately after Git Clone so the dependencies are present before the Diff, Synth, and Deploy steps run.

Perform the following steps to install dependencies with a Run step:
1. Inside the containerized step group, select **Add Step**, then select **Run**.
2. In **Container Registry** and **Image**, set the image as described in .
3. In **Command**, enter the install command for your runtime, such as `npm install`.
4. Save the step.

Alternatively, update the `cdk.json` file to define a custom build command that installs dependencies before deployment:

Install dependencies step YAML

### Add the AWS CDK Bootstrap step \(optional\)Direct link to heading(add-the-aws-cdk-bootstrap-step-optional)

The AWS CDK Bootstrap step runs the `cdk bootstrap` command to set up the AWS resources CDK needs in a specific account and region. This command is typically run once per account and region. Skip this step if the environment is already bootstrapped. Go to [Bootstrap your AWS environment](https://docs.aws.amazon.com/cdk/v2/guide/cli.md#cli-bootstrap) to bootstrap the environment.

Perform the following steps to add and configure the Bootstrap step:
1. Inside the containerized step group, select **Add Step**, then select **AWS CDK Bootstrap**.
2. In **Container Registry** and **Image**, set the image as described in .
3. Configure the following settings:
  - **App Path**: The path to the CDK app relative to the cloned repository root. For example, if the Git Clone step clones the `infrastructure` repository and the CDK app lives in `apps/network`, set **App Path** to `infrastructure/apps/network`. The other CDK steps use the same **App Path** value.
  - **AWS CDK Bootstrap Command Options**: Add any parameter from the `cdk bootstrap --help` command, just as you would in the `cdk` command-line tool. For example, `--verbose`. Go to [Parameters](https://docs.aws.amazon.com/cdk/v2/guide/parameters.md) to review parameter options.
4. Configure the , including the optional , then save the step.

AWS CDK Bootstrap step YAML
* * *

### Add the AWS CDK Diff stepDirect link to heading(add-the-aws-cdk-diff-step)

The AWS CDK Diff step runs the `cdk diff` command to compare the specified stack and its dependencies with the deployed stacks.

Perform the following steps to add and configure the Diff step:
1. Inside the containerized step group, select **Add Step**, then select **AWS CDK Diff**.
2. In **Container Registry** and **Image**, set the image as described in .
3. Configure the following settings:
  - **App Path**: The path to the CDK app relative to the cloned repository root, as described in .
  - **AWS CDK Diff Command Options**: Add any parameter from the `cdk diff --help` command, just as you would in the `cdk` command-line tool. For example, `--verbose`. Go to [Parameters](https://docs.aws.amazon.com/cdk/v2/guide/parameters.md) to review parameter options.
  - **Stack Names**: If you are using a multi-stack app, enter the names of each stack you want to pass to the `cdk` command. For example, if your stack names are `cdkTest1Stack1` and `cdkTest1Stack2`, you would select **Add** and enter two stack names, one for each stack. For multi-stack applications, specify each stack name to avoid step failures. Single-stack applications do not require a stack name.
![][img-2]
Stack Names setting with two entries
4. Configure the , including the optional , then save the step.

The step logs the resource changes between your CDK app and the deployed stacks, and outputs `CDK_DIFF_FOUND` to indicate whether changes were detected. Go to to configure this behavior.

AWS CDK Diff step YAML

### Add the AWS CDK Synth stepDirect link to heading(add-the-aws-cdk-synth-step)

The AWS CDK Synth step runs the `cdk synthesize` command to synthesize and print the CloudFormation template for one or more stacks specified in the step. In the log for the executed step, you see the JSON file exported, for example, `Exporting template file: hello-cdk/cdk.out/cdkTest1stack1.template.json`.

Perform the following steps to add and configure the Synth step:
1. Inside the containerized step group, select **Add Step**, then select **AWS CDK Synth**.
2. In **Container Registry** and **Image**, set the image as described in .
3. Configure the following settings:
  - **App Path**: The path to the CDK app relative to the cloned repository root, as described in .
  - **AWS CDK Synth Command Options**: Add any parameter from the `cdk synthesize --help` command, just as you would in the `cdk` command-line tool. For example, `--verbose`. Go to [Parameters](https://docs.aws.amazon.com/cdk/v2/guide/parameters.md) to review parameter options.
  - **Stack Names**: If you are using a multi-stack app, enter the names of each stack you want to pass to the `cdk` command. For example, if your stack names are `cdkTest1Stack1` and `cdkTest1Stack2`, you would select **Add** and enter two stack names, one for each stack.
  - **Export Template**: Exports the JSON templates for the stacks entered in **Stack Names**. If no stacks are listed in **Stack Names** and **Export Template** is enabled, Harness exports templates for all stacks in the app.
4. Configure the , including the optional , then save the step.

AWS CDK Synth step YAML

### Export and reference JSON templatesDirect link to heading(export-and-reference-json-templates)

After this step, synthesized JSON templates will be available in the **cdk.out** folder. If the **Export Template** option is selected, the JSON templates for the stacks will be exported as step output.

You can reference the JSON template from the step output after the step has run using an expression in this format:

For example:

You can obtain the expression by copying it from the executed step **Outputs**.

![][img-3]

Output tab of the AWS CDK Synth step showing the synthesized template output variable

### Use the template expression in a scriptDirect link to heading(use-the-template-expression-in-a-script)

You can use the expression in a Shell Script step to output the JSON template.

Do not echo the expression. The template is multiline JSON and contains special characters, and this can cause issues with echo. You can assign the value to a variable like this:

Using cat with the JSON template expression

`stackOnetemplate=$(cat <<-END"<+pipeline.stages.test.spec.execution.steps.test.steps.AwsCdkSynth.output.outputVariables.cdkTest1stack1>"END)`

### Add the AWS CDK Deploy stepDirect link to heading(add-the-aws-cdk-deploy-step)

The AWS CDK Deploy step runs the `cdk deploy` command to deploy the infrastructure defined in your CDK application to your AWS account.

The Deploy step includes a **Provisioner Identifier** setting to track the provisioning it performs. The AWS CDK Rollback step uses this identifier to reuse the parameters and inputs from the last successful `cdk deploy` with the same **Provisioner Identifier**. The **Provisioner Identifier** must be unique per provisioned infrastructure at the Harness project level. If you configure these settings as expressions, Harness uses the values it obtains at runtime when it evaluates the expression.

Perform the following steps to add and configure the Deploy step:
1. Inside the containerized step group, select **Add Step**, then select **AWS CDK Deploy**.
2. In **Container Registry** and **Image**, set the image as described in .
3. Configure the following settings:
  - **Provisioner Identifier**: Enter a unique ID to identify the provisioning performed by this step. The **Provisioner Identifier** is a project-wide setting. You can reference it across pipelines in the same project. For this reason, it is important that all your project members know the provisioner identifiers. This prevents one member building a pipeline from accidentally impacting the provisioning of another member's pipeline.
  - **App Path**: The path to the CDK app relative to the cloned repository root, as described in .
  - **AWS CDK Deploy Command Options**: Add any parameter from the `cdk deploy --help` command, just as you would in the `cdk` command-line tool. For example, `--verbose`. Go to [Parameters](https://docs.aws.amazon.com/cdk/v2/guide/parameters.md) to review parameter options. Use the `--all` option to deploy all stacks in the app without naming them in the **Stack Names** setting.
  - **Stack Names**: If you are using a multi-stack app, enter the names of each stack you want to pass to the `cdk` command. For example, if your stack names are `cdkTest1Stack1` and `cdkTest1Stack2`, you would select **Add** and enter two stack names, one for each stack. For multi-stack applications, specify each stack name to avoid step failures. Single-stack applications do not require a stack name.
![][img-4]
Stack Names setting with two entries
  - **Parameters**: This setting is the same as the `--parameters` option for `cdk deploy` \(for example, `cdk deploy MyStack --parameters uploadBucketName=UploadBucket`\). Go to [Specifying AWS CloudFormation parameters](https://docs.aws.amazon.com/cdk/v2/guide/cli.md#cli-deploy) to review parameter passing options. Add any additional parameters to pass to CloudFormation at deploy time by adding the keys and values in **Parameters**. If the CDK app has a single stack, then you can enter the parameter name in **Key** and value in **Value**. If the CDK app has multiple stacks, then include the stack name as a prefix to the parameter in **Key** using a colon, in the format `STACK:KEY` \(this is similar to the `STACK:KEY=VALUE` format in `cdk deploy --parameters`\). For example, `mystack1:uploadBucketName`. In the log for the Harness CDK Deploy step, you will see the parameters added to the command, like this:
  - **Always Deploy \(ignore CDK diff result\)** \(optional\): When enabled, the Deploy step runs regardless of whether a preceding CDK Diff step detected changes. When disabled \(default\), the Deploy step may be skipped automatically if no infrastructure changes were detected. Go to to configure this behavior.
4. Configure the , including the optional , then save the step.

**Multi-account deployments**

You can deploy to different AWS accounts using the same connector by configuring the optional AWS connector settings. This allows you to override the region and assume a different IAM role at the step level. Go to to configure cross-account access.

AWS CDK Deploy step YAML

### Skip Deploy when no changes are detectedDirect link to heading(skip-deploy-when-no-changes-are-detected)

This feature is behind the feature flag `CDS_SKIP_CDK_DEPLOY_IF_NO_DIFF`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

When the feature flag `CDS_SKIP_CDK_DEPLOY_IF_NO_DIFF` is enabled and the **Always Deploy \(ignore CDK diff result\)** checkbox is disabled \(the default\), the Deploy step checks the most recent CDK Diff step outcome in the same stage. The Diff step outputs `CDK_DIFF_FOUND` to indicate whether changes were detected. If the Diff step reported no changes \(`CDK_DIFF_FOUND=false`\), the Deploy step skips execution with a status of `SKIPPED`, its container does not start, and pipeline execution time is reduced.

The Deploy step runs normally when the feature flag is disabled, when **Always Deploy** is enabled, when the Diff step reported changes \(`CDK_DIFF_FOUND=true`\), or when no CDK Diff outcome is available \(the Diff step did not run, failed, was skipped, or used an older plugin version that does not output `CDK_DIFF_FOUND`\).

**Skipped Deploy step publishes no output variables**

When the Deploy step is skipped, it does not save an `AwsCdkConfig` record or publish output variables such as `CDK_OUTPUT`, `GIT_COMMIT_ID`, or `LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID`. If downstream steps or pipelines reference these output variables using expressions such as `<+execution.steps.deploy.output...>`, add conditional logic to handle the skipped case.

Use a single sequential `Diff → Deploy` flow per stage to ensure predictable behavior. If a stage contains multiple CDK Diff steps, the Deploy step uses the outcome from the most recently executed Diff step. Avoid parallel branches, matrix strategies, or looping that produce concurrent diff outcomes for the same Deploy step.
* * *

## Run and verify the pipelineDirect link to heading(run-and-verify-the-pipeline)

After you build the step group and CDK steps, run the pipeline and verify that the infrastructure is provisioned as expected.

### Verify successful deploymentDirect link to heading(verify-successful-deployment)

After the CDK Deploy step completes successfully, CloudFormation stacks are created in your AWS account. To view the deployed resources, go to [AWS CloudFormation console](https://console.aws.amazon.com/cloudformation/) and select your region. You will see the stacks listed with their creation status. Select a stack to view the resources it created under the **Resources** tab.

### Reference CDK Deploy output variablesDirect link to heading(reference-cdk-deploy-output-variables)

After pipeline execution, the CDK Deploy step **Output** tab displays several output variables.

![][img-5]

Output tab of the AWS CDK Deploy step showing output variables

### Commit ID output variablesDirect link to heading(commit-id-output-variables)

This is the Git commit ID of the CDK app that was deployed. After every successful `cdk deploy`, Harness attempts to obtain the commit SHA from the App path directory. This commit ID is saved and exported in step output `GIT_COMMIT_ID`.

Also, the CDK Deploy step outputs the commit SHA of the latest successful `cdk deploy` from a previous stage execution in the output `LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID`. You can reference this value using the expression:

### Stack output variablesDirect link to heading(stack-output-variables)

A CDK app stack output is a value or set of values that are exposed by an AWS CloudFormation stack created and managed by your CDK application. These outputs provide a way for other resources or applications to access and use information produced or computed by the CDK stack during its deployment.

For example, `BucketNameOutput` is the output that provides the AWS S3 bucket name used by the stack:

Each CDK app stack output ID is listed in the CDK Deploy step **Output** tab. You can reference this value using the expression:
* * *

## Destroy and roll backDirect link to heading(destroy-and-roll-back)

Use the AWS CDK Destroy step to tear down provisioned stacks, and the AWS CDK Rollback steps to return provisioned resources to their last successful state after a failed deployment.

### AWS CDK Destroy stepDirect link to heading(aws-cdk-destroy-step)

The AWS CDK Destroy step runs the `cdk destroy` command to destroy one or more stacks defined in the CDK application.

Perform the following steps to add and configure the Destroy step:
1. Inside the containerized step group, select **Add Step**, then select **AWS CDK Destroy**.
2. In **Container Registry** and **Image**, set the image as described in .
3. Configure the following settings:
  - **App Path**: The path to the CDK app relative to the cloned repository root, as described in .
  - **AWS CDK Destroy Command Options**: Add any parameter from the `cdk destroy --help` command, just as you would in the `cdk` command-line tool.
  - **Stack Names**: If you are using a multi-stack app, enter the names of each stack you want to destroy. For example, if your stack names are `cdkTest1Stack1` and `cdkTest1Stack2`, you would select **Add** and enter two stack names, one for each stack.
4. Configure the , including the optional , then save the step.

AWS CDK Destroy step YAML

### AWS CDK rollback stepsDirect link to heading(aws-cdk-rollback-steps)

The CDK Rollback step runs `cdk deploy` using the saved inputs and parameters used in the last successful `cdk deploy` from a previous stage execution. The CDK Rollback step references the latest successful deploy using its **Provisioner identifier**.

The CDK rollback steps are located in the **Rollback** section of the **Environment** or **Execution** sections where you added your CDK steps.

**Rollback in a Custom stage**

If you are using rollback steps in a Custom stage **Execution**, there is no **Rollback** section. You can add the rollback steps as the last steps and use the step's **Conditional Execution** settings. For example, select the **Execute this step only if prior step failed** setting and add the expression `<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_GROUP_ID.steps.STEP_ID.status> != "SUCCEEDED"` in the step's **And execute this step only if the following JEXL Condition evaluates to true** setting.

Rollback occurs automatically when a deployment failure is detected in the pipeline. Manual rollback can be triggered by running the rollback steps in the **Rollback** section of your stage.

### Rollback step groupDirect link to heading(rollback-step-group)

The rollback steps run in a containerized step group, the same as the provisioning steps described in . When you select AWS CDK as the provisioner on the CD stage **Environment** tab, Harness automatically generates a containerized step group in **Rollback** containing the steps needed for AWS CDK.

### Git Clone step in rollbackDirect link to heading(git-clone-step-in-rollback)

The Git Clone step is a Git Clone step used to roll back the Git repository in the container to the branch, tag, or commit SHA that you want to restore in the case of deployment failure.

Typically, the Git Clone step is used to roll back the app source repository in the container to the last successful commit. You can also add Harness steps to manipulate the repository, such as a Shell Script step.

Ensure that the CDK application on the shared disk space is at the revision you want to roll back to. The Git Clone step can be added with the specific commit SHA to use for rollback.

When the CDK Deploy step runs, it outputs the Git commit ID of the CDK app repository commit it used. You can see this in the **Output** of the CDK Deploy step and reference it using the expression in the format `<+pipeline.stages.STAGE_ID.spec.provisioner.steps.STEP_GROUP_ID.steps.STEP_ID.output.outputVariables.LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID>`.

To ensure that the Git Clone step rolls back to the last successful commit, configure the step as follows:
- **Connector**: Select or add a Harness Git connector for the source control provider hosting the CDK app code repository that you want to use.
- **Repository Name**: If the connector's **URL Type** is **Repository**, then **Repository Name** is automatically populated based on the repository defined in the connector's configuration. If the connector's **URL Type** is **Account**, then you must specify the name of the code repository that you want to clone into the stage workspace.
- **Build Type**: Select the branch, tag, or Git commit SHA of the commit you want to use.
- **Commit SHA**: If you use **Git Commit SHA**, you can use the `LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID` expression from the last *successful* CDK Deploy step. For example, `<+pipeline.stages.s2.spec.provisioner.steps.test.steps.AwsCdkDeploy_2.output.outputVariables.LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID>`. In this example, this expression will resolve to the commit SHA from the latest successful execution of the `AwsCdkDeploy_2` step from a previous stage. The Git Clone step will check out that specific commit SHA.
You do not have to use the Git commit used by the last successful CDK Deploy step. You can roll back to any branch, tag, or commit you like.

Git Clone rollback step YAML

### AWS CDK Rollback stepDirect link to heading(aws-cdk-rollback-step)

The CDK Rollback step rolls back the provisioned resources deployed by the CDK Deploy step to the last successful version.

The following settings are required for the AWS CDK Rollback step:
- **Provisioner Identifier**: The **Provisioner Identifier** setting is used to link CDK Deploy and CDK Rollback steps. In the CDK Rollback step, use the identical **Provisioner Identifier** as the CDK Deploy step to ensure that it rolls back the resources deployed by the failed CDK Deploy step. By using the same **Provisioner Identifier** in both the CDK Deploy and CDK Rollback steps, you ensure that CDK Rollback uses the data from the corresponding `cdk deploy`. After each successful `cdk deploy`, Harness stores the details using the **Provisioner Identifier** so they can be used for rollback.
- **Environment Variables**: You can change or add environment variables in your CDK app.

AWS CDK Rollback step YAML
* * *

## Complete pipeline exampleDirect link to heading(complete-pipeline-example)

The following examples assemble the CDK steps into a full pipeline. Use the ad hoc example to provision infrastructure as a standalone task, or the dynamic example to provision infrastructure and deploy to it in the same stage.

### Ad hoc provisioningDirect link to heading(a-d-hoc-provisioning)

This example runs the full AWS CDK step sequence \(Git Clone, Install dependencies, Bootstrap, Diff, Synth, Deploy, and Destroy\) inside a single containerized step group in the **Execution** section of a CD Deploy stage. Each CDK step authenticates to AWS through an `awsConnectorRef`, so no access keys are stored in the pipeline. It includes the optional Bootstrap and Destroy steps; remove Bootstrap if your account and region are already bootstrapped, and remove Destroy if you want the provisioned infrastructure to remain after the pipeline completes. Copy the YAML into a Harness pipeline and replace the connectors, namespace, region, and app path with your own values.

Ad hoc provisioning pipeline YAML

### Dynamic provisioningDirect link to heading(dynamic-provisioning)

In dynamic provisioning, the CDK step group runs in the stage **Environment** section, and the CDK stack outputs feed the Infrastructure Definition that the application deploys onto in the same stage. This example uses the ECS CDK application from , which provisions a VPC and an ECS cluster and exports the `RegionOutput` and `ClusterNameOutput` stack outputs.

Three parts connect the CDK provisioning to the deployment:
1. **Provisioner**: The CDK step group runs in `environment.provisioner` and deploys the `EcsCdkStack`, which creates the ECS cluster.
2. **Infrastructure Definition**: The ECS Infrastructure Definition sets its **Region** and **Cluster** fields to `<+provisioner.EcsCdkStack.RegionOutput>` and `<+provisioner.EcsCdkStack.ClusterNameOutput>`, so it consumes the values the CDK stack produced. Enable **Map Dynamically Provisioned Infrastructure** on the Infrastructure Definition and set the provisioner-driven fields as runtime inputs. Go to to map CDK outputs to infrastructure.
3. **Execution**: The ECS deployment steps run after provisioning and deploy the service to the newly provisioned cluster.

Dynamic provisioning pipeline YAML
* * *

## Step settings common to multiple stepsDirect link to heading(step-settings-common-to-multiple-steps)

The following settings are common to the CDK steps and configure the pods used for each step.

### AWS connector configuration \(optional\)Direct link to heading(aws-connector-configuration-optional)

These optional settings enable multi-account deployments by allowing you to override the default AWS connector settings. When you configure an AWS connector in Harness, it typically connects to a specific AWS account. With these settings, you can deploy to different AWS accounts using the same connector by overriding the region and assuming a different IAM role at the step level.



Optional AWS connector settings on a CDK step
- **AWS Connector \(optional\)**: Select a Harness AWS connector to use for this step. When specified, this connector provides the credentials for AWS authentication.
- **Region \(optional\)**: Override the region configured in the selected AWS connector. Use this to perform CDK operations in a different region.
- **Role ARN \(optional\)**: Specify an IAM role ARN that the connector should assume. The role must have a trust policy that allows the connector's account to assume it. This enables performing CDK operations in different AWS accounts.

For example, if you have an AWS connector configured for Account A, you can deploy CDK stacks to Account B by providing the Region and Role ARN for Account B in the step configuration. The connector from Account A will assume the specified role in Account B to perform the deployment.

### Set up cross-account accessDirect link to heading(set-up-cross-account-access)

To enable cross-account deployments, configure a trust policy on the target account's IAM role. This policy must allow the source account \(where your AWS connector is configured\) to assume the role.

Here is an example trust policy for the target Role ARN:

Replace `1234xxxx` with the AWS account ID of your source account \(the account associated with your Harness AWS connector\). The IAM role you specify in **Role ARN** must have sufficient permissions to perform the CDK operations \(bootstrap, deploy, destroy, and so on\) in the target account. Go to [IAM tutorial: Delegate access across AWS accounts using IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.md) to configure cross-account role delegation.

### Additional containerized step settingsDirect link to heading(additional-containerized-step-settings)

Each CDK step supports additional configuration options common to all containerized steps in Harness, including privileged mode, image pull policy, run as user, resource limits \(memory and CPU\), environment variables, and advanced settings \(delegate selector, conditional execution, failure strategy, looping strategy\). Go to [Containerize step groups](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/containerized-steps/containerized-step-groups.md) to learn about containerized step settings.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

AWS CDK step fails when passing Secret output variables from previous containerized step group

Secret output variables from containerized step groups are not supported as CDK step credentials. Use environment variables or AWS connector configuration instead.

CDK Deploy step fails with Git context lost error when steps are split across multiple containerized step groups

Git Clone, CDK Diff, and CDK Deploy steps must be in the same containerized step group. Git context cannot be transferred between step groups.

User ID mismatch error in Git Clone step and CDK Deploy step causing step failure

Ensure that the user ID used in the Git Clone step and steps that call Git commands matches the user ID specified in the Run as User setting. This can also occur for existing pipelines, since the Run as User behavior when it is not configured has changed. Set Run as User to 0 in both the Git Clone and CDK Deploy steps.

CDK Deploy step fails when checking if AWS environment is already bootstrapped

Run aws cloudformation describe-stacks --stack-name CDKToolkit --region your-region in the AWS CLI. If the command returns stack details, the environment is bootstrapped. If it returns an error, run the Bootstrap step.

Output variable expression not resolving in subsequent pipeline steps

Verify that the expression format matches the documented pattern. Copy the expression from the CDK Deploy step Outputs tab to ensure correct syntax. Check that the step ID, stage ID, and output variable name are correct.

Dynamic provisioning fails with 'Not found provisioner output' for a provisioner identifier that matches the CDK Deploy step

This occurs when the CDK Deploy step was skipped and therefore saved no provisioner output. When the CDS\_SKIP\_CDK\_DEPLOY\_IF\_NO\_DIFF feature flag is enabled and Always Deploy is disabled, the Deploy step is skipped if the CDK Diff step detects no changes \(CDK\_DIFF\_FOUND=false\), which happens when the stack is already deployed. Enable the Always Deploy \(ignore CDK diff result\) checkbox on the CDK Deploy step so it runs and saves the output, or destroy the existing stack so the next Diff detects changes. Also confirm the Infrastructure Definition sets provisioner to the same identifier as the Deploy step.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Build your own CDK image](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/cdk-image-build.md) to create a custom CDK plugin image.
- Go to [Kubernetes infrastructure](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/define-your-kubernetes-target-infrastructure.md) to define Kubernetes target infrastructure.
- Go to [AWS ECS deployment tutorial](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md) to deploy to ECS.

| [Previous AWS CDK](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk.md) | [Next Use Cases and Examples](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/aws-cdk-use-cases.md) |

Last updated 4 days ago

Was this helpful?
```bash
aws cloudformation describe-stacks --stack-name CDKToolkit --region <your-region>
```
```
- stepGroup:
  name: CDK
  identifier: CDK
  steps:
   # Add the Git Clone, Install dependencies, and CDK steps shown in the following sections.
  stepGroupInfra:
   type: KubernetesDirect
   spec:
    connectorRef: your_k8s_connector  # Replace with your Kubernetes Cluster connector
    namespace: default         # Replace with your namespace
```
```
- step:
  type: GitClone
  name: Git Clone
  identifier: Git_Clone
  timeout: 5m
  spec:
   connectorRef: your_git_connector    # Replace with your Git connector to the CDK app repo
   runAsUser: "0"
   build:
    type: branch
    spec:
     branch: main            # Replace with your branch
```
```bash
{
"app": "npx ts-node -P tsconfig.json --prefer-ts-exts src/ec2-instance.ts",
"output": "cdk.out",
"build": "npm install --verbose && npx projen bundle"
}
```
```
- step:
  type: Run
  name: Install Dependencies
  identifier: Install_Dependencies
  timeout: 10m
  spec:
   connectorRef: your_docker_connector  # Replace with your Docker connector
   image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64  # Replace with a current CDK plugin image
   shell: Sh
   command: |-
    cd hello-cdk             # Replace with the path to your CDK app in the repo
    npm install
```
```
- step:
  type: AwsCdkBootstrap
  name: CDK Bootstrap
  identifier: CDK_Bootstrap
  timeout: 10m
  spec:
   connectorRef: your_docker_connector  # Replace with your Docker connector
   image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
   appPath: hello-cdk           # Replace with the path to your CDK app in the repo
   resources:
    limits:
     memory: 1G
     cpu: "1"
   envVariables:
    AWS_DEFAULT_REGION: us-east-2     # Replace with your AWS region
   awsConnectorRef: your_aws_connector   # Replace with your AWS connector
```
```
- step:
  type: AwsCdkDiff
  name: CDK Diff
  identifier: CDK_Diff
  timeout: 10m
  spec:
   connectorRef: your_docker_connector
   image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
   appPath: hello-cdk
   resources:
    limits:
     memory: 1G
     cpu: "1"
   envVariables:
    AWS_DEFAULT_REGION: us-east-2
   awsConnectorRef: your_aws_connector
```
```
- step:
  type: AwsCdkSynth
  name: CDK Synthesize
  identifier: CDK_Synthesize
  timeout: 10m
  spec:
   connectorRef: your_docker_connector
   image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
   appPath: hello-cdk
   resources:
    limits:
     memory: 1G
     cpu: "1"
   envVariables:
    AWS_DEFAULT_REGION: us-east-2
   awsConnectorRef: your_aws_connector
   exportTemplate: true
```
```
<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_GROUP_ID.steps.STEP_ID.output.outputVariables.STACK_NAME>
```
```
<+pipeline.stages.test.spec.execution.steps.test.steps.AwsCdkSynth.output.outputVariables.cdkTest1stack2>
```
```bash
/usr/local/bin/cdk deploy cdkTest3stack1 cdkTest3stack2 --parameters cdkTest3stack1:sname=stackOneSecretNameStage1ZfBcO4T6Te --parameters cdkTest3stack2:sname=stackTwoSecretNameStage1mEDUcmGTm1 -c stack1_name=cdkTest3stack1 -c stack2_name=cdkTest3stack2 --outputs-file cdk-outputs.json
```
```
- step:
  type: AwsCdkDeploy
  name: CDK Deploy
  identifier: CDK_Deploy
  timeout: 10m
  spec:
   connectorRef: your_docker_connector
   image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
   provisionerIdentifier: awscdk     # Replace with a unique identifier used for rollback
   appPath: hello-cdk
   commandOptions:
    - "--require-approval"
    - never
   resources:
    limits:
     memory: 1G
     cpu: "1"
   envVariables:
    AWS_DEFAULT_REGION: us-east-2
   awsConnectorRef: your_aws_connector
```
```
<+pipeline.stages.STAGE_ID.spec.provisioner.steps.STEP_GROUP_ID.steps.STEP_ID.output.outputVariables.LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID>
```
```
<+pipeline.stages.s1.spec.provisioner.steps.test.steps.AwsCdkDeploy_1.output.outputVariables.LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID>
```
```
new cdk.CfnOutput(this, 'BucketNameOutput', {
 value: bucket.bucketName,
 description: 'Name of the S3 bucket',
});
```
```
<+pipeline.stages.STAGE_ID.spec.provisioner.steps.STEP_GROUP_ID.steps.STEP_ID.cdkOutput.STACK_NAME.OUTPUT_ID>
```
```
<+pipeline.stages.s1.spec.provisioner.steps.test.steps.AwsCdkDeploy_1.cdkOutput.cdkTest3stack2.BucketNameOutput>
```
```
- step:
  type: AwsCdkDestroy
  name: CDK Destroy
  identifier: CDK_Destroy
  timeout: 10m
  spec:
   connectorRef: your_docker_connector
   image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
   appPath: hello-cdk
   resources:
    limits:
     memory: 1G
     cpu: "1"
   envVariables:
    AWS_DEFAULT_REGION: us-east-2
   awsConnectorRef: your_aws_connector
```
```
- step:
  type: GitClone
  name: Git Clone Rollback
  identifier: Git_Clone_Rollback
  timeout: 5m
  spec:
   connectorRef: your_git_connector
   runAsUser: "0"
   build:
    type: commitSha
    spec:
     # Roll back to the commit deployed by the last successful CDK Deploy step.
     commitSha: <+pipeline.stages.STAGE_ID.spec.provisioner.steps.CDK.steps.CDK_Deploy.output.outputVariables.LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID>
```
```
- step:
  type: AwsCdkRollback
  name: AWS CDK Rollback
  identifier: AwsCdkRollback
  timeout: 10m
  spec:
   provisionerIdentifier: awscdk     # Must match the Deploy step Provisioner Identifier
```
```csharp
pipeline:
 name: AWS CDK Ad Hoc Provisioning
 identifier: AWS_CDK_AdHoc_Provisioning
 projectIdentifier: CD_Docs               # Replace with your project
 orgIdentifier: default                 # Replace with your org
 tags: {}
 stages:
  - stage:
    name: CDK Ad Hoc
    identifier: CDK_Ad_Hoc
    description: ""
    type: Deployment
    spec:
     deploymentType: AwsLambda
     service:
      serviceRef: your_service           # Replace with your service
     environment:
      environmentRef: your_environment       # Replace with your environment
      deployToAll: false
      infrastructureDefinitions:
       - identifier: your_infra           # Replace with your infrastructure definition
     execution:
      steps:
       - stepGroup:
         name: CDK
         identifier: CDK
         steps:
          - step:
            type: GitClone
            name: Git Clone
            identifier: Git_Clone
            timeout: 5m
            spec:
             connectorRef: your_git_connector  # Replace with your Git connector to the CDK app repo
             runAsUser: "0"
             build:
              type: branch
              spec:
               branch: main          # Replace with your branch
          - step:
            type: Run
            name: Install Dependencies
            identifier: Install_Dependencies
            timeout: 10m
            spec:
             connectorRef: your_docker_connector  # Replace with your Docker connector
             image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64  # Replace with a current CDK plugin image
             shell: Sh
             command: |-
              cd hello-cdk            # Replace with the path to your CDK app in the repo
              npm install
          - step:
            type: AwsCdkBootstrap
            name: CDK Bootstrap
            identifier: CDK_Bootstrap
            timeout: 10m
            spec:
             connectorRef: your_docker_connector
             image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
             appPath: hello-cdk          # Replace with the path to your CDK app in the repo
             resources:
              limits:
               memory: 1G
               cpu: "1"
             envVariables:
              AWS_DEFAULT_REGION: us-east-2    # Replace with your AWS region
             awsConnectorRef: your_aws_connector  # Replace with your AWS connector
          - step:
            type: AwsCdkDiff
            name: CDK Diff
            identifier: CDK_Diff
            timeout: 10m
            spec:
             connectorRef: your_docker_connector
             image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
             appPath: hello-cdk
             resources:
              limits:
               memory: 1G
               cpu: "1"
             envVariables:
              AWS_DEFAULT_REGION: us-east-2
             awsConnectorRef: your_aws_connector
          - step:
            type: AwsCdkSynth
            name: CDK Synthesize
            identifier: CDK_Synthesize
            timeout: 10m
            spec:
             connectorRef: your_docker_connector
             image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
             appPath: hello-cdk
             resources:
              limits:
               memory: 1G
               cpu: "1"
             envVariables:
              AWS_DEFAULT_REGION: us-east-2
             awsConnectorRef: your_aws_connector
             exportTemplate: true
          - step:
            type: AwsCdkDeploy
            name: CDK Deploy
            identifier: CDK_Deploy
            timeout: 10m
            spec:
             connectorRef: your_docker_connector
             image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
             provisionerIdentifier: awscdk     # Replace with a unique identifier used for rollback
             appPath: hello-cdk
             commandOptions:
              - "--require-approval"
              - never
             resources:
              limits:
               memory: 1G
               cpu: "1"
             envVariables:
              AWS_DEFAULT_REGION: us-east-2
             awsConnectorRef: your_aws_connector
          - step:
            type: AwsCdkDestroy
            name: CDK Destroy
            identifier: CDK_Destroy
            timeout: 10m
            spec:
             connectorRef: your_docker_connector
             image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
             appPath: hello-cdk
             resources:
              limits:
               memory: 1G
               cpu: "1"
             envVariables:
              AWS_DEFAULT_REGION: us-east-2
             awsConnectorRef: your_aws_connector
         stepGroupInfra:
          type: KubernetesDirect
          spec:
           connectorRef: your_k8s_connector    # Replace with your Kubernetes Cluster connector
           namespace: default           # Replace with your namespace
      rollbackSteps: []
    tags: {}
    failureStrategies:
     - onFailure:
       errors:
        - AllErrors
       action:
        type: StageRollback
```
```csharp
pipeline:
 name: AWS CDK Dynamic Provisioning
 identifier: AWS_CDK_Dynamic_Provisioning
 projectIdentifier: CD_Docs               # Replace with your project
 orgIdentifier: default                 # Replace with your org
 tags: {}
 stages:
  - stage:
    name: CDK Dynamic
    identifier: CDK_Dynamic
    description: ""
    type: Deployment
    spec:
     deploymentType: ECS
     service:
      serviceRef: your_ecs_service         # Replace with your ECS service
     environment:
      environmentRef: your_environment       # Replace with your environment
      deployToAll: false
      # The CDK step group runs in the provisioner section and provisions the ECS cluster.
      provisioner:
       steps:
        - stepGroup:
          name: CDK
          identifier: CDK
          steps:
           - step:
             type: GitClone
             name: Git Clone
             identifier: Git_Clone
             timeout: 5m
             spec:
              connectorRef: your_git_connector  # Replace with your Git connector to the CDK app repo
              runAsUser: "0"
              build:
               type: branch
               spec:
                branch: main          # Replace with your branch
           - step:
             type: Run
             name: Install Dependencies
             identifier: Install_Dependencies
             timeout: 10m
             spec:
              connectorRef: your_docker_connector  # Replace with your Docker connector
              image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64  # Replace with a current CDK plugin image
              shell: Sh
              command: |-
               cd ecs-cdk             # Replace with the path to your CDK app in the repo
               npm install
           - step:
             type: AwsCdkDiff
             name: CDK Diff
             identifier: CDK_Diff
             timeout: 10m
             spec:
              connectorRef: your_docker_connector
              image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
              appPath: ecs-cdk
              resources:
               limits:
                memory: 1G
                cpu: "1"
              envVariables:
               AWS_DEFAULT_REGION: us-east-2    # Replace with your AWS region
              awsConnectorRef: your_aws_connector  # Replace with your AWS connector
              stackNames:
               - EcsCdkStack
           - step:
             type: AwsCdkSynth
             name: CDK Synthesize
             identifier: CDK_Synthesize
             timeout: 10m
             spec:
              connectorRef: your_docker_connector
              image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
              appPath: ecs-cdk
              resources:
               limits:
                memory: 1G
                cpu: "1"
              envVariables:
               AWS_DEFAULT_REGION: us-east-2
              awsConnectorRef: your_aws_connector
              exportTemplate: true
              stackNames:
               - EcsCdkStack
           - step:
             type: AwsCdkDeploy
             name: CDK Deploy
             identifier: CDK_Deploy
             timeout: 15m
             spec:
              connectorRef: your_docker_connector
              image: harness/aws-cdk-plugin:1.4.0-2.1027.0-linux-amd64
              provisionerIdentifier: awscdk     # Must match the identifier used by the rollback step
              appPath: ecs-cdk
              commandOptions:
               - "--require-approval"
               - never
              resources:
               limits:
                memory: 1G
                cpu: "1"
              envVariables:
               AWS_DEFAULT_REGION: us-east-2
              awsConnectorRef: your_aws_connector
              stackNames:
               - EcsCdkStack
              exportOutputs: true          # Required: publishes stack outputs to the provisioner namespace
              ignoreDiffResult: true        # Required: ensures Deploy runs even when no CDK diff is detected
          stepGroupInfra:
           type: KubernetesDirect
           spec:
            connectorRef: your_k8s_connector     # Replace with your Kubernetes Cluster connector
            namespace: default            # Replace with your namespace
       # Harness generates the rollback step group when you select AWS CDK as the provisioner.
       rollbackSteps:
        - stepGroup:
          name: CDK Rollback
          identifier: CDK_Rollback
          steps:
           - step:
             type: GitClone
             name: Git Clone Rollback
             identifier: Git_Clone_Rollback
             timeout: 5m
             spec:
              connectorRef: your_git_connector
              runAsUser: "0"
              build:
               type: commitSha
               spec:
                # Roll back to the commit deployed by the last successful CDK Deploy step.
                commitSha: <+pipeline.stages.CDK_Dynamic.spec.environment.provisioner.steps.CDK.steps.CDK_Deploy.output.outputVariables.LATEST_SUCCESSFUL_PROVISIONING_COMMIT_ID>
           - step:
             type: AwsCdkRollback
             name: AWS CDK Rollback
             identifier: AwsCdkRollback
             timeout: 10m
             spec:
              provisionerIdentifier: awscdk     # Must match the Deploy step Provisioner Identifier
          stepGroupInfra:
           type: KubernetesDirect
           spec:
            connectorRef: your_k8s_connector
            namespace: default
      infrastructureDefinitions:
       # The ECS Infrastructure Definition maps the CDK stack outputs to its Region and
       # Cluster fields using <+provisioner.EcsCdkStack.RegionOutput> and
       # <+provisioner.EcsCdkStack.ClusterNameOutput>. Enable "Map Dynamically Provisioned
       # Infrastructure" on the definition and set those fields as runtime inputs (<+input>).
       - identifier: your_ecs_infra         # Replace with your ECS infrastructure definition
        inputs:
         identifier: your_ecs_infra
         type: ECS
         spec:
          provisioner: awscdk           # Must match the Deploy step provisionerIdentifier
          region: <+provisioner.EcsCdkStack.RegionOutput>
          cluster: <+provisioner.EcsCdkStack.ClusterNameOutput>
     execution:
      steps:
       # ECS deployment steps run after provisioning and deploy the service to the
       # newly provisioned cluster.
       - step:
         type: EcsRollingDeploy
         name: ECS Rolling Deploy
         identifier: ECS_Rolling_Deploy
         timeout: 10m
         spec:
          sameAsAlreadyRunningInstances: false
          forceNewDeployment: false
      rollbackSteps:
       - step:
         type: EcsRollingRollback
         name: ECS Rolling Rollback
         identifier: ECS_Rolling_Rollback
         timeout: 10m
         spec: {}
    tags: {}
    failureStrategies:
     - onFailure:
       errors:
        - AllErrors
       action:
        type: StageRollback
```
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Principal": {
    "AWS": "arn:aws:iam::1234xxxx:root"
   },
   "Action": "sts:AssumeRole",
   "Condition": {}
  }
 ]
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

AWS Cloud Development Kit \(AWS CDK\) is an open-source software development framework that allows developers to provision AWS infrastructure resources using familiar programming languages such as Go, Python, Java, and C\#. CDK simplifies infrastructure as code \(IaC\) by abstracting away many of the low-level details and providing a higher-level, programmatic approach. Go to [AWS CDK Developer Guide](https://docs.aws.amazon.com/cdk/v2/guide/home.md) to learn about the CDK framework.

This topic provides steps on using Harness to provision a target AWS environment or resources using AWS CDK. You can add AWS CDK provisioning steps to Harness Deploy and Custom stage types, and you can provision infrastructure in two modes:
- **Ad hoc provisioning**: Provision infrastructure as a standalone task without deploying an application in the same flow.
- **Dynamic provisioning**: Provision the target infrastructure and deploy your application to it in the same stage.

Go to [AWS CDK use cases and examples](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/aws-cdk-use-cases.md) to review CDK use cases and examples.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
[img-3]: data:image/png;base64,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
[img-4]: data:image/png;base64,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
[img-5]: data:image/png;base64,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
