---
title: "serverless-infrastructure"
path: /continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-infrastructure.md
depth: 4
in_degree: 5
out_degree: 2
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)
- How to create a Harness environment for Serverless Lambda deployments.
- How to configure an infrastructure definition with an AWS connector, region, and stage.
- The AWS authentication methods supported for Serverless deployments.
- How to configure dynamic provisioning for the infrastructure definition.
* * *

### Create an environmentDirect link to heading(create-an-environment)

To create a new Harness environment:
1. Go to **Deployments**, expand the drop-down, and select **Environments**.
2. Select **\+ New Environment**.
3. Enter a name and select an environment type: **Pre-Production** or **Production**. The type affects governance policies and deployment dashboards.
4. Select **Save**.

Harness opens the environment detail page with three tabs: **Configuration**, **Infrastructure Definitions**, and **References**.
* * *

### Create an infrastructure definitionDirect link to heading(create-an-infrastructure-definition)

Infrastructure definitions live inside an environment. Each definition links the environment to a specific AWS region and deployment stage.
1. Open the environment and select the **Infrastructure Definitions** tab.
2. Select **\+ Create Infrastructure**.
3. Select **Serverless Lambda** as the infrastructure type.
4. Enter a name. Harness auto-suggests one, and you can change both the name and ID.
5. Under **Storage**, choose **Inline** or a Git repository.
6. Fill in the fields under **Amazon Web Services Details** as described below.
7. Configure **Simultaneous deployments** and **Scope to Specific Services** as needed.
8. Select **Save**.

#### AWS infrastructure detailsDirect link to heading(aws-details)

Field

Required

Description

**Connector**

Yes

The AWS connector that Harness uses to authenticate with AWS. Harness uses these credentials to run `serverless deploy` and interact with CloudFormation.

**Region**

The AWS region to deploy to, for example `US East (N. Virginia)`. This value is passed as `--region` to the Serverless CLI. Supports expressions and runtime input.

**Stage**

The deployment stage name, for example `dev` or `prod`. This value is passed as `--stage` to the Serverless CLI. Supports expressions and runtime input.
* * *

### AWS authentication methodsDirect link to heading(auth-methods)

The AWS connector supports several authentication methods for Serverless deployments.

Method

**Access key and secret**

Static credentials stored as Harness secrets.

**IAM role**

The connector assumes an IAM role using `sts:AssumeRole`. Requires the delegate to have base credentials to call STS.

**OIDC**

The connector exchanges an OIDC token for temporary AWS credentials. Requires delegate version 857xx or later.

**IAM Roles for Service Accounts \(IRSA\)**

The connector uses Kubernetes service account annotations to obtain credentials via the EKS Pod Identity Webhook.

**EC2 instance role**

The delegate running on an EC2 instance uses the instance's IAM role.

Go to **Platform > Connectors** in your Harness account to add or configure an AWS connector with any of these authentication methods.
* * *

### Dynamic provisioningDirect link to heading(dynamic-provisioning)

Instead of targeting a pre-existing AWS region and stage, you can have a provisioner step create or look up the target infrastructure at runtime and pass its outputs directly into the infrastructure definition.

The following provisioner types are supported for Serverless Lambda deployments:
- Terraform
- Terragrunt
- Terraform Cloud
- CloudFormation
- Shell Script

#### Configure dynamic provisioningDirect link to heading(configure-dynamic-provisioning)

The **Provisioner Configuration** section appears inside **Amazon Web Services Details** when you create or edit an infrastructure definition.
1. Under **Amazon Web Services Details**, expand **Provisioner Configuration**.
2. Set **Map Dynamically Provisioned Infrastructure** to **True**. A **Provisioner** field appears.
3. In the **Provisioner** field, select or enter the provisioner step whose outputs should populate the infrastructure fields. Use `<+input>` to make this a runtime selection.
4. Set the **Connector**, **Region**, and **Stage** fields to expression type and reference the provisioner outputs using `<+provisioner.OUTPUT_NAME>` syntax.

For example, a CloudFormation template that outputs the required values:

Map the outputs in the infrastructure definition:
- **Region** → `<+provisioner.region_name>`
- **Stage** → `<+provisioner.stage_name>`
* * *

### Simultaneous deploymentsDirect link to heading(simultaneous-deployments)

By default, Harness queues deployments to the same infrastructure definition to prevent conflicts; the UI shows **Simultaneous deployments: False**. Set this to **True** to allow concurrent deployments to the same target.
* * *

### Scope to specific servicesDirect link to heading(scope-to-specific-services)

By default, an infrastructure definition is available to any service in the environment. Enable **Scope to Specific Services** to limit the infrastructure definition so it only appears when deploying a specific set of services. This prevents teams from accidentally targeting the wrong infrastructure.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Serverless services](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-services.md) to configure manifests and artifact sources.
- Go to [Serverless deployment](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-deployment.md) to configure execution steps and rollback.

| [Previous Serverless services](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-services.md) | [Next Serverless deployment](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-deployment.md) |

Last updated 2 months ago

Was this helpful?
```
Outputs:
 region_name:
  Value: !Ref AWS::Region
  Description: AWS region where the Serverless Framework application is deployed

 stage_name:
  Value: !Ref StageName
  Description: The stage name for the Serverless deployment
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An infrastructure definition links a Harness environment to the AWS account, region, and deployment stage where your Serverless Lambda functions run. You create both at **Deployments > Environments** and reuse them across pipelines.