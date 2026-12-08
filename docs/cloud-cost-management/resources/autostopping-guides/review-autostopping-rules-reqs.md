---
title: "review-autostopping-rules-reqs"
path: /cloud-cost-management/resources/autostopping-guides/review-autostopping-rules-reqs.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
#### AWS: EC2 VMs and auto scaling groupsDirect link to heading(aws-ec2-vms-and-auto-scaling-groups)

Review the following prerequisites and set up related questions.

**Prerequisites**

The following prerequisites are needed:
- Ensure that you have AWS EC2 VMs or Auto Scaling Groups created
- Ensure that you have access to CUR.
- Permissions to create a cross-account role.

**Questionnaire**
- How are the VMs accessed?
 1. DNS link
 2. SSH
 3. RDP
- What is the protocol used for accessing these VMs?
 1. HTTP/HTTPS
 2. TCP \(SSH, RDP, etc.\)
- Do you use a load balancer like ALB for non-prod workloads?
- Do you use Route53 to manage DNS?
- What is the life cycle of these VMS?
 1. Short-lived and dynamically created \(ephemeral instances, created via deployment scripts, etc..\)
 2. Long-lived static environments \|
- Do you use AWS Gov Cloud?
- Are these VMs shut down during non-working hours?
- Do you use Reserved instances for non-prod workloads?
- Do you use Spot instances?
- What is the platform type that you use?
 1. Windows
 2. Linux
- How many developers access the instances?
- What is the number of instances?

#### Amazon ECSDirect link to heading(amazon-ecs)

Review the following prerequisites.
- Access to CUR.
- Permissions to create a cross-account role.
- Permissions for AWS ECS and Resource Inventory Management.
- Permissions for AWS Resource Optimization Using AutoStopping Rules.
- HTTP/HTTPS-based applications running on ECS
- ECS running on EC2 nodes or Fargate

#### AzureDirect link to heading(azure)
- Ensure that you have Azure on-demand VMs created
- Make sure that you have the **Application Administrator** role assigned for your Azure AD. Users in this role can create and manage all aspects of enterprise applications, application registrations, and application proxy settings. For more information, go to [Application Administrator](https://docs.microsoft.com/en-us/azure/active-directory/roles/permissions-reference#application-administrator).
- Many Azure CLI commands act within a subscription. Ensure that you have selected the right subscription before executing the commands. If you need to switch the subscription, use the following command:
`az account set -s <``subs id/name``>`
For more information, go to [Manage Subscriptions](https://docs.microsoft.com/en-us/cli/azure/manage-azure-subscriptions-azure-cli)
- Permissions to create an application gateway:
 - A dedicated subnet with no other resources
 - A public IP belonging to the same VPN as the application gateway
  - SKU: Basic for V1 Application gateway and Standard for V2 application gateway
  - Type: Static or Dynamic
- Permissions to create Azure function and a dedicated storage account
- SSL certificate in **\*.pfx** format to support HTTPS traffic if required. You can use a wild card certificate or specific to the domain certificate
- How are the VMs accessed?
 1. DNS link
 2. SSH
 3. RDP
- What is the protocol used for accessing these VMs?
 1. HTTP/HTTPS
 2. TCP \(SSH, RDP, etc.\)
- Do you use an ApplicationGateway or WAF for non-prod workloads?
- Are the VMs publicly accessible?
- What DNS provider do you currently use?
- What is the life cycle of these VMS?
 1. Short-lived and dynamically created \(ephemeral instances, created via deployment scripts, etc..\)
 2. Long-lived static environments
- Are these VMs shut down during non-working hours?
- Do you use Reserved Instances for non-prod workloads?
- Do you use Spot instances?
- What is the platform type that you use?
 1. Windows
 2. Linux
- How many developers access the instances?
- What is the number of instances?

#### Kubernetes clustersDirect link to heading(kubernetes-clusters)
- Ingress controller installed. For more information, go to [Supported Ingress Controllers for Kubernetes AutoStopping](../../../cloud-cost-management/resources/whats-supported.md).
- Ensure that you have Cluster Autoscaler enabled for EKS with managed node groups
- For EKS:
 - Ensure that you have access to \(Cost Usage Report\) CUR.
 - Permissions to create a cross-account role.
- What is the Kubernetes version?
- Do you use Fargate on Kubernetes?
- Do you have Cluster Autoscaler?
- Do you use Helm to install your apps?
- Do you use an ingress controller? If yes, which one?
- Do you use end-to-end TLS for your Kubernetes workloads or does the TLS get terminated at the ingress controller?

#### Google Cloud Platform \(GCP\)Direct link to heading(google-cloud-platform-gcp)

Review the following set up related questions.
- How are the VMs accessed?
 1. DNS link
 2. SSH
 3. RDP
- What is the protocol used for accessing these VMs?
 1. HTTP/HTTPS
 2. TCP \(SSH, RDP, etc.\)
- Are the VMs publicly accessible?
- What DNS provider do you currently use?
- What is the life cycle of these VMS?
 1. Short-lived and dynamically created \(ephemeral instances, created via deployment scripts, etc..\)
 2. Long-lived static environments
- Are these VMs shut down during non-working hours?
- Do you use Reserved Instances for non-prod workloads?
- Do you use Spot instances?
- What is the platform type that you use?
 1. Windows
 2. Linux
- How many developers access the instances?
- What is the number of instances?

| [Previous Configuring Autostopping Proxy as a Downstream to AWS ALB](../../../cloud-cost-management/resources/autostopping-guides/create-autostopping-proxy-as-downstream-alb.md) | [Next Spot Orchestration](../../../cloud-cost-management/resources/autostopping-guides/spot-orchestration-for-aws-ec2.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic covers the requirements for creating AutoStopping Rules on all supported cloud platforms. Before you begin creating AutoStopping Rules, make sure you have reviewed the following:
- Prerequisites
- Questionnaire about your cloud setup and resources