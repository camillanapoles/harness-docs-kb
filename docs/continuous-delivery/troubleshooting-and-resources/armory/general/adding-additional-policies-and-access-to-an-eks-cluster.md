---
title: "adding-additional-policies-and-access-to-an-eks-cluster"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/adding-additional-policies-and-access-to-an-eks-cluster.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

As environments become more complex and additional security requirements are necessary for the nods and cluster of the environment, some fundamental basics of policies and permissions should be considered for the environment. Depending on the particular security policy of the environment

### PrerequisitesDirect link to heading(prerequisites)

Access to the cluster, roles and policy for the AWS environment

### InstructionsDirect link to heading(instructions)

When deploying the EKS environment, IAM Roles are usually used to manage the security and access available to the environment. The roles and permissions associated to allow Spinnaker to interact with the AWS environment are tied to the **EKS Cluster Node IAM Role** which can be found at:
- Log in to the AWS Management Console\* Go to the EKS Administration portal\* On the left menu select \**Clusters under****Amazon EKS****and select the appropriate cluster name Click on the****Configuration****tab, then the****Compute****tab Click on the appropriate****Node Group*** In the information for the Node Group, there will be an entry regarding the **Node IAM Role ARN**. Access needs to be provided to this role so that the cluster can access the appropriate resources \(e.g. **Secrets Manager** or **S3 Buckets** for the storage of Secrets\)

| [Previous Adding a Lambda Account Overwrites Existing AWS Accounts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/adding-a-lambda-account-overwrites-existing-aws-accounts.md) | [Next Adding Target Groups to the Deployment Pipeline in AWS by Using CloudFormation](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/adding-target-groups-to-the-deployment-pipeline-in-aws-by-using-cloudformation.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.