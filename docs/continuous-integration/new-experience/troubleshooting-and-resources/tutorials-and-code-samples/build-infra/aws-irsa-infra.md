---
title: "aws-irsa-infra"
path: /continuous-integration/new-experience/troubleshooting-and-resources/tutorials-and-code-samples/build-infra/aws-irsa-infra.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Amazon EKS provides a managed Kubernetes service that makes it easier to run Kubernetes clusters on AWS. One of the key security features in EKS is IAM Roles for Service Accounts \(IRSA\), which allows you to associate AWS IAM roles directly with Kubernetes service accounts. This enables workloads in EKS to securely access AWS resources without using static AWS credentials.

Harness provides an easy way to manage Kubernetes deployments using a Kubernetes Delegate, which integrates with EKS and allows seamless CI/CD workflows. In this blog, we will go step-by-step through the process of setting up an EKS cluster, configuring IRSA for cross-account integration, and deploying a Harness Kubernetes Delegate.

### PrerequisitesDirect link to heading(prerequisites)
- A Harness account with access to the Continuous Integration module. If you are new to Harness, you can [sign up for free](https://app.harness.io/auth/#/signup/?&utm_campaign=ci-devrel).
- AWS CLI configured with access keys.
- kubectl installed and configured.
- eksctl for managing EKS clusters.
- IAM roles and policies for cross-account access.

### DesignDirect link to heading(design)

To securely authenticate AWS resources within an EKS cluster, we leverage IAM Roles for Service Accounts \(IRSA\). This method allows Kubernetes workloads to assume an IAM role, enabling fine-grained access control without using long-term credentials like static IAM keys.

The flowchart below illustrates the step-by-step process of setting up IRSA and integrating it with Harness for secure workload deployment:

### Step-by-Step Guide to Setting Up EKS IRSA with HarnessDirect link to heading(step-by-step-guide-to-setting-up-eks-irsa-with-harness)

This section provides a detailed walkthrough of setting up IAM Roles for Service Accounts \(IRSA\) in Amazon EKS and integrating it with Harness for secure workload authentication and deployment. Follow these steps to configure IRSA, create IAM roles, deploy a Kubernetes Delegate in Harness, and verify the setup.

#### Step 1: Login to AWS Using Access KeysDirect link to heading(step-1-login-to-aws-using-access-keys)

Before setting up the EKS cluster, make sure you have configured AWS CLI with your AWS access keys. Run the following command to configure AWS CLI with your access keys:

Alternatively, you can set the AWS access keys as environment variables:

#### Step 2: Enable Fine-Grained IAM Roles for Service Accounts \(IRSA\)Direct link to heading(step-2-enable-fine-grained-iam-roles-for-service-accounts-irsa)

IRSA enables Kubernetes workloads in EKS to securely assume IAM roles and interact with AWS resources like S3, EC2, etc. To enable fine-grained IAM roles for service accounts in EKS, follow the [AWS documentation](https://aws.amazon.com/blogs/opensource/introducing-fine-grained-iam-roles-service-accounts/).

Once enabled, you can create an EKS cluster and associate it with an IAM Identity Provider \(IDP\) for OIDC authentication.

#### Step 3: Create EKS ClusterDirect link to heading(step-3-create-eks-cluster)

To create the EKS cluster, you can use eksctl, a simple CLI tool for creating and managing EKS clusters. Run the following command to create the EKS cluster:

After the cluster is created, verify its status using:

#### Step 4: Associate IAM IDP with EKS ClusterDirect link to heading(step-4-associate-iam-idp-with-eks-cluster)

Next, associate the IAM OIDC identity provider with your EKS cluster. This step allows your Kubernetes service accounts to assume IAM roles. Run the following command:

This command enables OIDC for the EKS cluster, allowing for secure identity federation between AWS IAM and Kubernetes service accounts.

#### Step 5: Create IAM Service AccountDirect link to heading(step-5-create-iam-service-account)

Once OIDC is enabled, you can create an IAM service account for the Kubernetes namespace. This service account will be used by the applications running in the Kubernetes cluster to assume IAM roles.

Run the following command to create the IAM service account:

This creates an IAM service account with the AmazonS3ReadOnlyAccess policy, which grants access to Amazon S3 resources.

#### Step 6: Create Two IAM Roles and Attach PoliciesDirect link to heading(step-6-create-two-iam-roles-and-attach-policies)

You will need two IAM roles with specific policies for your workloads.

**Role-1**

Create Role-1 with the following policies attached:
- DescribeRegions
- AmazonEC2FullAccess
- AmazonS3FullAccess

Additionally, create a custom inline policy with the following JSON to allow assuming the role:

**Role-2**

Create Role-2 with these policies attached:
- AmazonS3FullAccess
- DescribeRegions

#### Step 7: Edit Trust Relationship for Role-1Direct link to heading(step-7-edit-trust-relationship-for-role-1)

After creating Role-1, you need to edit its trust relationship to allow the service account to assume the role. Update the trust relationship with the following JSON:

This allows the service account in your Kubernetes cluster to assume the IAM role.

#### Step 8: Associate Role-1 with Service AccountDirect link to heading(step-8-associate-role-1-with-service-account)

You now need to associate Role-1 with the service account. This step enables the service account to assume the role. Run the following command to annotate the service account with the IAM role ARN:

#### Step 9: Create Kubernetes DelegateDirect link to heading(step-9-create-kubernetes-delegate)

Next, create a Kubernetes Delegate in Harness. This will allow you to use Kubernetes for continuous deployment through Harness.
- Navigate to the Harness UI and create a new Kubernetes Delegate of type Kubernetes-manifest.
- Download the YAML configuration file for the delegate.

#### Step 10: Edit the Delegate YAML FileDirect link to heading(step-10-edit-the-delegate-yaml-file)

Once you have the YAML configuration file for the delegate, you need to modify it to:
- Set the correct name and namespace for the service account.
- Update the ClusterRoleBinding section to use the service account with the attached IAM role. For example, update the ClusterRoleBinding:

Also, ensure the serviceAccountName is set correctly in the Deployment section:

#### Step 11: Apply the YAML FileDirect link to heading(step-11-apply-the-yaml-file)

Apply the modified YAML file to create the Kubernetes Delegate:

#### Step 12: Verify Delegate in Harness UIDirect link to heading(step-12-verify-delegate-in-harness-ui)

Once the delegate is deployed, navigate to the Harness UI to verify that the delegate has connected successfully. You can check the delegate status under the Delegates section in the UI.

### Test the SetupDirect link to heading(test-the-setup)

Once the setup is complete, follow these steps to verify the integration:

#### Create a Kubernetes Cluster ConnectorDirect link to heading(create-a-kubernetes-cluster-connector)
- In the Harness UI, navigate to Connectors → Kubernetes Cluster.
- Select the Kubernetes Delegate that we deployed in the previous steps.
- Save and test the connector to ensure it successfully connects to the EKS cluster.

#### Set Up an AWS Connector for S3 Cache with Cross-Account AccessDirect link to heading(set-up-an-aws-connector-for-s3-cache-with-cross-account-access)
- Go to Connectors → Create AWS Connector.
- Enable Cross-Account Access and provide the IAM Role ARN.
- Select the Kubernetes Delegate that we created.
- Save and test the AWS connector to validate access.

#### Run a Pipeline to Validate the SetupDirect link to heading(run-a-pipeline-to-validate-the-setup)
- Create a pipeline in Harness and add a stage that utilizes the Kubernetes connector.
- Include a step that interacts with an S3 bucket using the AWS connector.
- Execute the pipeline and check the logs to confirm successful execution.
- If the pipeline runs successfully without authentication issues, the setup is complete\! 🚀

### ConclusionDirect link to heading(conclusion)

You’ve now set up an Amazon EKS cluster with IRSA for cross-account integration, configured IAM roles and policies, and deployed a Harness Kubernetes Delegate. This setup enables secure and scalable Kubernetes workloads in EKS that can seamlessly interact with AWS resources.

This configuration ensures that your Kubernetes workloads can assume IAM roles with the appropriate permissions, making your cloud-native applications more secure and efficient. Happy deploying\!

| [Previous Build Infrastructure](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/tutorials-and-code-samples/build-infra.md) | [Next MLOps with Harness](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/tutorials-and-code-samples/mlops.md) |

Last updated 1 month ago

Was this helpful?
```
aws configure
```
```
export AWS_ACCESS_KEY_ID="your-access-key-id"
export AWS_SECRET_ACCESS_KEY="your-secret-access-key"
export AWS_DEFAULT_REGION="us-east-1"
```
```bash
eksctl create cluster --name $cluster_name --region us-east-1
```
```
kubectl get nodes
```
```bash
eksctl utils associate-iam-oidc-provider --cluster $cluster_name --approve
```
```bash
eksctl create iamserviceaccount \

 --name $name \

 --namespace $namespace \

 --cluster $cluster_name \

 --attach-policy-arn arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess \

 --approve
```
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": "sts:AssumeRole",
   "Resource": "arn:aws:iam::aws:policy/AmazonS3FullAccess"
  }
 ]
}
```
```php
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Principal": {
    "Federated": "arn_of_IDP"
   },
   "Action": "sts:AssumeRoleWithWebIdentity",
   "Condition": {
    "StringEquals": {
     "provider_of_IDP:aud": "sts.amazonaws.com",
     "provider_of_IDP:sub": "system:serviceaccount:$namespace:$service_account_name"
    }
   }
  }
 ]
}
```
```php
kubectl annotate serviceaccount $service_account_name \

 -n $namespace \

 eks.amazonaws.com/role-arn=$role_1 --overwrite
```
```
apiVersion: rbac.authorization.k8s.io/v1beta1
kind: ClusterRoleBinding
metadata:
 name: harness-delegate-cluster-admin
subjects:
kind: ServiceAccount
  name: myserviceaccount
  namespace: harness-delegate-ng
roleRef:
 kind: ClusterRole
 name: cluster-admin
 apiGroup: rbac.authorization.k8s.io
```
```
spec:
 serviceAccountName: myserviceaccount
 containers:
image: harness/delegate:latest
   imagePullPolicy: Always
   name: harness-delegate-instance
   ports:
containerPort: 8080
```
```bash
kubectl apply -f harness-delegate.yml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In this tutorial, we’ll walk through the process of setting up an Amazon Elastic Kubernetes Service \(EKS\) cluster with IAM Roles for Service Accounts \(IRSA\) for cross-account integration. Additionally, we will deploy a Harness Kubernetes Delegate to manage the Kubernetes workloads.