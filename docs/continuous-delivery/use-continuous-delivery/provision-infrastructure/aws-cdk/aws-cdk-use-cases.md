---
title: "aws-cdk-use-cases"
path: /continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/aws-cdk-use-cases.md
depth: 4
in_degree: 3
out_degree: 12
images_b64: 1
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to choose between and for AWS CDK.
- How for each supported deployment type.
- How to structure a CDK application and through an ECS example.
* * *

## Provisioning modesDirect link to heading(provisioning-modes)

Harness supports two AWS CDK provisioning modes:
- : Provision infrastructure as a standalone task without deploying an application in the same flow.
- : Provision the target infrastructure and deploy your application to it in the same stage.

The pipeline steps are configured the same way for both modes. Choose the mode that matches your goal: use ad hoc provisioning to manage infrastructure on its own, and dynamic provisioning to provision and deploy in one stage. Multi-account deployments are supported, allowing you to deploy to different AWS accounts using a single connector by overriding the region and assuming a different IAM role. Go to to configure multi-account deployments.

**Service Instance licensing**

Harness does not consume Service Instances \(SIs\) when you use AWS CDK for infrastructure provisioning alone, so you can provision infrastructure at no additional licensing cost. SI licensing applies only when Harness deploys an application to the provisioned infrastructure in the same stage or pipeline.

Go to [Provisioning overview](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/provisioning-overview.md) for more details.
* * *

## Ad hoc provisioningDirect link to heading(a-d-hoc-provisioning)

Ad hoc provisioning lets you provision infrastructure as a standalone workflow without deploying an application in the same flow. This mode is useful to create test environments, set up shared resources, or make infrastructure changes independently of application deployments.

For ad hoc provisioning, add the AWS CDK steps to the **Execution** section of a CD Deploy stage. The steps provision your resources when the stage runs.

Example use cases:
- Provision a shared VPC or IAM resources that other pipelines consume.
- Stand up a temporary test environment for validation, then destroy it in a later step.
- Run a one-time infrastructure change defined in a CDK stack.

Go to [AWS CDK Provisioning](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/aws-cdk-provisioning.md) to configure the CDK steps.
* * *

## Dynamic provisioningDirect link to heading(dynamic-provisioning)

Dynamic provisioning creates the target infrastructure as part of the application deployment. Harness provisions the infrastructure first and then deploys the application to the newly created resources. Typically, dynamic provisioning is for temporary pre-production environments such as development, test, and QA. Production environments are usually pre-existing.

For dynamic provisioning, add the AWS CDK steps to the **Environment** section of a CD Deploy stage and map the CDK stack outputs to the Infrastructure Definition. Harness then deploys your application to the provisioned infrastructure in the same stage.
- Provision an ECS cluster and deploy a containerized application to it in a single pipeline.
- Create an ephemeral Kubernetes namespace per pull request, deploy to it, and tear it down afterward.
- Provision AWS Lambda infrastructure and deploy the function in the same stage.

### Dynamic provisioning by deployment typeDirect link to heading(dynamic-provisioning-by-deployment-type)

Each Harness deployment type, such as Kubernetes or AWS ECS, requires different CDK stack outputs to be mapped to its infrastructure settings. The following deployment types support dynamic provisioning with AWS CDK. Go to the topic for your deployment type to understand which CDK stack outputs are required.
- [Kubernetes infrastructure](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/define-your-kubernetes-target-infrastructure.md): Also used for Helm, Native Helm, and Kustomize deployment types.
- [AWS ECS](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md): Elastic Container Service deployments.
- [AWS Lambda](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/aws-lambda-deployments.md): Serverless function deployments.
- [Spot Elastigroup](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/spot/spot-deployment.md): Spot instance group deployments.
- [Serverless.com framework for AWS Lambda](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless.md): Serverless Framework deployments on AWS Lambda.
- [Tanzu Application Services](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/tanzu/tanzu-app-services-quickstart.md): Tanzu \(Pivotal Cloud Foundry\) deployments.
- [VM deployments using SSH](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/ssh-ng.md): Traditional virtual machine deployments over SSH.
- [Windows VM deployments using WinRM](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial.md): Windows virtual machine deployments over WinRM.

To configure dynamic provisioning, go to the stage **Environment** tab in your Harness pipeline and select **AWS CDK** as the provisioner.

### Example: ECS infrastructure provisioningDirect link to heading(example-ecs-infrastructure-provisioning)

The following example shows an AWS CDK TypeScript application that provisions infrastructure for an ECS deployment and exposes the stack outputs required by the Harness Infrastructure Definition. Expand the section to review the full application.

ECS CDK application \(TypeScript\)

### Reference CDK outputs in HarnessDirect link to heading(reference-cdk-outputs-in-harness)

In the Harness Infrastructure Definition, you map CDK stack outputs to their corresponding settings using expressions in the format `<+provisioner.STACK_NAME.OUTPUT_NAME>`. For example:
- `<+provisioner.EcsCdkStack.RegionOutput>` references the AWS region output.
- `<+provisioner.EcsCdkStack.ClusterNameOutput>` references the ECS cluster name output.

The `CfnOutput` construct in your CDK application exports stack values that Harness can reference. Each output you define becomes available as an expression variable after the CDK Deploy step completes successfully.

**Two ways to reference stack outputs**

Use the short `<+provisioner.STACK_NAME.OUTPUT_NAME>` form to map an output to an Infrastructure Definition setting during dynamic provisioning. To reference a Deploy step output elsewhere in the pipeline, use the full step path instead, as described in .

![][img-1]

Cluster Details settings with Map Dynamically Provisioned Infrastructure enabled

Go to [Use Harness expressions](../../../../harness-platform/use-harness-platform/variables-and-expressions/harness-variables.md) for more details on expression syntax.
* * *

## Next stepsDirect link to heading(next-steps)
- [AWS CDK Provisioning](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/aws-cdk-provisioning.md): Configure the CDK steps in your pipeline.
- [Build your own CDK image](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/cdk-image-build.md): Customize CDK plugin images with specific versions and dependencies.
- [AWS ECS deployment tutorial](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/aws/ecs/ecs-deployment-tutorial.md): Provision ECS infrastructure with CDK and deploy containerized applications.

| [Previous AWS CDK provisioning](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/aws-cdk-provisioning.md) | [Next Build CDK Images](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/aws-cdk/cdk-image-build.md) |

Last updated 20 hours ago

Was this helpful?
```javascript
class EcsCdkStack extends cdk.Stack {
 constructor(scope: Construct, id: string, props?: cdk.StackProps) {
  super(scope, id, props);

  // Define a VPC (Virtual Private Cloud)
  const vpc = new ec2.Vpc(this, 'MyVpc', {
   maxAzs: 2, // Specify the number of availability zones
  });

  // Create an ECS cluster
  const cluster = new ecs.Cluster(this, 'MyCluster', {
   vpc,
  });

  // Define an ECS Fargate service using a sample container image
  new ecs_patterns.ApplicationLoadBalancedFargateService(this, 'MyFargateService', {
   cluster,
   memoryLimitMiB: 512,
   cpu: 256,
   taskImageOptions: {
    image: ecs.ContainerImage.fromRegistry('amazon/amazon-ecs-sample'),
   },
  });

  // Define an output for the AWS region (CfnOutput exports stack values)
  new cdk.CfnOutput(this, 'RegionOutput', {
   value: cdk.Aws.REGION,
   description: 'AWS region of the stack',
  });

  // Define an output for the ECS cluster name
  new cdk.CfnOutput(this, 'ClusterNameOutput', {
   value: cluster.clusterName,
   description: 'Name of the ECS cluster',
  });
 }
}

const app = new cdk.App();
new EcsCdkStack(app, 'EcsCdkStack');
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic explains AWS Cloud Development Kit \(AWS CDK\) provisioning modes in Harness and provides code examples for common deployment scenarios. AWS CDK allows you to provision infrastructure using familiar programming languages, either independently or as part of a deployment workflow.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
