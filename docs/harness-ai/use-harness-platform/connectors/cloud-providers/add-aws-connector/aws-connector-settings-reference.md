---
title: "Exec into the delegate pod"
path: /harness-ai/use-harness-platform/connectors/cloud-providers/add-aws-connector/aws-connector-settings-reference.md
depth: 5
in_degree: 4
out_degree: 13
images_b64: 2
---
# Exec into the delegate pod
kubectl exec -it <delegate-pod-name> -n harness-delegate-ng -- /bin/bash

# Verify IRSA environment variables are set
echo $AWS_ROLE_ARN
echo $AWS_WEB_IDENTITY_TOKEN_FILE

# Verify the token file exists
ls -la $AWS_WEB_IDENTITY_TOKEN_FILE
```
```bash
# Install AWS CLI if not already present
microdnf install unzip
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
./aws/install

# Verify current identity
aws sts get-caller-identity

# Test access to AWS services (example: S3)
aws s3 ls

# Test access to ECR
aws ecr list-images --repository-name <your-repo-name>
```
```bash
# Assume the cross-account role
export $(printf "AWS_ACCESS_KEY_ID=%s AWS_SECRET_ACCESS_KEY=%s AWS_SESSION_TOKEN=%s" \
$(aws sts assume-role \
--role-arn "arn:aws:iam::TARGET_ACCOUNT:role/target-role" \
--role-session-name TestSession \
--query "Credentials.[AccessKeyId,SecretAccessKey,SessionToken]" \
--output text))

# Verify assumed role identity
aws sts get-caller-identity

# Test operations in target account
aws s3 ls
aws ecr list-images --repository-name <repo-name>
```
```
{
"UserId": "AROAXXXXXXXXXX:botocore-session-1234567890",
"Account": "123456789012",
"Arn": "arn:aws:sts::123456789012:assumed-role/your-irsa-role/botocore-session-1234567890"
}
```
```
{
"status": "ok",
"result": {
"cloud": "aws",
"creds": {
"access_key_id": "ASIA****************",
"secret_access_key": "****************************************",
"session_token": "IQoJb3JpZ2luX2***************************",
"expiration": "2099-12-31T23:59:59Z"
}
}
}
```
```
connector:
name: aws-test-oidc
identifier: testoidc
type: Aws
spec:
credential:
type: OidcAuthentication
spec:
iamRoleArn: arn:aws:iam::806630305776:role/test-automation
oidcSessionTagKeys:
     - environment_id
     - environment_type
     - connector_name
     - delegate_selectors
region: us-east-1
delegateSelectors:
   - aws
executeOnDelegate: true
```
```
connector:
name: aws-sm-oidc
identifier: awssmoidc
type: AwsSecretManager
spec:
credential:
type: OidcAuthentication
spec:
iamRoleArn: arn:aws:iam::806630305776:role/test-automation
oidcSessionTagKeys:
     - account_id
     - delegate_selectors
     - triggered_by_name
     - pipeline_id
region: us-east-1
delegateSelectors:
   - aws
executeOnDelegate: true
```
```
connector:
name: aws-kms-oidc
identifier: testkms2
type: AwsKms
spec:
credential:
type: OidcAuthentication
spec:
iamRoleArn: arn:aws:iam::806630305776:role/test-automation
oidcSessionTagKeys:
     - account_id
     - delegate_selectors
     - pipeline_id
     - connector_id
kmsArnInPlainText: arn:aws:kms:us-east-1:806630305776:key/019d3436-6083-42a2-81cf-cfbd678742d6
region: us-east-1
delegateSelectors:
   - aws
executeOnDelegate: true
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Effect": "Allow",
"Principal": {
"Federated": "arn:aws:iam::806630305776:oidc-provider/app.harness.io/ng/api/oidc/account/YOUR_ACCOUNT_ID"
},
"Action": [
"sts:AssumeRoleWithWebIdentity",
"sts:TagSession"
],
"Condition": {
"StringEquals": {
"app.harness.io/ng/api/oidc/account/YOUR_ACCOUNT_ID:aud": "sts.amazonaws.com"
}
}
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
"Federated": "arn:aws:iam::806630305776:oidc-provider/qa.harness.io/ng/api/oidc/account/YOUR_ACCOUNT_ID"
},
"Action": [
"sts:AssumeRoleWithWebIdentity",
"sts:TagSession"
],
"Condition": {
"StringEquals": {
"qa.harness.io/ng/api/oidc/account/YOUR_ACCOUNT_ID:aud": "sts.amazonaws.com"
},
"StringLike": {
"aws:RequestTag/delegate_selectors": "*aws*",
"aws:RequestTag/pipeline_id": "*deploy-prod*"
}
}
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
"Action": [
"secretsmanager:GetSecretValue",
"secretsmanager:DescribeSecret"
],
"Resource": "arn:aws:secretsmanager:us-east-1:123456789012:secret:prod/*",
"Condition": {
"StringEquals": {
"aws:PrincipalTag/environment_type": "Production"
}
}
},
{
"Effect": "Allow",
"Action": [
"secretsmanager:GetSecretValue",
"secretsmanager:DescribeSecret"
],
"Resource": "arn:aws:secretsmanager:us-east-1:123456789012:secret:dev/*",
"Condition": {
"StringEquals": {
"aws:PrincipalTag/environment_type": "PreProduction"
}
}
}
]
}
```
```
{
"sub": "account_identifier",
"aud": "sts.amazonaws.com",
"iss": "https://app.harness.io/ng/api/oidc/account/YOUR_ACCOUNT_ID",
"exp": 1234567890,
"iat": 1234567890,
"https://aws.amazon.com/tags/principal_tags/environment_id": "prod_environment",
"https://aws.amazon.com/tags/principal_tags/environment_type": "Production",
"https://aws.amazon.com/tags/principal_tags/pipeline_id": "deploy_prod",
"https://aws.amazon.com/tags/principal_tags/delegate_selectors": "+aws+prod+"
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "AllowDeployProdPipelineOnly",
"Effect": "Allow",
"Action": ["s3:*"],
"Resource": "*",
"Condition": {
"StringEquals": {
"aws:PrincipalTag/pipeline_id": "deploy-prod"
}
}
}
]
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "AllowExactDelegateSelector",
"Effect": "Allow",
"Action": ["s3:*"],
"Resource": "*",
"Condition": {
"StringEquals": {
"aws:PrincipalTag/delegate_selectors": "+prod-delegate+"
}
}
}
]
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "AllowIfEitherDelegatePresent",
"Effect": "Allow",
"Action": ["s3:*"],
"Resource": "*",
"Condition": {
"StringLike": {
"aws:PrincipalTag/delegate_selectors": [
"*+prod-delegate+*",
"*+aws-delegate+*"
]
}
}
}
]
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "AllowProdDelegateOnDeployProdPipeline",
"Effect": "Allow",
"Action": [
"secretsmanager:GetSecretValue",
"secretsmanager:DescribeSecret"
],
"Resource": "arn:aws:secretsmanager:us-east-1:123456789012:secret:prod/*",
"Condition": {
"StringLike": {
"aws:PrincipalTag/delegate_selectors": "*+prod-delegate+*"
},
"StringEquals": {
"aws:PrincipalTag/pipeline_id": "deploy-prod"
}
}
}
]
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "AllowS3",
"Effect": "Allow",
"Action": ["s3:*"],
"Resource": "*"
},
{
"Sid": "DenyUnlessDelegateSelector1Present",
"Effect": "Deny",
"Action": ["s3:*"],
"Resource": "*",
"Condition": {
"StringNotLike": {
"aws:PrincipalTag/delegate_selectors": "*+delegate-selector-1+*"
}
}
},
{
"Sid": "DenyUnlessDelegateSelector2Present",
"Effect": "Deny",
"Action": ["s3:*"],
"Resource": "*",
"Condition": {
"StringNotLike": {
"aws:PrincipalTag/delegate_selectors": "*+delegate-selector-2+*"
}
}
}
]
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "AllowConnectorValidation",
"Effect": "Allow",
"Action": ["ec2:DescribeRegions"],
"Resource": "*"
},
{
"Sid": "RestrictDeploymentsByDelegate",
"Effect": "Allow",
"Action": ["cloudformation:*"],
"Resource": "*",
"Condition": {
"StringLike": {
"aws:PrincipalTag/delegate_selectors": "*+your-delegate-selector+*"
}
}
}
]
}
```
```
"TransactionInProgressException",
"RequestTimeout",
"RequestTimeoutException",
"IDPCommunicationError",
500,
502,
503,
504,
"RequestTimeTooSkewed",
"RequestExpired",
"InvalidSignatureException",
"SignatureDoesNotMatch",
"AuthFailure",
"RequestInTheFuture",
"IOException"
```
```
"Throttling",
"ThrottlingException",
"ThrottledException",
"ProvisionedThroughputExceededException",
"SlowDown",
"TooManyRequestsException",
"RequestLimitExceeded",
"BandwidthLimitExceeded",
"RequestThrottled",
"RequestThrottledException",
"EC2ThrottledException",
"PriorRequestNotComplete",
"429 Too Many Requests"
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Effect": "Allow",
"Action": [
"eks:DescribeCluster",
"eks:ListClusters",
"eks:ListNodegroups",
"sts:GetCallerIdentity",
"ec2:DescribeRegions",
],
"Resource": "*"
}
]
}
```
```
apiVersion: v1
kind: ServiceAccount
metadata:
name: harness-oidc-sa
namespace: harness-delegate-ng
annotations:
eks.amazonaws.com/role-arn: arn:aws:iam::479370281431:role/mayank-harness-oidc-test
```
```
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
name: harness-oidc-role
namespace: cd-k8s-qa-sanity
rules:
 - apiGroups: ["*"]
resources: ["*"]
verbs: ["*"]

---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
name: harness-oidc-binding
namespace: cd-k8s-qa-sanity
subjects:
 - kind: ServiceAccount
name: harness-oidc-sa
namespace: harness-delegate-ng
roleRef:
kind: Role
name: harness-oidc-role
apiGroup: rbac.authorization.k8s.io
```
```
eksctl create cluster CLUSTER_NAME
```
```bash
aws eks list-fargate-profiles --cluster-name cdp-eks-cluster
```
```bash
aws eks create-fargate-profile --fargate-profile-name test-fargate-profile --cluster-name cdp-eks-cluster --pod-execution-role-arn arn:aws:iam::XXXXX:role/AmazonEKSFargatePodExecutionRole --selectors "namespace=sainath-test, labels={infra=fargate}"
```
```bash
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip" unzip awscliv2.zip
./aws/install
```
```bash
eksctl create iamserviceaccount --cluster=cdp-eks-cluster --name=<cluster-name> --namespace=harness-delegate --attach-policy-arn=
```
```bash
kubectl apply -f ~/Desktop/new/harness-delegate-kubernetes/harness-delegate.yaml
```
```
aws sts get-caller-identity
```
```bash
apt-get update && apt-get install -yy less
```
```bash
eksctl get nodegroups --cluster=cdp-eks-cluster
```
```bash
eksctl create iamserviceaccount --cluster=<clusterName> --name=<serviceAccountName> --tags "Owner=Owner_Name,Team=Team_Name" --override-existing-serviceaccounts
```
```bash
kubectl describe pod test-new-xicobc-0 -n harness-delegate | grep AWS_WEB_IDENTITY_TOKEN_FILE:
```
```php
apiVersion: v1
clusters:
 - cluster:
server: $cluster_endpoint
certificate-authority-data: $certificate_data
name: arn:aws:eks:$region_code:$account_id:cluster/$cluster_name
contexts:
 - context:
cluster: arn:aws:eks:$region_code:$account_id:cluster/$cluster_name
user: arn:aws:eks:$region_code:$account_id:cluster/$cluster_name
name: arn:aws:eks:$region_code:$account_id:cluster/$cluster_name
current-context: arn:aws:eks:$region_code:$account_id:cluster/$cluster_name
kind: Config
preferences: {}
users:
 - name: arn:aws:eks:$region_code:$account_id:cluster/$cluster_name
user:
exec:
apiVersion: client.authentication.k8s.io/v1beta1
command: aws-iam-authenticator
args:
     - "token"
     - "-i"
     - "$cluster_name"
```
```bash
// Download aws-iam-authenticator
curl -Lo aws-iam-authenticator https://github.com/kubernetes-sigs/aws-iam-authenticator/releases/download/v0.5.9/aws-iam-authenticator_0.5.9_linux_amd64
chmod +x ./aws-iam-authenticator
// Add the binary to PATH
mv ./aws-iam-authenticator /usr/local/bin
// Verify the binary
aws-iam-authenticator help
```
```
apiVersion: v1
kind: Namespace
metadata:
name: harness-delegate

---

apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
name: harness-delegate-cluster-admin
subjects:
 - kind: ServiceAccount
# name: default
name: cdp-delegate
namespace: harness-delegate
roleRef:
kind: ClusterRole
name: cluster-admin
apiGroup: rbac.authorization.k8s.io

---

apiVersion: v1
kind: Secret
metadata:
name: eks-test-new-proxy
namespace: harness-delegate
type: Opaque
data:
# Enter base64 encoded username and password, if needed
PROXY_USER: ""
PROXY_PASSWORD: ""

---

apiVersion: apps/v1
kind: Deployment
metadata:
labels:
harness.io/name: eks-test-new
name: eks-test-new
namespace: harness-delegate-ng
spec:
replicas: 1
minReadySeconds: 120
selector:
matchLabels:
harness.io/name: eks-test-new
template:
metadata:
labels:
harness.io/name: eks-test-new
annotations:
prometheus.io/scrape: "true"
prometheus.io/port: "3460"
prometheus.io/path: "/api/metrics"
spec:
terminationGracePeriodSeconds: 600
restartPolicy: Always
containers:
   - image: docker.io/harness/delegate:23.10.81202
imagePullPolicy: Always
name: delegate
securityContext:
allowPrivilegeEscalation: false
runAsUser: 0
ports:
     - containerPort: 8080
resources:
limits:
memory: "2048Mi"
requests:
cpu: "0.5"
memory: "2048Mi"
livenessProbe:
httpGet:
path: /api/health
port: 3460
scheme: HTTP
initialDelaySeconds: 10
periodSeconds: 10
failureThreshold: 3
startupProbe:
httpGet:
path: /api/health
port: 3460
scheme: HTTP
initialDelaySeconds: 30
periodSeconds: 10
failureThreshold: 15
envFrom:
    - secretRef:
name: newdel-account-token
env:
    - name: JAVA_OPTS
value: "-Xms64M"
    - name: ACCOUNT_ID
value: YOUR_ACCOUNT_ID
    - name: MANAGER_HOST_AND_PORT
value: https://app.harness.io
    - name: DELEGATE_NAME
value: eks-test-new
    - name: DELEGATE_TYPE
value: "KUBERNETES"
    - name: DELEGATE_NAMESPACE
valueFrom:
fieldRef:
fieldPath: metadata.namespace
    - name: INIT_SCRIPT
value: ""
    - name: DELEGATE_DESCRIPTION
value: ""
    - name: DELEGATE_TAGS
value: ""
    - name: NEXT_GEN
value: "true"
    - name: DELEGATE_CPU_THRESHOLD
value: "80"

---

apiVersion: autoscaling/v1
kind: HorizontalPodAutoscaler
metadata:
name: eks-test-new-hpa
namespace: harness-delegate-ng
labels:
harness.io/name: eks-test-new
spec:
scaleTargetRef:
apiVersion: apps/v1
kind: Deployment
name: newdel
minReplicas: 1
maxReplicas: 1
targetCPUUtilizationPercentage: 99

---

kind: Role
apiVersion: rbac.authorization.k8s.io/v1
metadata:
name: upgrader-cronjob
namespace: harness-delegate-ng
rules:
 - apiGroups: ["batch", "apps", "extensions"]
resources: ["cronjobs"]
verbs: ["get", "list", "watch", "update", "patch"]
 - apiGroups: ["extensions", "apps"]
resources: ["deployments"]
verbs: ["get", "list", "watch", "create", "update", "patch"]

---

kind: RoleBinding
apiVersion: rbac.authorization.k8s.io/v1
metadata:
name: newdel-upgrader-cronjob
namespace: harness-delegate-ng
subjects:
 - kind: ServiceAccount
name: upgrader-cronjob-sa
namespace: harness-delegate-ng
roleRef:
kind: Role
name: upgrader-cronjob
apiGroup: ""

---

apiVersion: v1
kind: ServiceAccount
metadata:
name: upgrader-cronjob-sa
namespace: harness-delegate-ng

---

apiVersion: v1
kind: Secret
metadata:
name: newdel-upgrader-token
namespace: harness-delegate-ng
type: Opaque
data:
UPGRADER_TOKEN: "YOUR_UPGRADER_TOKEN"

---

apiVersion: v1
kind: ConfigMap
metadata:
name: newdel-upgrader-config
namespace: harness-delegate-ng
data:
config.yaml: |
mode: Delegate
dryRun: false
workloadName: newdel
namespace: harness-delegate-ng
containerName: delegate
delegateConfig:
accountId: YOUR_ACCOUNT_ID
managerHost: https://app.harness.io

---

apiVersion: batch/v1
kind: CronJob
metadata:
labels:
harness.io/name: newdel-upgrader-job
name: newdel-upgrader-job
namespace: harness-delegate-ng
spec:
schedule: "0 */1 * * *"
concurrencyPolicy: Forbid
startingDeadlineSeconds: 20
jobTemplate:
spec:
template:
spec:
serviceAccountName: upgrader-cronjob-sa
restartPolicy: Never
containers:
     - image: docker.io/harness/upgrader:latest
name: upgrader
imagePullPolicy: Always
envFrom:
      - secretRef:
name: newdel-upgrader-token
volumeMounts:
       - name: config-volume
mountPath: /etc/config
volumes:
      - name: config-volume
configMap:
name: newdel-upgrader-config
```
```
{
"Statement": [
{
"Action": [
"apigateway:*",
"cloudformation:CancelUpdateStack",
"cloudformation:ContinueUpdateRollback",
"cloudformation:CreateChangeSet",
"cloudformation:CreateStack",
"cloudformation:CreateUploadBucket",
"cloudformation:DeleteStack",
"cloudformation:Describe*",
"cloudformation:EstimateTemplateCost",
"cloudformation:ExecuteChangeSet",
"cloudformation:Get*",
"cloudformation:List*",
"cloudformation:UpdateStack",
"cloudformation:UpdateTerminationProtection",
"cloudformation:ValidateTemplate",
"dynamodb:CreateTable",
"dynamodb:DeleteTable",
"dynamodb:DescribeTable",
"dynamodb:DescribeTimeToLive",
"dynamodb:UpdateTimeToLive",
"ec2:AttachInternetGateway",
"ec2:AuthorizeSecurityGroupIngress",
"ec2:CreateInternetGateway",
"ec2:CreateNetworkAcl",
"ec2:CreateNetworkAclEntry",
"ec2:CreateRouteTable",
"ec2:CreateSecurityGroup",
"ec2:CreateSubnet",
"ec2:CreateTags",
"ec2:CreateVpc",
"ec2:DeleteInternetGateway",
"ec2:DeleteNetworkAcl",
"ec2:DeleteNetworkAclEntry",
"ec2:DeleteRouteTable",
"ec2:DeleteSecurityGroup",
"ec2:DeleteSubnet",
"ec2:DeleteVpc",
"ec2:Describe*",
"ec2:DetachInternetGateway",
"ec2:ModifyVpcAttribute",
"events:DeleteRule",
"events:DescribeRule",
"events:ListRuleNamesByTarget",
"events:ListRules",
"events:ListTargetsByRule",
"events:PutRule",
"events:PutTargets",
"events:RemoveTargets",
"iam:AttachRolePolicy",
"iam:CreateRole",
"iam:DeleteRole",
"iam:DeleteRolePolicy",
"iam:DetachRolePolicy",
"iam:GetRole",
"iam:PassRole",
"iam:PutRolePolicy",
"iot:CreateTopicRule",
"iot:DeleteTopicRule",
"iot:DisableTopicRule",
"iot:EnableTopicRule",
"iot:ReplaceTopicRule",
"kinesis:CreateStream",
"kinesis:DeleteStream",
"kinesis:DescribeStream",
"lambda:*",
"logs:CreateLogGroup",
"logs:DeleteLogGroup",
"logs:DescribeLogGroups",
"logs:DescribeLogStreams",
"logs:FilterLogEvents",
"logs:GetLogEvents",
"logs:PutSubscriptionFilter",
"s3:CreateBucket",
"s3:DeleteBucket",
"s3:DeleteBucketPolicy",
"s3:DeleteObject",
"s3:DeleteObjectVersion",
"s3:GetObject",
"s3:GetObjectVersion",
"s3:ListAllMyBuckets",
"s3:ListBucket",
"s3:PutBucketNotification",
"s3:PutBucketPolicy",
"s3:PutBucketTagging",
"s3:PutBucketWebsite",
"s3:PutEncryptionConfiguration",
"s3:PutObject",
"sns:CreateTopic",
"sns:DeleteTopic",
"sns:GetSubscriptionAttributes",
"sns:GetTopicAttributes",
"sns:ListSubscriptions",
"sns:ListSubscriptionsByTopic",
"sns:ListTopics",
"sns:SetSubscriptionAttributes",
"sns:SetTopicAttributes",
"sns:Subscribe",
"sns:Unsubscribe",
"states:CreateStateMachine",
"states:DeleteStateMachine"
],
"Effect": "Allow",
"Resource": "*"
}
],
"Version": "2012-10-17"
}
```
```
...
    - name: INIT_SCRIPT
value: ""
...
```
```bash
...
    - name: INIT_SCRIPT
value: |-
#!/bin/bash
echo "Start"
export DEBIAN_FRONTEND=noninteractive
echo "non-inte"
apt-get update
echo "updagte"
apt install -yq npm
echo "npm"
npm install -g serverless@v2.50.0
echo "Done"
...
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness uses AWS connectors for activities such as obtaining artifacts, building and deploying services, and verifying deployments.

This topic describes settings and permissions for AWS connectors.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- The required for services such as AWS S3 and Elastic Container Registry \(ECR\).
- The , including credentials options, cross-account access, and backoff strategy.
- How to using an AWS connector.
- The settings required for deployments.

## AWS permissions and policiesDirect link to heading(aws-permissions-and-policies)

The AWS role policy requirements depend on what AWS services you are using for your artifacts and target infrastructure.

Consider the following user and access type requirements:
- **User:** Harness requires that the IAM user can make API requests to AWS. Go to [Creating an IAM User in Your AWS Account](http://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.md) to create an IAM user with API access.
- **User Access Type: Programmatic access:** This enables an access key ID and secret access key for the AWS API, CLI, SDK, and other development tools.
- **DescribeRegions:** Required for all AWS Cloud Provider connections by default. This requirement can be removed by enabling the `CDS_AWS_DESCRIBE_REGIONS_OPTIONAL` feature flag. For details, go to .

The AWS [IAM Policy Simulator](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.md) is useful for evaluating policies and access.

### DescribeRegions and connector validationDirect link to heading(describeregions-and-connector-validation)

The [DescribeRegions](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeRegions.md) action is required for all AWS connectors regardless of what AWS service you are using for your target or build infrastructure.

Harness needs a policy with the `DescribeRegions` action so that it can list the available regions when you define your target architecture. To do this, create a [Customer Managed Policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.md#customer-managed-policies), add the `DescribeRegions` action to list those regions, and add that to any role used by the connector.

For example:

**DescribeRegions - Optional**

**NOTE**

This behavior is controlled by the feature flag `CDS_AWS_DESCRIBE_REGIONS_OPTIONAL`. Contact [Harness Support](mailto:support@harness.io) to enable it on your account. This feature requires Harness Delegate version `889xx` or later.

When this feature flag is enabled, Harness uses `sts:GetCallerIdentity` instead of `ec2:DescribeRegions` to validate connector credentials. The STS `GetCallerIdentity` API requires no IAM permissions and always succeeds with valid credentials, regardless of which AWS services your account uses. This means no additional IAM policy is needed for connector validation, unblocking customers who only use non-EC2 services such as S3, ECR, ECS, or Lambda.

### AWS S3 permissions and policiesDirect link to heading(aws-s3-permissions-and-policies)

Harness requires several policies to , , or both . The policies you need depend on how you plan to use the connector in Harness.

Make sure your policy declarations allow the necessary `Resource` access for the capacity in which you plan to use the connector. Be mindful of object-level and bucket-level access for [Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-arn-format.md) in your policy declarations.

Declarations like `"Resource": "*"` or `"Resource": "arn:aws:s3:::your-s3-bucket"` allow access to bucket-level data that is required for functions like `"Action": "s3:ListBucket"`.

Declarations like `"Resource": "arn:aws:s3:::bucket-name/*"` limit access to object-level data, such as the contents of the bucket, and prevent access to higher-level data.

You can either use a single expression, like `"Resource": "*"`, or create separate declarations for different actions, for example:

**Read from AWS S3**

There are two required policies to read from AWS S3:
- `AmazonS3ReadOnlyAccess` managed policy
- A [Customer Managed Policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.md#customer-managed-policies) you create using `ec2:DescribeRegions` \(required unless the `CDS_AWS_DESCRIBE_REGIONS_OPTIONAL` feature flag is enabled\)

AmazonS3ReadOnlyAccess managed policy
- **Policy Name:** `AmazonS3ReadOnlyAccess`
- **Policy ARN:** `arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess`
- **Description:** `Provides read-only access to all buckets via the AWS Management Console`
- **Policy JSON:**

ec2:DescribeRegions customer managed policy
- **Policy Name:** Any name, such as `HarnessS3`
- **Description:** `Harness S3 policy that uses EC2 permissions.`
- **Policy JSON:**

**Write to AWS S3**

There are two [Customer Managed Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.md#customer-managed-policies) required to write to AWS S3. The `ec2:DescribeRegions` policy is only required if the `CDS_AWS_DESCRIBE_REGIONS_OPTIONAL` feature flag is not enabled.

S3 write customer managed policy
- **Policy Name:** `HarnessS3Write`
- **Description:** `Custom policy for pushing to S3.`
- **Policy JSON:**

ec2:DescribeRegions customer managed policy

**Read and Write to AWS S3**

You can have a single policy that reads and writes to an S3 bucket.

Go to the following AWS documentation to configure a single read-and-write policy:
- [Allow read and write access to objects in an S3 Bucket](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket.md) to write the policy JSON.
- [Allow read and write access to objects in an S3 Bucket, programmatically and in the console](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket-console.md) to add console access to the same policy.

JSON example: S3 read and write policy

Here is an example of an S3 read and write policy declaration that includes AWS console access:

**Cross-account bucket access**

If you want to use an S3 bucket that is in a separate account than the account provided in your , you can grant cross-account bucket access. Go to the AWS documentation on [Bucket Owner Granting Cross-Account Bucket Permissions](https://docs.aws.amazon.com/AmazonS3/latest/dev/example-walkthroughs-managing-access-example2.md) to configure the bucket policy for cross-account access.

### AWS Elastic Container Registry \(ECR\) permissions and policiesDirect link to heading(aws-elastic-container-registry-ecr-permissions-and-policies)

Use these policies to pull or push to ECR. Go to the AWS documentation about [AWS managed policies for Amazon Elastic Container Registry](https://docs.aws.amazon.com/AmazonECR/latest/userguide/security-iam-awsmanpol.md) to review the full list of managed ECR policies.

Pull from ECR policy
- **Policy Name:** `AmazonEC2ContainerRegistryReadOnly`
- **Policy ARN:** `arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryReadOnly`
- **Description:** `Provides read-only access to Amazon EC2 Container Registry repositories.`
- **Policy JSON:**

Push to ECR
- **Policy Name:** `AmazonEC2ContainerRegistryFullAccess`
- **Policy ARN:** `arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryFullAccess`
- **Policy JSON:**

### AWS CloudFormation policiesDirect link to heading(aws-cloudformation-policies)

The required policies depend on what you are provisioning. Here are some examples:

Example: Create and manage EKS clusters

This example policy gives full access to create and manage EKS clusters.

Example: Limited permissions for EKS clusters

This example policy gives limited permission to EKS clusters.

### FargateDirect link to heading(fargate)

Amazon requires the Amazon EKS Pod execution role to run pods on the AWS Fargate infrastructure. Go to [Amazon EKS Pod execution IAM role](https://docs.aws.amazon.com/eks/latest/userguide/pod-execution-role.md) in the AWS documentation to create the pod execution role.

If you deploy pods to Fargate nodes in an EKS cluster, and your nodes needs IAM credentials, you must configure IRSA in your AWS EKS configuration \(and then select the **Use IRSA** option for your connector credentials in Harness\). This is due to [Fargate limitations](https://docs.aws.amazon.com/eks/latest/userguide/fargate.md).

## Harness AWS connector settingsDirect link to heading(harness-aws-connector-settings)

The AWS connector has the following settings.

### Basic settingsDirect link to heading(basic-settings)

Configure the following basic settings for the connector.
- **Name:** The name for the connector.
- **Id:** [Entity Identifier.](../../../../../harness-ai/use-harness-platform/references/entity-identifier-reference.md)
- **Description:** Optional text string.
- **Tags**: Optional .

### CredentialsDirect link to heading(credentials)

Specify the credentials that enable Harness to connect your AWS account. There are five primary options.

The **Assume IAM role on Delegate** option assumes the SA of the delegate.

This is often the simplest method for connecting Harness to your AWS account and services. Make sure the IAM roles attached to the nodes have the right access.

Once you select this option, you can select a delegate in the next step of AWS connector creation. Typically, the delegate runs in the target infrastructure \(such as in an EKS cluster\).

**Assume IAM Role vs Use IRSA**

There are some instances where you need to use the **Use IRSA** option instead of the **Assume IAM role on Delegate** option:
- The **Assume IAM role on Delegate** option is not valid for IAM roles for service accounts \(IRSA\).
- If your Harness Delegate is in an EKS cluster that uses IRSA, you must select **Use IRSA**.
- If you deploy pods to Fargate nodes in an EKS cluster, and your nodes needs IAM credentials, you must configure IRSA in your AWS EKS configuration and select the **Use IRSA** option for your connector credentials. This is due to [Fargate limitations](https://docs.aws.amazon.com/eks/latest/userguide/fargate.md).

With the **AWS Access Key** option, you provide the [Access Key and Secret Access Key](https://docs.aws.amazon.com/general/latest/gr/aws-sec-cred-types.md#access-keys-and-secret-access-keys) of the IAM Role to use for the AWS account. You can use [Harness Text Secrets](../../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md) for both.

Harness also supports JET \(JWT-based Enterprise Token\) identity tokens for authentication and authorization across the following AWS services:
- Amazon EKS \(Elastic Kubernetes Service\)
- Amazon ASG \(Auto Scaling Groups\)
- WinRM \(Windows Remote Management\)
- SSH \(Secure Shell\)
- Amazon ECS \(Elastic Container Service\)
- AWS CloudFormation
- AWS SAM \(Serverless Application Model\)

To obtain a JET identity token, authenticate with your identity provider using your credentials and request a token through their API.

Additionally, this option requires Harness Delegate version 24.09.84100 or later.

**JSON secret mapping**

You can store multiple AWS credential fields \(`access key`, `secret key`, `session token`\) in a single JSON-formatted secret and map individual fields using JSONPath dot notation. This is useful for AWS STS temporary credentials or external credential management systems that export credentials as JSON.

**Delegate support**: This option requires Harness Delegate version 894xx or later.

**FEATURE AVAILABILITY**
- This feature is currently behind the feature flag `PL_CONNECTOR_JSON_CREDENTIAL_MAPPING`. Contact [Harness Support](mailto:support@harness.io) to enable this feature for your account.

**JSON secret formats**

**Field mappings**
- Access Key Mapping: `access_key`
- Secret Key Mapping: `secret_key`
- Session Token Mapping: `session_token`

**Field mappings \(JSONPath dot notation\)**
- Access Key Mapping: `Credentials.AccessKeyId`
- Secret Key Mapping: `Credentials.SecretAccessKey`
- Session Token Mapping: `Credentials.SessionToken`

**Configuration steps**

Create a secret in your secret manager with your AWS credentials in JSON format:
1. In Harness, go to **Project Settings** -> **Secrets** and .
2. When configuring the AWS connector, select **JSON Secret** as the **Authentication** method.
3. Select your **JSON secret**.
4. Configure the JSONPath mappings for `access key`, `secret key`, and optionally `session token` based on your JSON structure.
5. Click **Continue**.

**JSONPath dot notation**

Use dots \(`.`\) to navigate nested JSON structures:
- Simple key: `username` → accesses `{"username": "value"}`
- Nested path: `parent.child` → accesses `{"parent": {"child": "value"}}`
- Deep nesting: `a.b.c` → accesses `{"a": {"b": {"c": "value"}}}`

**AVOID LITERAL DOTS IN JSON KEY NAMES**

Do not use literal dots in JSON key names \(for example, `"aws.key"`\). The JSONPath parser treats dots as path separators. Use underscores \(`aws_key`\) or camelCase \(`awsKey`\) instead.

The **Use IRSA** option allows the Harness Kubernetes delegate in AWS EKS to use a specific IAM role when making authenticated requests to resources. This option is also necessary if the delegate uses IRSA on an EKS cluster with OIDC Provider.

This configuration has been tested only on clusters created with eksctl. If you create the cluster using another method, such as Terraform or CloudFormation, unknown issues might occur.

By default, the Harness Kubernetes delegate uses a ClusterRoleBinding to the **default** service account. Instead, with this option, you can use AWS [IAM roles for service accounts \(IRSA\)](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.md) to associate a specific IAM role with the service account used by the Harness Kubernetes delegate.

Perform the following steps to configure IRSA:
1. Verify your firewall policy and make sure to whitelist all AWS endpoints for the services you are using. For more details, go to [view AWS service endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.md#view-service-endpoints).
2. Modify your delegate YAML, as described below.

Configure delegate YAML for IRSA

Perform the following steps to configure the delegate YAML for IRSA:
1. Create the IAM role with the policies you want the Delegate to use. The policies you select depend on what AWS resources you are deploying via the delegate.
2. In the cluster where the delegate will be installed, create a service account and attach the IAM role to it. Here is an example of how to create a new service account in the cluster where you will install the delegate and attach the IAM policy to it:
3. In Harness, download the Harness Kubernetes delegate YAML file. For instructions, go to [Install a Kubernetes delegate](../../../../../harness-ai/troubleshooting-and-resources/tutorials/install-delegate.md).
4. Open the delegate YAML file in a text editor.
5. Add the service account with access to IAM role to the delegate YAML. There are two sections in the Delegate YAML that you must update:
  1. Update the `ClusterRoleBinding` by replacing the subject name `default` with the name of the service account with the attached IAM role, for example:
  2. Add `serviceAccountName` to `Deployment.template.spec`. For example:
  For legacy delegate, add `serviceAccountName` to the Statefulset spec.
6. Save the delegate YAML file.
7. If you have not already installed the delegate, [install the Kubernetes delegate](../../../../../harness-ai/troubleshooting-and-resources/tutorials/install-delegate.md) in your EKS cluster and register the delegate with Harness. When you install the delegate in the cluster, the service account you added is used, and the environment variables `AWS_ROLE_ARN` and `AWS_WEB_IDENTITY_TOKEN_FILE` are added automatically by EKS.

To use an AWS connector with IRSA in a CI stage, you must specified in your delegate YAML.

IRSA authentication workflow

**What is IRSA?**

IRSA \(IAM Roles for Service Accounts\) is the AWS EKS native way to allow applications running in EKS pods to access AWS APIs using permissions configured in AWS IAM roles. This eliminates the need for static AWS credentials and provides fine-grained access control.

**How IRSA Works**

When using an AWS connector with IRSA \(IAM Roles for Service Accounts\), it is important to understand when and where the authentication happens, especially in complex scenarios involving delegates, runners, and different IAM roles.

**Key Components:**
1. **Pod**: Your Harness Delegate running in the EKS cluster
2. **Service Account**: A Kubernetes service account with the annotation `eks.amazonaws.com/role-arn: <IAM_ROLE_ARN>` pointing to an IAM role
3. **IAM Role**: An AWS IAM role with:
  - Policies granting permissions to AWS resources \(e.g., S3, ECR, ECS\)
  - Trust relationship allowing the specific service account to assume the role
4. **OIDC Provider**: The EKS cluster's OIDC identity provider registered in AWS IAM that validates service account tokens

**Authentication Flow:**

When you configure an AWS connector with the **Use IRSA** option:
1. **Service Account Configuration**: When a service account is created in EKS with IRSA annotation \(`eks.amazonaws.com/role-arn`\), it is associated with an IAM role.
2. **Pod Configuration**: When the delegate pod is configured to use the service account, EKS automatically:
  - Volume-mounts the service account JWT token into the pod at `/var/run/secrets/eks.amazonaws.com/serviceaccount/token`
  - Injects environment variables:
   - `AWS_ROLE_ARN`: The IAM role ARN to assume
   - `AWS_WEB_IDENTITY_TOKEN_FILE`: Path to the service account token
3. **Assume Role Request**: When the delegate needs to access AWS services, the AWS SDK:
  - Automatically reads the `AWS_ROLE_ARN` and `AWS_WEB_IDENTITY_TOKEN_FILE` environment variables
  - Calls `sts:AssumeRoleWithWebIdentity` API
  - Sends the service account JWT token as proof of identity
4. **Token Validation**: AWS STS validates the request:
  - Retrieves the OIDC provider's public keys from the EKS cluster's OIDC discovery endpoint \(`.well-known/openid-configuration`\)
  - Validates the JWT signature using the public keys
  - Verifies the JWT was issued by the trusted OIDC provider
  - Checks the IAM role's trust policy to ensure the service account \(`system:serviceaccount:namespace:sa-name`\) is authorized to assume the role
5. **Credentials Issued**: On successful validation, AWS STS returns temporary security credentials \(access key, secret key, session token\) with an expiration time \(typically 1 hour\).
6. **AWS API Calls**: The delegate uses these temporary credentials to authenticate AWS API calls \(S3, ECR, ECS, etc.\). The AWS SDK automatically refreshes credentials before they expire.

**IRSA Authentication Flow:**

**Multi-Environment Scenarios**

In scenarios where you have multiple execution environments \(for example, a Kubernetes delegate and separate runners\), understanding which IAM role is used is critical.

**Scenario 1: Delegate on EKS with IRSA \+ Cross-Account Access**

IRSA works with cross-account access. You can configure:
- **Base IAM Role** \(via IRSA\): The role associated with the delegate's service account in Account A
- **Cross-Account Role**: A role in Account B that the base role can assume

Example connector configuration:

The authentication flow:
1. Delegate uses IRSA to obtain temporary credentials for its base IAM role \(in the same account as the EKS cluster\)
2. Using those credentials, the delegate calls `sts:AssumeRole` to assume the cross-account role in Account B
3. Delegate performs operations in Account B using the cross-account role's temporary credentials

Note: The base IAM role must have `sts:AssumeRole` permission for the cross-account role ARN, and the cross-account role must trust the base IAM role in its trust policy.

**Scenario 2: Delegate on EKS with IRSA \+ Windows Runner on EC2**

Consider this common setup:
- **Delegate**: Running in an EKS cluster with a Kubernetes service account tied to IAM Role A \(via IRSA\)
- **Windows Runner**: Running on an EC2 instance with IAM Role B attached to the instance

**Authentication behavior:**
1. **For tasks executed by the delegate itself** \(such as Kubernetes deployments, delegate-side operations\):
  - The delegate uses **IAM Role A** \(the IRSA role from its Kubernetes service account\)
  - This includes operations like pulling images from ECR, accessing S3 for artifacts, etc.
2. **For tasks executed on the Windows runner** \(such as build steps, PowerShell scripts\):
  - The runner uses **IAM Role B** \(the EC2 instance profile role\)
  - The AWS connector's IRSA configuration does **not** apply to the runner
  - The runner authenticates using the EC2 instance metadata service \(IMDS\)

**Key Points:**
- **AWS connector IRSA authentication is delegate-specific**: The IRSA configuration in the AWS connector only affects operations performed by the delegate pod itself.
- **Runners use their own IAM roles**: Runners \(VM-based, Docker, or Windows\) use the IAM role attached to their host infrastructure \(EC2 instance profile, ECS task role, etc.\).
- **Different roles for different components**: In a mixed environment, you may have different IAM roles with different permissions for the delegate and for runners.

**When to Use IRSA**

Use the **Use IRSA** option when:
- Your Harness Delegate runs in an EKS cluster with IRSA configured
- You want the delegate to use a specific IAM role \(not the node's instance profile\)
- You need fine-grained IAM permissions for the delegate's operations
- You are deploying to Fargate nodes \(where IMDS is not available\)

**When IRSA Does Not Apply**

IRSA authentication does **not** apply to:
- **VM-based runners** \(Windows or Linux\) running on EC2 instances - these use EC2 instance profiles
- **Docker runners** - these use the IAM role of their host
- **Harness Cloud build infrastructure** - uses Harness-managed credentials
- **Operations performed directly by runners** - runners authenticate independently of the delegate's IRSA configuration

**Troubleshooting Authentication Issues**

If you encounter authentication errors:
1. **Identify where the operation is executing**: Determine if the operation runs on the delegate or on a runner.
2. **Check the appropriate IAM role**:
  - For delegate operations: Verify the IRSA role attached to the delegate's service account
  - For runner operations: Verify the IAM role attached to the runner's host \(EC2 instance profile, ECS task role, etc.\)
3. **Verify IAM policies**: Ensure the IAM role has the necessary permissions for the AWS service being accessed.
4. **Check trust relationships**: For IRSA, verify the IAM role's trust policy allows the EKS cluster's OIDC provider.
5. **Review logs**: Check delegate logs and runner logs to see which credentials are being used.

**Verifying IRSA Configuration**

To verify that IRSA is working correctly on your delegate, you can exec into the delegate pod and run the following commands:

**Check environment variables:**

**Test AWS credentials:**

**Test cross-account access \(if configured\):**

Expected output for `aws sts get-caller-identity` with IRSA:

This option requires Harness Delegate version 24.03.836xx or later.

Select **Use OIDC** to connect to AWS with OIDC.

Cross-account access \(STS Role\) is not supported with the OIDC credential type. The **Enable cross-account access \(STS Role\)** option does not appear in the UI when you select OIDC, and configuring `crossAccountAccess` in YAML does not work at runtime. If you need cross-account deployments, use the IRSA credential type instead.

To do this, you need to create an [OIDC identity provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.md) in AWS. Then you need to add it in a trust relationship with an IAM role you create that Harness will use to operate in AWS.

Use the following Harness OIDC provider endpoint and OIDC audience settings to create your OIDC identity provider:
- Harness OIDC provider endpoint: `https://<HOSTNAME>/ng/api/oidc/account/<ACCOUNT_ID>`. The hostname depends on the cluster your account resides in. Go to the table below to determine the correct hostname.
- OIDC audience: `sts.amazonaws.com`

Use the hostname that matches your cluster, even if a vanity URL is set up for your account:

Cluster

Hostname

Prod1/Prod2

app.harness.io

Prod3

app3.harness.io

Prod0/Prod4

accounts.harness.io

EU clusters

accounts.eu.harness.io

To find your Harness Account ID, navigate to **Account Settings**, then select **Overview**. Your account ID is also visible in your browser URL: `app.harness.io/ng/account/<YOUR_ACCOUNT_ID>/...`.

**Supported Swimlanes**

These are the current supported deployment swimlanes for AWS OIDC:
- AWS ECS
- AWS ASG
- AWS EKS
- AWS Lambda
- Kubernetes
- Terraform
- CloudFormation

**Enhanced Subject**

Currently, extra scope information included with the JWT in the **sub** field is behind the feature flag, `PL_OIDC_ENHANCED_SUBJECT_FIELD`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.
- **sub**: What is issuing the JWT. This value will change depending on the scope of the OIDC connector.
 - **At project scope**: `account/<account_id>:org/{organization_id}:project/<project_id>`
 - **At organization scope**: `account/<account_id>:org/<organization_id>:project/`
 - **At account scope**: `account/<account_id>:org/:project/`

If the feature flag `CDS_ENABLE_PIPELINE_SCOPED_OIDC_SUB` is enabled on top of `PL_OIDC_ENHANCED_SUBJECT_FIELD`, the `Pipeline ID` will also be included in the sub field. For example: `account/<account_id>:org/<organization_id>:project/<project_id>:pipeline/<pipeline_id>`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

**Examples**
- For Project level resources - `"sub":"account/Hue1lBsaSx2APlXjzVEPIg:org/default:project/OIDC_Test"`
- For Organization level resources - `"sub":"account/Hue1lBsaSx2APlXjzVEPIg:org/default:project/"`
- For Account level resources - `"sub":"account/Hue1lBsaSx2APlXjzVEPIg:org/:project/"`

This feature is controlled by the feature flag `CDS_AWS_CUSTOM_CREDENTIAL_BROKER_AUTHENTICATION`. Contact [Harness Support](mailto:support@harness.io) to enable it on your account.

Select **Custom \(Credential Broker\)** to fetch AWS credentials dynamically from a third-party credential management solution. This allows you to integrate with external credential brokers that provide temporary AWS credentials on demand.

With this option, Harness calls a configured endpoint to retrieve AWS credentials \(access key, secret key, session token, and expiration\) at runtime. The credentials are cached until they expire, reducing the frequency of broker calls.

**Configure credential broker settings**

To use the credential broker, you must configure the following fields:
- **Broker URL**: The HTTP/HTTPS endpoint of your credential broker service that returns AWS credentials. This endpoint must be accessible from the Harness Delegate.
- **Signed Secret**: A Harness secret used to sign the broker payload and generate the JWT token. The generated JWT token is sent as a Bearer token in the Authorization header when calling the broker endpoint.
- **Broker Payload \(JSON\)**: Optional JSON payload used to generate the JWT token for broker authentication. Supports Harness expressions such as `<+pipeline.identifier>` and `<+pipeline.sequenceId>`.

**Field mapping**

The **Field Mapping** section defines how to extract AWS credential fields from the broker's JSON response using JSONPath expressions. The broker can return credentials in any JSON structure, and you map the response fields to the expected AWS credential fields.

Configure the following JSONPath expressions:
- **Access Key Path**: JSONPath expression to extract the AWS access key ID \(e.g., `$.result.creds.access_key_id`\)
- **Secret Key Path**: JSONPath expression to extract the AWS secret access key \(e.g., `$.result.creds.secret_access_key`\)
- **Session Token Path**: JSONPath expression to extract the session token \(e.g., `$.result.creds.session_token`\)
- **Expiration Path**: JSONPath expression to extract the credential expiration time in UTC \(e.g., `$.result.creds.expiration`\)

All JSONPath expressions must start with `$` and use dot notation \(e.g., `$.field.nested_field`\).

The **Access Key Path** and **Secret Key Path** are required. **Session Token Path** and **Expiration Path** are optional.

If the broker response includes an expiration time, Harness automatically caches the credentials and refreshes them 5 minutes before expiration. If no expiration is provided, Harness fetches new credentials for every request.

Example: Broker response and field mapping

Here is an example of a broker response and the corresponding field mapping configuration:

**Broker response:**

**Field mapping configuration:**
- Access Key Path: `$.result.creds.access_key_id`
- Secret Key Path: `$.result.creds.secret_access_key`
- Session Token Path: `$.result.creds.session_token`
- Expiration Path: `$.result.creds.expiration`

**Additional settings**
- **Timeout \(seconds\)**: The maximum time \(in seconds\) to wait for a response from the broker endpoint. If the broker does not respond within this time, the connection fails. Default: 30 seconds.
- **Skip TLS Verification**: When enabled, Harness skips TLS certificate verification when calling the broker endpoint. Use this option only if your broker uses self-signed or internal certificates. Default: Disabled.

**Network requirements**

The credential broker endpoint must be accessible from the Harness Delegate. If your broker is behind a firewall or in a private network, configure your network to allow outbound HTTPS connections from the delegate to the broker endpoint.

**Supported expressions**

The **Broker Payload** field supports the following Harness expressions:
- Pipeline-level expressions \(e.g., `<+pipeline.identifier>`, `<+pipeline.sequenceId>`\)
- Account and organization identifiers

**Test connection behavior**

When you test the connector connection, Harness validates that the broker endpoint is reachable. However, expression resolution only occurs during pipeline execution. If your broker payload includes expressions, they are resolved only when the pipeline runs, not during the connector test.

### OIDC session tags for AWSDirect link to heading(oidc-session-tags-for-aws)

**FEATURE FLAG**

The feature flag `CDS_OIDC_AWS_SESSION_TAGS` controls this behavior. Contact [Harness Support](mailto:support@harness.io) to enable it on your account.

You can configure AWS connectors with OIDC authentication to include selected execution context attributes as AWS session tags in OIDC tokens. This enables you to enforce AWS IAM policies based on pipeline execution context, allowing fine-grained access control for AWS resources and secrets.

When you configure an AWS connector with OIDC and the feature flag is enabled, Harness includes your selected attributes in the OIDC token as AWS principal tags using the format `https://aws.amazon.com/tags/principal_tags/<attribute-name>`. AWS converts these into session tags when assuming the IAM role, and you can reference them in IAM policies using `aws:PrincipalTag/<attribute-name>` conditions.

This capability enables granular access control based on execution context. For example, you can ensure that production secrets are only accessible during production environment executions, or restrict resource access based on specific pipelines, projects, or services.

**Available session tag attributes**

You can select any combination of the following attributes to include as session tags:
- **account\_id:** Harness account identifier
- **organization\_id:** Organization identifier
- **project\_id:** Project identifier
- **pipeline\_id:** Pipeline identifier
- **environment\_id:** Environment identifier
- **environment\_type:** Environment type \(Production, PreProduction, etc.\)
- **connector\_id:** Connector identifier
- **connector\_name:** Connector name
- **service\_id:** Service identifier
- **service\_name:** Service name
- **triggered\_by\_name:** Name of the user or trigger that initiated the execution
- **trigger\_by\_email:** Email of the user who triggered the execution
- **stage\_type:** Stage type in the pipeline
- **step\_type:** Step type in the pipeline
- **delegate\_selectors:** Delegate selectors resolved for the execution. Harness resolves the effective selector by precedence \(Step > StepGroup > Stage > Pipeline\); no step-level selector is required. If the resolved level has multiple selectors, all are included, encoded with the `+` delimiter \(for example, `+selector1+selector2+`\). The connector-level selector is used as a fallback when no selector is found in the precedence chain. Go to for IAM policy examples.
- **context:** Additional context information

**Claims and custom parameters**

Harness includes the following standard claims and custom parameters in the OIDC JWT for AWS connectors.

**Trusted claims**: Harness validates these internally to determine whether the principal has the required permissions. When configuring trust on the AWS side, only accept these claims and their exact values. Reject any claims outside this list to avoid unauthorized access.
- `accountId`
- `organizationId`
- `projectIdentifier`
- `pipelineIdentifier`

The following claims are validated for existence in Harness but do not include an access check:
- `environmentIdentifier`
- `connectorIdentifier`
- `serviceIdentifier`

**Non-trusted claims**: these claims are not validated for existence or access control and are included for informational context only:
- `environmentType`
- `connectorName`
- `serviceName`
- `triggeredByName`
- `triggerByEmail`
- `stageType`
- `stepType`
- `context`

**Custom parameters**: Harness includes the following custom fields in the JWT payload:
- **account\_id:** The account identifier of your Harness account.
- **organization\_id:** The organization identifier of your Harness organization.
- **project\_id:** The project identifier of your Harness project.
- **connector\_id:** The identifier of the OIDC-enabled AWS connector that sent this token.
- **connector\_name:** The name of the OIDC-enabled AWS connector that sent this token.
- **context:** Specifies the Harness context in which this OIDC token was generated. Possible values are:
 - `CONNECTOR_VALIDATION`: sent when the connector is being set up.
 - `PIPELINE_CONFIGURATION`: sent when a pipeline configuration is being completed.
 - `PIPELINE_EXECUTION`: sent when a pipeline is executing.
 - `PERPETUAL_TASK`: sent when a perpetual task is executing.

**Configure OIDC session tags in connectors**

When you create or edit an AWS connector with OIDC authentication, you can select which attributes to include as session tags:
1. In the connector credentials step, select **Use OIDC** as the authentication method
2. Enter your **IAM Role** ARN
3. In the **OIDC Session Tags** field, select the attributes you want to include

![][img-1]

Click to view full size image

The selected attributes appear as chips below the field. You can add or remove attributes as needed.

![][img-2]

**Connector YAML configuration**

The connector YAML includes the selected session tag attributes in the `oidcSessionTagKeys` field:

AWS connector YAML with OIDC session tagsAWS Secrets Manager connector YAML with OIDC session tagsAWS KMS connector YAML with OIDC session tags

**Use cases**

OIDC session tags enable fine-grained access control based on execution context:
- **Environment-based isolation:** Restrict access to production secrets only during production environment executions, and development secrets only during development executions.
- **Pipeline-specific access:** Grant access to specific AWS resources only when particular pipelines execute.
- **Project-level separation:** Enforce project-level access boundaries for AWS resources based on the project context.
- **Service-specific permissions:** Restrict resource access based on which service is being deployed.
- **Delegate selector policies:** Enforce IAM policies based on which Harness delegates execute tasks.
- **Compliance requirements:** Meet regulatory requirements that mandate context-based access separation for sensitive data and resources.

**How it works**

When your pipeline executes and uses an AWS connector with OIDC authentication, Harness and AWS perform these steps:
1. Harness generates an OIDC ID token that includes your selected attributes from the pipeline execution context
2. The ID token includes claims formatted as `"https://aws.amazon.com/tags/principal_tags/<attribute>": "<value>"`
3. Harness presents the ID token to AWS STS via `AssumeRoleWithWebIdentity`
4. AWS validates the token and converts the principal tags into session tags
5. IAM policies evaluate the `aws:PrincipalTag/<attribute>` conditions to enforce access control

Session tags are only included for attributes that have values in the execution context. If a selected attribute is not available \(for example, `environment_id` when no environment is specified\), that tag is not included in the token.

**IAM trust policy configuration**

To use OIDC session tags, add the `sts:TagSession` permission to your IAM role's trust policy. This permission allows AWS STS to apply session tags from the OIDC token when assuming the role.

Trust policy with sts:TagSession permission

You can add conditions to the trust policy to validate specific session tag values during role assumption:

Trust policy with session tag validation

The trust policy above validates that the `delegate_selectors` tag contains "aws" and the `pipeline_id` tag contains "deploy-prod" during role assumption. If these conditions are not met, role assumption fails.

**Trust policy components:**
- `sts:TagSession`**:** Grants permission to apply session tags from the OIDC token
- `aws:RequestTag/<attribute>`**:** Validates that the session tag matches the specified value or pattern during role assumption

The `aws:RequestTag` condition in the trust policy validates session tags during role assumption. If the session tags in the OIDC token do not match the trust policy conditions, role assumption fails.

**IAM policy conditions for attribute-based access control**

After you configure the trust policy, update your IAM policies to enforce attribute-based access using the `aws:PrincipalTag` condition. This ensures that resources can only be accessed when the session tags match your requirements.

Example: Environment-based secret access control

This policy restricts access to production secrets only when `environment_type` is "Production", and development secrets only when it is "PreProduction".

**Key IAM policy components:**
- `aws:PrincipalTag/<attribute>`**:** Evaluates the session tag passed through the OIDC token
- **Resource ARN patterns:** Use path-based or tag-based patterns to organize resources by context
- **Variable substitution:** Match session tags to resource tags using `${aws:ResourceTag/tagname}` syntax

**OIDC token structure**

The OIDC token payload includes your selected attributes as AWS principal tags:

OIDC token payload example

Each selected attribute appears as a claim with the prefix `https://aws.amazon.com/tags/principal_tags/` followed by the attribute name.

**Delegate selectors as session tags**

The `delegate_selectors` attribute behaves differently from other session tag attributes. Most attributes carry a single string value, but `delegate_selectors` can carry multiple values encoded in a single string using the `+` delimiter \(for example, `+prod-delegate+aws-delegate+`\). This affects how you write IAM policy conditions for this attribute.

Harness resolves delegate selectors by walking the following precedence chain: Step > StepGroup > Stage > Pipeline. The first level in that chain that has a selector configured is used. If only a stage-level selector is configured, that resolved selector is what Harness passes into the OIDC payload. If a stage has multiple selectors \(for example, `dev-sel-1` and `dev-sel-2`\), all of them are included: `+dev-sel-1+dev-sel-2+`.

The connector-level delegate selector is a fallback. If no selector is found anywhere in the precedence chain \(Step, StepGroup, Stage, Pipeline\), Harness falls back to the connector's selector. Connector-level selectors are not combined with pipeline-resolved selectors.

**Filtering on a single-value attribute \(**`pipeline_id`**\):**

For attributes that carry a single value, use `StringEquals` for exact matches or `StringLike` for pattern matching.

IAM policy: restrict access to a specific pipeline

This policy allows S3 access only when the executing pipeline is `deploy-prod`.

**Filtering on**`delegate_selectors`**: exact single selector \(**`StringEquals`**\):**

When you know that exactly one delegate selector will be present \(for example, only a connector-level fallback selector is configured\), you can match the full encoded value exactly using `StringEquals`. The value must include the surrounding `+` delimiters.

IAM policy: exact match on a single delegate selector

This only matches if `prod-delegate` is the sole selector in the token. If more selectors are present \(for example, the resolved value is `+prod-delegate+aws-delegate+`\), the `StringEquals` check fails. Use `StringLike` in that case.

**Filtering on**`delegate_selectors`**: OR condition \(**`StringLike`**\):**

Because `delegate_selectors` uses the `+selector+` encoding, use `StringLike` with wildcard patterns. The following policy allows access if the session carries either of two specified delegate selectors.

IAM policy with OR condition for delegate selectors

**Combining delegate selectors with another attribute:**

You can combine conditions on `delegate_selectors` and a single-value attribute to enforce that both must match. The following policy restricts access to production secrets to sessions that use the `prod-delegate` AND are executing the `deploy-prod` pipeline.

IAM policy: delegate selector AND pipeline\_id condition

**Requiring both delegate selectors to be present \(AND condition\):**

To enforce that multiple delegate selectors must all be present, use DENY rules based on DeMorgan's Law \(`NOT(NOT A OR NOT B) = A AND B`\):

IAM policy with AND condition using DENY rules

This policy allows S3 access by default, but denies it if either delegate selector is absent, so access is granted only when both selectors are present.

**Two-tier policy approach:**

You can separate connector validation permissions from service operation permissions so that connector setup succeeds while actual service operations are restricted by delegate selector.

Two-tier IAM policy: validation and service operations

Go to [Select delegates with selectors](../../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) to configure delegate selectors for this precedence chain.

**CONFIGURATION REQUIREMENTS AND BEHAVIOR**
- **Feature flag:** The `CDS_OIDC_AWS_SESSION_TAGS` feature flag must be enabled at the account level. Contact [Harness Support](mailto:support@harness.io) to enable it.
- **Attribute selection:** You must select at least one attribute in the connector's OIDC session tags field for tags to be included in the token.
- **Attribute availability:** Session tags are only included for attributes with values in the execution context. If an attribute is unavailable \(for example, `service_id` in a non-deployment pipeline\), that tag is omitted from the token.
- **IAM propagation:** Changes to IAM trust policies and permissions policies can take up to five minutes to propagate in AWS. Allow time for propagation before testing.
- **Session tag format:** AWS requires session tags to use the flattened claim format `https://aws.amazon.com/tags/principal_tags/<tag-name>`. Harness automatically formats claims correctly.
- **Trust policy validation:** If your IAM role trust policy includes conditions on `aws:RequestTag/<attribute>`, ensure the values match your pipeline execution attributes. Mismatches cause role assumption to fail. Go to [AWS IAM session tags documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.md) to review how AWS evaluates session tag conditions.

**Swimlane coverage**

The following AWS deployment swimlanes have been tested and support all session tag attributes:
- AWS Serverless Lambda
- AWS ECS
- AWS CloudFormation
- AWS EKS
- AWS Lambda
- Container steps with images pulled from ECR
- Download AWS S3
- Terraform
- AWS ASG
- AWS SAM
- AWS CDK

When using containerized step groups with an AWS connector, delegate selector precedence is not applied during the pipeline's init step. The connector-level selector is used for that step regardless of any stage or pipeline overrides.

Ensure that the AWS IAM roles applied to the credentials you use \(the Harness Delegate or the access key\) include the policies needed by Harness to deploy to the target AWS service.

If the IAM role used by your AWS connector does not have the policies required by the AWS service you want to access, you can modify or switch the role. This entails changing the role assigned to the AWS account or Harness Delegate that your AWS connector is using. When you switch or modify the IAM role used by the connector, it might take up to 5 minutes to take effect.

By default, the [DescribeRegions](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeRegions.md) action is required for all AWS connectors regardless of what AWS service you are using for your target infrastructure. If the `CDS_AWS_DESCRIBE_REGIONS_OPTIONAL` feature flag is enabled on your account, this requirement is removed and Harness uses `sts:GetCallerIdentity` for validation instead. For more details, go to .

The AWS [IAM Policy Simulator](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.md) is a useful tool for evaluating policies and access.

Finally, it is possible to create a connector with a non-existent delegate. This behavior is intended. This design allows you to replace a delegate with a new one that has the same name or tag.

### Enable cross-account access \(STS Role\)Direct link to heading(enable-cross-account-access-sts-role)

If you want to use a certain AWS account for the connection and then deploy in a different AWS account, select **Enable cross-account access \(STS Role\)** in your AWS connector's **Credentials** settings. The STS role is supported for EC2 and ECS. It is supported for EKS if you use the IRSA credentials option. Cross-account access is not supported with the OIDC credential type.

This option uses the [AWS Security Token Service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.md) \(STS\) feature. The AWS account used for AWS access in the connector's **Credentials** settings assumes the IAM role you specify in the **Cross account role ARN** field. However, the Harness Delegate always runs in the account you specify in the connector's **Credentials** through **AWS Access Key** or **Assume IAM role on Delegate**.

In the **Cross account role ARN** field, input the Amazon Resource Name \(ARN\) of the role that you want the connector to assume. This is an IAM role in the target deployment AWS account.

The assumed ARN role must have all the IAM policies required to perform your Harness deployment, such as Amazon S3, ECS \(Existing Cluster\), and AWS EC2 policies. Go to the AWS documentation on [Assuming an IAM Role in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-role.md) to review how role assumption works.

To assume the role specified in the **Cross account role ARN** field, the AWS account in **Credentials** must be trusted by the role. The trust relationship is defined in the ARN role's trust policy when the role is created. That trust policy states which accounts are allowed to give that access to users in the account. You can use an STS role to establish trust between roles in the same account, but cross-account trust is more common.

If the administrator of the account to which the role belongs provided you with an external ID, you can input this value in the **External Id** field. Go to the AWS documentation about [How to Use an External ID When Granting Access to Your AWS Resources to a Third Party](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user_externalid.md) to understand how the external ID prevents the confused deputy problem.

In the **Assume Role Duration \(seconds\)** field, you can set the AssumeRole session duration. Harness supports a time range between 15 minutes \(900 seconds\) to 12 hours \(43200 seconds\). Go to the AWS documentation on [Session Duration](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.md#API_AssumeRole_RequestParameters) in the AWS AssumeRole documentation to review the DurationSeconds parameter limits.

### Test region and AWS GovCloud supportDirect link to heading(test-region-and-aws-govcloud-support)

By default, Harness uses the `us-east-1` region to test the credentials for AWS connectors.

If you want to use an AWS GovCloud account for this connector, select it in the **Test Region** field. GovCloud is used by organizations such as government agencies at the federal, state, and local levels, as well as contractors, and educational institutions. It is also used for regulatory compliance with these organizations.

You can access AWS GovCloud with AWS GovCloud credentials \(AWS GovCloud account access key and AWS GovCloud IAM user credentials\). You cannot access AWS GovCloud with standard AWS credentials. Likewise, you cannot access standard AWS regions using AWS GovCloud credentials.

### AWS backoff strategyDirect link to heading(aws-backoff-strategy)

In some Harness CloudFormation and ECS deployments you might get failures with `ThrottlingException` or `Rate exceeded` errors for CloudFormation and ECS API calls.

This can happen when CloudFormation and ECS API calls exceed the maximum allowed API request rate per AWS account and region. Requests are throttled for each AWS account on a per-region basis to help service performance. Go to [Service endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/aws-service-information.md) from AWS.

The **AWS Backoff Strategy** settings remedy this situation by setting Amazon SDK default backoff strategy params for CloudFormation and ECS. In your Harness AWS connector settings, you can use the backoff strategy settings to configure the AWS backoff strategy:
- **Fixed Delay:** This is a simple backoff strategy that always uses a [fixed delay](https://sdk.amazonaws.com/java/api/latest/software/amazon/awssdk/core/retry/backoff/FixedDelayBackoffStrategy.md) before the next retry attempt.
- **Equal Jitter:** This strategy uses [equal jitter](https://sdk.amazonaws.com/java/api/latest/software/amazon/awssdk/core/retry/backoff/EqualJitterBackoffStrategy.md) for computing the delay before the next retry.
- **Full Jitter:** This strategy uses a [full jitter](https://sdk.amazonaws.com/java/api/latest/software/amazon/awssdk/core/retry/backoff/FullJitterBackoffStrategy.md) strategy for computing the next backoff delay.

These options are part of the AWS [software.amazon.awssdk.core.retry.backoff](https://sdk.amazonaws.com/java/api/latest/software/amazon/awssdk/core/retry/backoff/package-summary.md) package.

The Amazon SDK Default backoff strategy is the combination of fixed backoff, equal jitter, and full jitter backoff strategies.

Fixed backoff is a simple backoff strategy that always uses a fixed delay for the delay before the next retry attempt.

Backoff strategy parameter settings are in milliseconds.

Typically, the SDK default strategy uses the full jitter strategy for non-throttled exceptions and the equal jitter strategy for throttled exceptions.

The following is the list of non-throttled error and status codes where full jitter strategy is applied:

The following is the list of throttled error codes where equal jitter strategy is applied:

For more strategies, go to [Exponential Backoff And Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) from AWS.

### Connector limitationsDirect link to heading(connector-limitations)

Currently, the OIDC connector does not support the S3 Download step plugin.

## Connect to Elastic Kubernetes Service \(EKS\)Direct link to heading(connect-to-elastic-kubernetes-service-eks)

To connect Harness to Elastic Kubernetes Service \(Amazon EKS\), you can use the [platform-agnostic Kubernetes cluster connector](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector/kubernetes-cluster-connector-settings-reference.md) or an AWS connector configured for EKS.

### Required AWS permissionsDirect link to heading(required-aws-permissions)

The following minimum permissions are required to use the AWS Connector for EKS deployments:

Additionally, ensure the following prerequisites are met:
1. You must map your [IAM role to a Kubernetes resource](https://docs.aws.amazon.com/eks/latest/userguide/auth-configmap.md).
2. Create a ServiceAccount\(SA\) in your Kubernetes cluster with an appropriate RoleBinding and ClusterRoleBinding.

Example: ServiceAccount YAMLExample: RoleBinding YAML

### Configure EKS for use with HarnessDirect link to heading(configure-eks-for-use-with-harness)

Make sure your EKS cluster meets the following requirements for the Harness AWS connector.
1. You have created an EKS cluster.
1. You have created a Fargate profile. Go to [Getting started with AWS Fargate using Amazon EKS](https://docs.aws.amazon.com/eks/latest/userguide/fargate-getting-started.md) in the AWS documentation to create a Fargate profile.
  You can run the following to list Fargate profiles in an EKS cluster.
  If you do not have a Fargate profile, use the commands below to create one.

Commands to create a Fargate profile
1. The IAM role of the EKS cluster's worker nodes have the [required permissions](https://docs.aws.amazon.com/eks/latest/userguide/create-node-role.md).
  - Your IAM role needs permission to access the AWS EKS cluster. You can edit the `configmap/aws-auth` entry in the EKS cluster to enable the required permissions. Go to the EKS documentation on [adding user roles](https://docs.aws.amazon.com/eks/latest/userguide/add-user-role.md) to map an IAM role to the cluster's RBAC. You can also assume the IAM role used to create the AWS EKS cluster, which has the required `configmap/aws-auth` entries by default.
  - Your IAM role needs the basic policies to access the AWS EKS cluster. Go to [Amazon EKS identity-based policy examples](https://docs.aws.amazon.com/eks/latest/userguide/security_iam_id-based-policy-examples.md) to review sample policies that grant EKS access.
  - If you deploy pods to Fargate nodes in an EKS cluster, and your nodes needs IAM credentials, you must configure IRSA in your AWS EKS configuration \(and then select the **Use IRSA** option for your connector credentials in Harness\). This is due to [Fargate limitations](https://docs.aws.amazon.com/eks/latest/userguide/fargate.md).
2. You have installed the `aws-iam-authenticator` plugin, which is used for `kubectl` authentication. Go to [Create kubeconfig file manually](https://docs.aws.amazon.com/eks/latest/userguide/create-kubeconfig.md#create-kubeconfig-manually) to build a kubeconfig file that uses the authenticator.
  The `aws-iam-authenticator` supports the role to be assumed and external ID as arguments. If you configure your AWS connector with a cross-account access and external ID, modify `kubeconfig` accordingly.

Example kubeconfig with aws-iam-authenticator
1. You have [installed a Harness Delegate](../../../../../harness-ai/use-harness-platform/delegates/delegate/delegate-concepts/delegate-overview.md) with an [immutable image type](../../../../../harness-ai/use-harness-platform/delegates/delegate/delegate-concepts/delegate-image-types.md) and installed the `aws-iam-authenticator` on the delegate. To add `aws-iam-authenticator` to the delegate:
  1. Open the `delegate.yaml` file in a text editor.
  2. Locate the environment variable `INIT_SCRIPT` in the `Deployment` object.
  3. Replace `value: ""` with the following script to install `aws-iam-authenticator`.
   Go to [install AWS IAM authenticator](https://docs.aws.amazon.com/eks/latest/userguide/install-aws-iam-authenticator.md) to review other installation options for the authenticator.

Sample delegate YAML file

The following is an example of a Harness Delegate YAML file configured for EKS.
1. You are using Kubernetes version 1.22 or later. Harness uses a [client-go credential plugin](https://kubernetes.io/docs/reference/access-authn-authz/authentication/#client-go-credential-plugins) to authenticate the connection to the EKS cluster. Support for EKS is deprecated for Kubernetes 1.21 and earlier versions.

### Use EKS for builds \(Harness CI\)Direct link to heading(use-eks-for-builds-harness-ci)

To use an EKS cluster for Kubernetes cluster build infrastructure in Harness CI, you must create a [platform-agnostic Kubernetes cluster connector](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector/kubernetes-cluster-connector-settings-reference.md) for the stage's build infrastructure, and then you can use either type of connector in individual steps in the stage.

However, for individual steps in a build stage, if your EKS clusters use IRSA \(IAM roles for the delegate's service account or with OIDC Provider\) or Fargate nodes in EKS clusters, use an AWS connector configured for EKS. Follow the steps in [Add an AWS connector](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-aws-connector.md) to create the AWS connector.

### Use EKS for deployments \(Harness CD\)Direct link to heading(use-eks-for-deployments-harness-cd)

Perform the following steps to connect to EKS for deployments:
1. On the **Environments** page for your project, select **Infrastructure Definition**, and then proceed to create or update an infrastructure definition.
2. Enter a name and, optionally, a description and any tags that you want to associate with the infrastructure definition.
3. In **How do you want to setup your infrastructure?** select one of the following options:
- **Inline**. Stores the infrastructure definition in Harness.
- **Remote**. Stores the infrastructure definition in a Git repository. If you select this option, perform the following steps:
 1. In **Git Connector**, create or select a Git connector.
 2. In **Repository** and **Branch**, specify the repository and branch, respectively, on which to store the infrastructure definition.
 Harness populates **YAML Path** with a path it generates based on the name of the infrastructure definition. If you edit the infrastructure definition's name after Harness populates this field, Harness does not update the name of the file to match the infrastructure definition's new name. If you want them to match, also edit the file name in the YAML path field manually.
1. In **Deployment Type**, select **Kubernetes** or **Native Helm**.
2. In **Select Infrastructure Type** > **Via Cloud Provider**, select **Elastic Kubernetes Service**.
3. Select **Map Dynamically Provisioned Infrastructure** if you want to map the provisioned infrastructure dynamically.

A **Provisioner** setting is added and configured as a runtime input.
1. Configure the following fields to connect to a cluster:
  - In **Connector**, create or select an AWS connector.
  - \(Optional\) In **Region**, specify an AWS Region if you want the next field \(**Cluster**\) to show clusters from only that AWS Region. The Cluster field, by default, fetches all the clusters in all the AWS Regions associated with the AWS account. The credentials that the AWS connector uses, on the other hand, might limit the connector to only certain AWS Regions. In such a scenario, specifying the AWS Region ensures that the Cluster field is populated with a usable list of clusters.
  - In **Cluster**, select the Kubernetes cluster that you want to use.
  - In **Namespace**, select a namespace to use on the Kubernetes cluster.
  - In **Release name**, specify a release name.
  These fields can use [fixed values, runtime inputs, or expressions](../../../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-inputs.md).
2. \(Optional\) Select **Allow simultaneous deployments on the same infrastructure**.
3. \(Optional\) Select **Scope to Specific Services** if you want to limit the infrastructure definition to specific services only, and then select or create the services you want in the infrastructure definition.
4. Select **Save**.

### Set up EKS authentication in AWS and HarnessDirect link to heading(set-up-eks-authentication-in-aws-and-harness)

To set up EKS Authentication in AWS and Harness, you need:
- A [Harness AWS connector](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-aws-connector.md) configured for EKS.
- AWS IAM Authenticator installed via `INIT_SCRIPT` on your EKS cluster's Harness Delegate and an IAM role in your AWS account with the necessary permissions. Go to to complete these prerequisites.
- A Kubernetes Service Account configured in the EKS cluster.

Video: Native EKS authentication support

The following video demonstrates native EKS authentication support for Kubernetes:

## AWS Serverless LambdaDirect link to heading(aws-serverless-lambda)

When used for AWS ECS images for AWS Serverless Lambda deployments, your can use **AWS Access Key**, **Assume IAM role on Delegate**, or **Use IRSA** authentication.

Additional configuration is required in your ECS cluster and delegate, as explained below.

For instructions on executing Serverless Lambda deployments, go to [Serverless Lambda CD quickstart](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-lambda-cd-quickstart.md).

### PermissionsDirect link to heading(permissions)

All authentication methods for Serverless deployments require an AWS User with specific AWS permissions, as described in the Serverless documentation on [AWS Credentials](https://www.serverless.com/framework/docs/providers/aws/guide/credentials).

Perform the following steps to create the AWS user:
1. Log into your AWS account, and go to the Identity & Access Management \(IAM\) page.
2. Select **Users**, and then **Add user**. Enter a name, enable **Programmatic access**, and then select **Next**.
3. On the **Permissions** page, do one of the following:
  - **Full Admin Access:** Select **Attach existing policies directly**, search for and select **AdministratorAccess**, and then select **Next: Review**. Review the configuration and select **Create user**.
  - **Limited Access:** Select **Create policy**, select the **JSON** tab, and add the following [Serverless gist](https://gist.github.com/ServerlessBot/7618156b8671840a539f405dea2704c8) JSON code:

IAMCredentials.json
1. View and copy the API Key and Secret to a safe place. You will need them to set up the Harness AWS connector.

### Install Serverless on the delegateDirect link to heading(install-serverless-on-the-delegate)

The delegate\(s\) used by the Harness AWS connector must have Serverless installed.

To install Serverless on a Kubernetes delegate, edit the delegate YAML to install Serverless when the delegate pods are created.
1. Open the delegate YAML in a text editor.
2. Locate the environment variable `INIT_SCRIPT` in the `StatefulSet`.
3. Replace the `value` with the follow Serverless installation script:
  **NOTE**
  In rare cases when the delegate OS does not support `apt`, such as Red Hat Linux, you must edit this script to install `npm`. The rest of the code should remain the same.
4. Save the YAML file as `harness-delegate.yml`.
5. Apply the delegate YAML: `kubectl apply -f harness-delegate.yml`.

### Serverless cross-account access \(STS Role\)Direct link to heading(serverless-cross-account-access-sts-role)

You can also use STS roles with Serverless Lambda deployments.

If you **Enable cross-account access \(STS Role\)** for an AWS connector for a Serverless Lambda deployment, the delegate used by the connector must have the AWS CLI installed. The AWS CLI is not required for the other authentication methods.

Go to [Build custom delegate images with third-party tools](../../../../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/build-custom-delegate-images-with-third-party-tools.md) to install the AWS CLI on the delegate image.

## Next stepsDirect link to heading(next-steps)
- [Add an AWS connector](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-aws-connector.md): Create an AWS connector using the Harness UI.
- [Troubleshooting Harness](../../../../../continuous-delivery/troubleshooting-and-resources/troubleshooting-nextgen.md): Resolve common Harness platform issues.
- [Google Cloud Platform \(GCP\) connector settings reference](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/connect-to-google-cloud-platform-gcp/gcs-connector-settings-reference.md): Review GCP connector settings and permissions.
- [Kubernetes cluster connector settings reference](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector/kubernetes-cluster-connector-settings-reference.md): Review Kubernetes cluster connector settings and permissions.

| [Previous Add an AWS connector](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-aws-connector.md) | [Next Add a Microsoft Azure connector](../../../../../harness-ai/use-harness-platform/connectors/cloud-providers/add-a-microsoft-azure-connector.md) |

Last updated 7 days ago

Was this helpful?
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "VisualEditor0",
"Effect": "Allow",
"Action": "ec2:DescribeRegions",
"Resource": "*"
}
]
}
```
```
{
"Effect": "Allow",
"Action": "s3:ListBucket",
"Resource": "arn:aws:s3:::your-s3-bucket"
},
{
"Effect": "Allow",
"Action": [
"s3:GetObject",
"s3:PutObject",
"s3:DeleteObject"
],
"Resource": "arn:aws:s3:::your-s3-bucket/*"
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Effect": "Allow",
"Action": [
"s3:Get*",
"s3:List*"
],
"Resource": "*"
}
]
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "AllObjectActions",
"Effect": "Allow",
"Action": "s3:*Object",
"Resource": ["arn:aws:s3:::bucket-name/*"]
}
]
}
```
```
{
"Version": "2012-10-17",
"Statement": [
{
"Sid": "ConsoleAccess",
"Effect": "Allow",
"Action": [
"s3:GetAccountPublicAccessBlock",
"s3:GetBucketAcl",
"s3:GetBucketLocation",
"s3:GetBucketPolicyStatus",
"s3:GetBucketPublicAccessBlock",
"s3:ListAllMyBuckets"
],
"Resource": "*"
},
{
"Sid": "ListObjectsInBucket",
"Effect": "Allow",
"Action": "s3:ListBucket",
"Resource": ["arn:aws:s3:::bucket-name"]
},
{
"Sid": "AllObjectActions",
"Effect": "Allow",
"Action": "s3:*Object",
"Resource": ["arn:aws:s3:::bucket-name/*"]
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
"Action": [
"ecr:GetAuthorizationToken",
"ecr:BatchCheckLayerAvailability",
"ecr:GetDownloadUrlForLayer",
"ecr:GetRepositoryPolicy",
"ecr:DescribeRepositories",
"ecr:ListImages",
"ecr:DescribeImages",
"ecr:BatchGetImage"
],
"Resource": "*"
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
"Action": [
"ecr:*",
"cloudtrail:LookupEvents"
],
"Resource": "*"
},
{
"Effect": "Allow",
"Action": [
"iam:CreateServiceLinkedRole"
],
"Resource": "*",
"Condition": {
"StringEquals": {
"iam:AWSServiceName": [
"replication.ecr.amazonaws.com"
]
}
}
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
"Action": [
"autoscaling:*",
"cloudformation:*",
"ec2:*",
"eks:*",
"iam:*",
"ssm:*"
],
"Resource": "*"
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
"Action": [
"autoscaling:CreateAutoScalingGroup",
"autoscaling:DescribeAutoScalingGroups",
"autoscaling:DescribeScalingActivities",
"autoscaling:UpdateAutoScalingGroup",
"autoscaling:CreateLaunchConfiguration",
"autoscaling:DescribeLaunchConfigurations",
"cloudformation:CreateStack",
"cloudformation:DescribeStacks",
"ec2:AuthorizeSecurityGroupEgress",
"ec2:AuthorizeSecurityGroupIngress",
"ec2:RevokeSecurityGroupEgress",
"ec2:RevokeSecurityGroupIngress",
"ec2:CreateSecurityGroup",
"ec2:createTags",
"ec2:DescribeImages",
"ec2:DescribeKeyPairs",
"ec2:DescribeRegions",
"ec2:DescribeSecurityGroups",
"ec2:DescribeSubnets",
"ec2:DescribeVpcs",
"eks:CreateCluster",
"eks:DescribeCluster",
"iam:AddRoleToInstanceProfile",
"iam:AttachRolePolicy",
"iam:CreateRole",
"iam:CreateInstanceProfile",
"iam:CreateServiceLinkedRole",
"iam:GetRole",
"iam:ListRoles",
"iam:PassRole",
"ssm:GetParameters"
],
"Resource": "*"
}
]
}
```
```
{
"access_key": "AKIAIOSFODNN7EXXXXX",
"secret_key": "wJalrXUtnFXXXSDFRGXXXXxRfiCYEXAMPLEKEY",
"session_token": "FwoGZXIvYXdXXXXXDH..."
}
```
```
{
"Credentials": {
"AccessKeyId": "AKIAIOSFODNN7EXXXXX",
"SecretAccessKey": "wJalrXUtnFXXXSDFRGXXXXxRfiCYEXAMPLEKEY",
"SessionToken": "FwoGZXIvYXdXXXXXDH...",
"Expiration": "2024-12-31T23:59:59Z"
}
}
```
```bash
eksctl create iamserviceaccount \
--name=cdp-admin \
--namespace=harness-delegate-ng \
--cluster=test-eks \
--attach-policy-arn=<policy-arn> \
--approve \
--override-existing-serviceaccounts \
--region=us-east-1
```
```
---
apiVersion: rbac.authorization.k8s.io/v1beta1
kind: ClusterRoleBinding
metadata:
name: harness-delegate-cluster-admin
subjects:
 - kind: ServiceAccount
name: default # Replace with your service account name, for example myserviceaccount
namespace: harness-delegate-ng
roleRef:
kind: ClusterRole
name: cluster-admin
apiGroup: rbac.authorization.k8s.io
---
```
```
...
spec:
serviceAccountName: myserviceaccount # Use the same service account name you used in the ClusterRoleBinding.
containers:
   - image: harness/delegate:latest
imagePullPolicy: Always
name: harness-delegate-instance
ports:
     - containerPort: 8080
...
```
```
connector:
name: aws-irsa-cross-account
type: Aws
spec:
credential:
type: Irsa
crossAccountAccess:
crossAccountRoleArn: arn:aws:iam::ACCOUNT_B:role/target-role
region: us-east-1
delegateSelectors:
   - eks-delegate
```
```

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
