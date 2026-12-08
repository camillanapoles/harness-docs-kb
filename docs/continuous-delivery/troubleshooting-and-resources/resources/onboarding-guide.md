---
title: "onboarding-guide"
path: /continuous-delivery/troubleshooting-and-resources/resources/onboarding-guide.md
depth: 3
in_degree: 1
out_degree: 23
images_b64: 0
---
### Prerequisite: Complete Harness Platform onboardingDirect link to heading(prerequisite-complete-harness-platform-onboarding)

You should review and complete the following prerequisites.
- [Harness Platform onboarding guide](../../../harness-platform/new-to-harness-platform/get-started.md)
- [Harness Platform key concepts](../../../harness-platform/new-to-harness-platform/overview.md)

### Step 1. Review key CD concepts & supported integrationsDirect link to heading(step-1-review-key-cd-concepts-and-supported-integrations)
- [Supported integrations](../../../continuous-delivery/new-to-continuous-delivery/cd-integrations.md)

### Step 2. Create your first CD pipelineDirect link to heading(step-2-create-your-first-cd-pipeline)

We recommend you use either the [Harness UI](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9/new-to-harness-platform/get-started/harness-ui-overview) or the [Harness CLI](../../../harness-platform/use-harness-platform/automation.md) for learning how to create pipelines as well as for creating your first pipeline. Additionally, you should use a Harness-provided sample app here so that you can see how the basic features work. The tutorials below are all based on a sample app. You will onboard your own app in the next step.
- [All CD & GitOps tutorials](../../../continuous-delivery/troubleshooting-and-resources/tutorials/cd-gitops-tutorials.md)
- [Kubernetes pipelines & GitOps workflows](../../../continuous-delivery/troubleshooting-and-resources/tutorials/kubernetes-container-deployments/manifest.md)
- [Serverless pipelines](../../../continuous-delivery/troubleshooting-and-resources/tutorials/aws-deployments/aws-lambda.md)
- [VM pipelines for traditional apps](../../../continuous-delivery/troubleshooting-and-resources/tutorials/aws-deployments/aws.md)
- [Amazon ECS pipelines](../../../continuous-delivery/troubleshooting-and-resources/tutorials/aws-deployments/amazon-ecs.md)
- [Automate pipeline execution through pipeline triggers](../../../harness-platform/use-harness-platform/triggers/tutorial-cd-trigger.md)

### Step 3. See advanced CD concepts in actionDirect link to heading(step-3-see-advanced-cd-concepts-in-action)

Now you are ready to learn advanced CD concepts through the following tutorials.
- [Templates](../../../harness-platform/use-harness-platform/templates/create-pipeline-template.md)
- [Notifications](../../../harness-platform/use-harness-platform/notifications-alerts-and-banners/notifications/notifications-overview.md)
- [Approvals](../../../harness-platform/use-harness-platform/approvals/approvals-tutorial.md)
- [Continuous Verification](../../../continuous-delivery/troubleshooting-and-resources/tutorials/kubernetes-container-deployments/prometheus.md)
- [Infrastructure Provisioning as part of CD pipeline](../../../continuous-delivery/troubleshooting-and-resources/tutorials/aws-deployments/cloudformation.md)
- [Variables & Expressions](../../../harness-platform/use-harness-platform/variables-and-expressions/harness-variables.md)

### Step 4. Automate onboarding for your own appDirect link to heading(step-4-automate-onboarding-for-your-own-app)

We recommend you either use Git Experience, Harness Terraform Provider or the Harness REST API for this step.
- [Git Experience](../../../harness-platform/use-harness-platform/git-experience/git-experience-overview.md)
- [Terraform Provider](../../../harness-platform/use-harness-platform/automation/terraform-provider/harness-terraform-provider-overview.md)
- [API](../../../harness-platform/use-harness-platform/automation/api/api-quickstart.md)

### Step 5. Add governance guardrailsDirect link to heading(step-5-add-governance-guardrails)
- [Policy-as-Code](../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

### Step 6. Become a Harness Certified ExpertDirect link to heading(step-6-become-a-harness-certified-expert)

#### Developer CertificationDirect link to heading(developer-certification)

This [certification](../../../continuous-delivery.md) is the starting point for evaluating your understanding of Harness CD & GitOps concepts.

#### Administrator CertificationDirect link to heading(administrator-certification)

After completing the Developer Certification, you are now ready to test your skills as a Harness CD & GitOps Administrator through the [Administrator certification](../../../continuous-delivery.md).

#### Architect CertificationDirect link to heading(architect-certification)

After completing the Administrator Certification, you are now ready to test your skills as a Harness CD & GitOps Architect through the [Architect certification](../../../continuous-delivery.md).

| [Previous Service Licensing for CD](../../../continuous-delivery/troubleshooting-and-resources/resources/service-licensing-for-cd.md) | [Next Service and Environment V2 Migration \(Archived\)](../../../continuous-delivery/troubleshooting-and-resources/resources/upgrade-cd-v2.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness CD & GitOps is purpose built to automate deployment of your software artifacts, usually generated as output of a Continuous Integration \(CI\) process, to a target deployment infrastructure. This artifact can be a container image or a serverless function or a traditional monolithic application or a custom format specific to your company. Similarly, the deployment infrastructure can be a Kubernetes cluster, serverless function providers such as AWS Lambda or Google Cloud Functions or even Virtual Machines running on AWS, Google Cloud, Azure or Physical Data Center.