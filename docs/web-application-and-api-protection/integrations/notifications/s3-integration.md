---
title: "s3-integration"
path: /web-application-and-api-protection/integrations/notifications/s3-integration.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
## What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to understand:
- The .
- The to set up your Amazon S3 webhook.
- The the S3 webhook.
* * *

## Need for an S3 bucketDirect link to heading(need-for-an-s3-bucket)

The Amazon S3 bucket stores events exported by Traceable, using AWS’s durable and highly available object storage. Traceable securely writes data to the bucket using AWS IAM and short-lived credentials, enabling reliable storage for analysis, SIEM integration, and long-term archiving within your AWS environment.
* * *

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following points before you proceed with the configuration:
- Ensure you have an AWS account.
- Ensure you have a list of available AWS regions in which you wish to configure your S3 bucket. Each region has a specific role ARN, which is required for S3 webhook integration in the later stage. Go to [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.md) for details.
- Ensure you have the list of IAM roles you wish to configure.
* * *

## Configure Amazon S3 for event deliveryDirect link to heading(configure-amazon-s3-for-event-delivery)

You can follow the steps below to configure Amazon S3 and receive events from your account.

### Step 1: Create an S3 bucketDirect link to heading(step-1-create-an-s3-bucket)
1. Create an S3 bucket in your preferred AWS region. Go to [Getting Started with Amazon S3 Using the AWS CLI](https://docs.aws.amazon.com/AmazonS3/latest/userguide/GettingStartedS3CLI.md) for details.
2. Note the **bucket name** and **region**, as you will need them in later steps.

### Step 2: Add the OIDC provider to your AWS accountDirect link to heading(step-2-add-the-oidc-provider-to-your-aws-account)

To obtain the role ARN for S3 integration, you need to add an OpenID Connect \(OIDC\) provider in your AWS account using the `<OIDC_PROVIDER_URL>` of the Amazon EKS cluster. This `<OIDC_PROVIDER_URL>` establishes a trust relationship that allows AWS to trust Traceable running on Amazon EKS as an external identity provider and enables the Traceable SaaS cluster to securely assume IAM roles using short-lived credentials, without managing long-term AWS access keys.

Use the command below to add the `<OIDC_PROVIDER_URL>` to AWS IAM, allowing AWS to trust the identity provider and enable secure IAM role assumption:

Replace the `<OIDC_PROVIDER_URL>` and `<thumbprint_value>` placeholders with the actual values for the relevant Amazon EKS. To retrieve the actual values, contact your Traceable Account Executive.

Once you have created the OIDC provider, note the *OIDC Provider ARN***.**

### Step 3: Create an IAM policy for bucket accessDirect link to heading(step-3-create-an-iam-policy-for-bucket-access)

You can create an IAM policy that allows the role to write events to the S3 bucket using the sample JSON policy below:

You can replace the above S3 `<bucket_name>` placeholder with your actual S3 bucket name.

The above JSON code returns the policy ARN that you can save for later use.

### Step 4: Create the IAM roleDirect link to heading(step-4-create-the-iam-role)

After creating the S3 bucket, you can attach the policy to your bucket created in above. You can set the trust relationship to link the role to the OIDC provider:
- To retrieve the actual `<OIDC_PROVIDER_URL>` value in the above script, contact your Traceable Account Executive.
- To retrieve your `<AWS_ACCOUNT_ID>`, log in to your AWS account and navigate to the IAM Dashboard in the AWS account section. Go to [View AWS Account ID](https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-id.md) for details.

To get the value for `<OIDC_PROVIDER_URL>`, remove the scheme \(`https://`\) from the *OIDC provider URL*. Make a note of the IAM Role ARN.

#### ExampleDirect link to heading(example)
- Full URL: `https://oidc.eks.us-east-1.amazonaws.com/id/11111111111111111111111111111111`
- Without scheme: `oidc.eks.us-east-1.amazonaws.com/id/11111111111111111111111111111111`

### Step 5: Configure the integrationDirect link to heading(step-5-configure-the-integration)

To complete your configuration, navigate to **Settings** \(\) → **Configuration** → **Notifications** page, and click **Create channel**. In the **Create Channel** window, enable the **S3 webhook** toggle, and complete the following steps:
1. Specify the **S3 bucket name**.
2. Select the **AWS region** in which your S3 bucket is configured. Go to for details.
3. Paste the **IAM Role ARN** created above in .

The following interactive demo walks you through the steps to navigate and integrate the configuration.

| [Previous Notification](../../../web-application-and-api-protection/integrations/notifications/notification.md) | [Next Notification Types and Field Definitions](../../../web-application-and-api-protection/integrations/notifications/notification-types-and-field-definitions.md) |

Last updated 1 month ago

Was this helpful?
```bash
aws iam create-open-id-connect-provider --url <OIDC_PROVIDER_URL> --client-id-list sts.amazonaws.com --thumbprint-list <thumbprint_value>
```
```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "VisualEditor0",
            "Effect": "Allow",
            "Action": [
                "s3:AbortMultipartUpload",
                "s3:PutObjectLegalHold",
                "s3:PutObject"
            ],
            "Resource": "arn:aws:s3:::<bucket_name>/*"
        }
    ]
}
```
```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Federated": "arn:aws:iam::<AWS_ACCOUNT_ID>:<OIDC_PROVIDER_URL>" //The <AWS_ACCOUNT_ID> and <OIDC_PROVIDER_URL> are placeholders for the actual values.
            },
            "Action": "sts:AssumeRoleWithWebIdentity",
            "Condition": {
                "StringLike": {
                    "<oidc_provider_url>:aud": "sts.amazonaws.com",
                    "<oidc_provider_url>:sub": "system:serviceaccount:traceable:*"  
                }
            }
        }
    ]
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Amazon S3 is a fully managed object storage service for secure and reliable data storage. Traceable integrates with S3 to automatically export events to your S3 bucket. Using IAM and OIDC-based role assumption with short-lived, least-privilege credentials, this integration ensures secure, compliant, and scalable storage for analysis, SIEM integration, or long-term retention.