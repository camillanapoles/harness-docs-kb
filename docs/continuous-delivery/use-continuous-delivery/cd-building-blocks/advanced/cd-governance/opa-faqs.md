---
title: "Generate an error if the pipeline is inline"
path: /continuous-delivery/use-continuous-delivery/cd-building-blocks/advanced/cd-governance/opa-faqs.md
depth: 5
in_degree: 0
out_degree: 11
images_b64: 0
---
# Generate an error if the pipeline is inline
deny[msg] {
input.pipeline.gitConfig # Check if gitConfig exists

# Display a user-friendly error message
msg := sprintf("Pipeline is inline")
}
```
```
User: arn:aws:iam::<ACCOUNT_ID>:user/<USER_NAME> is not authorized to perform: codecommit:ListRepositories because no service control policy allows the codecommit:ListRespositories action
```
# Deny a pipeline if an Approval step is missing approver inputs
deny[msg] {
  stage := input.pipeline.stages[_].stage
  step := stage.spec.execution.steps[_].step
  step.type == "HarnessApproval"
  count(step.spec.approverInputs) == 0
  msg := sprintf("Approval step '%s' in stage '%s' is missing approver inputs", [step.name, stage.name])
}
```
```go
package harness.policies

default allow = false

deny_execution {
  input.request.method == "POST" # Assuming we are checking for a specific HTTP method
  pipeline := input.request.body.pipeline
  expression := pipeline.steps[_].expression
  contains(expression, "dangerous_function") # Check if the expression contains a dangerous function
}

contains(expression, substring) {
  expression = substring
}

contains(expression, substring) {
  startswith(expression, substring_with_dot) # Check if the substring appears with a dot after it (to avoid matching within function names)
  index := indexof(expression, ".")
  expression[index + 1:] == substring
}
```
```go
package template

deny[msg] {
  step := input.template.spec.execution.steps[_].step
  step.templateRef == "my_template"
  step.gitConfig.branch == "testing"
  msg := sprintf("Step '%s' in template '%s' cannot come from branch 'testing'", [step.name, input.template.metadata.name])
}
```
deny[msg] {
stage = input.pipeline.stages[_].stage
step = stage.spec.execution.steps[_].step
step.type == "BuildAndPushGCR" or
step.type == "BuildAndPushACR" or
step.type == "BuildAndPushGAR"
msg = sprintf("Step type '%s' is not allowed in this pipeline", [step.type])
}
```
template := "account.deploystagetemplate"
stableVersion := "v2"

# Deny a pipeline if the stage uses the template above
# without the stable version stated
deny[msg] {
	stage = input.pipeline.stages[_].stage

	# Check if the stage matches but doesn't have a template
	stage.template.templateRef == template
	stage.template.versionLabel != stableVersion

	# Show a human-friendly error message
	msg = sprintf(
		"Stage %s, has template %s, with version %s, it should be version %s",
		[stage.name, template, stage.template.versionLabel, stableVersion],
	)
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article addresses some frequently asked questions about Harness OPA Policies.

Why is the full OPA policy evaluation message not displayed in the console?

The full OPA policy evaluation message is not displayed in the console because the Policy step is not available for all stage types. An enhancement request has been filed to improve this.

What does the Policy Evaluation tab in the pipeline display?

The Policy Evaluation tab is designed to display On\_Run events and policy sets. Policies evaluated during On\_Step or on-save events are not shown in the Policy Evaluation tab. Instead, the outputs for such events are logged at the step level and can be viewed in the console logs.

Can OPA policies be applied to filters?

No, applying OPA policies on filters is not supported. During stage and pipeline evaluations, filters are ignored when OPA policies are applied.

Can OPA policies be used to enforce artifact selection in a pipeline?

OPA policies can enforce conditions on artifact selection, but they do not override manually provided artifacts. Ensure that policies align with the expected artifact sources.

## General governance FAQsDirect link to heading(general-governance-faqs)

How do I use OPA policy to enforce environment type for each deployment stage in a pipeline, such as production or pre-production?

The infra details are passed as stage specs.

For example, to access the environment type, the path is `input.pipeline.stages[0].stage.spec.infrastructure.environment.type`. You must loop across all the stages to check the infrastructure spec.

What payload type does the Policy step support?

Policy step is only supported against a JSON payload.

How do I form an OPA policy to identify the pipeline source?

Pipeline YAML does not include a pipeline source identifier. Remote pipelines include a `githubConfig` section, which you can use to form the required policy.

How do I check what YAML is checked against the OPA policies?

To view the YAML that Harness passes to the OPA engine:
1. Create any policy and apply it to the pipeline.
2. Go to **Evaluations** under the **Policies** menu.
3. Select the required pipeline and open the policy.
4. View the YAML in the **Input** window.

How do I filter policy evaluation by status?

The **Evaluations** section of policies has a dropdown to filter by policy evaluation status. Only the failed and success statuses are supported. The warned status is not supported.

How do I create an OPA policy to enforce environment type?

The infra details are passed as stage specs. For example, to access the environment type, the path is `input.pipeline.stages[0].stage.spec.infrastructure.environment.type`. You must loop across all the stages to check the infrastructure spec.

How do I pass variables to the Rego policy language?

The OPA engine is designed to enforce policies based on data and rules that are predefined and provided as policies. It does not support taking dynamic input/variable values for policy evaluation during evaluations because policies are typically intended to be static and consistent. You can add a policy step as a workaround to work with variables during executions.

What could be the reason for an SSH timeout?

If you encounter an SSH timeout error, check the following possible causes:
- Check whether you can SSH from the delegate terminal to the host itself.
- Check whether the firewall rules include the delegate IPs in the allowlist.
- Check whether the host is reachable before or during first-time setup.
- Check whether the proxy or VPN has the correct configuration.
- Check whether a policy rotates IPs. If so, update the existing configuration.
- Check whether the host URI or credentials have changed.
- Check whether the correct delegate is picked during the execution. If not, use a delegate selector to pick the correct one.
- Check whether the timeout defined for the step is sufficient to reach the host. If not, increase it.
- Check whether any enabled feature flags cause this issue.

Is there any way to enforce the pipeline naming convention while creating or cloning the pipeline?

There is no built-in way to enforce pipeline naming conventions while creating or cloning pipelines in Harness. However, you can create a OPA policy that can be applied using the On Save event for a pipeline to enforce the naming convention.

The policy can check if the pipeline name matches the repo name and deny the pipeline creation if it does not match. For more information, go to [Harness Policy As Code overview](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/advanced/cd-governance/harness-governance-overview.md).

Can I deploy a Lambda function without the update-function-code policy?

Harness needs this permission to modify code in lambda function and in rollback also this is needed. Although, you can deploy a new function without this permission but cannot update an existing function.

What is the account setting for image pull policy for setupAddonContainer during the initialize phase?

The account setting `Default Image Pull Policy For Add On Container` controls the image pull policy for setupAddonContainer during the initialize phase.

How do I differentiate between inline and remote pipelines in OPA policy?

In the remote pipeline when passed against the OPA engine, Harness passes the following information:

Remote pipelines have git-config info in YAML but for the inline pipeline, we do not pass anything. It starts directly with the identifier:

You can create a policy to check this information.

Why do I see delay in OPA evaluation for remote pipelines?

In the case of remote pipelines, where customers can make updates to files in Git, we provide validations asynchronously when a user attempts to access the file. If a customer opens the pipeline through the user interface, they will encounter an option labeled "validations." In the event of a failure in the OPA policy, we will be able to inform the user that a modification was made in Git that is not in compliance. This is done to give the user insight into the situation, although we will not be able to prevent users from still making updates to YAML files in Git.

How can I validate an issue while saving a pipeline?

To validate an issue, first review how Harness saves a pipeline:
- When a user saves a pipeline, Harness validates the YAML using the schema.
- If the pipeline contains templates, Harness fetches the templates and nested templates to detect any issues.
- Harness creates filters and other validations based on the different stage types.
- Harness performs policy evaluations.
- Finally, Harness handles inline versus remote storage, where a remote dependency exists.

The pipeline size, nested structure, and location can vary the response times. If you experience latency in API responses, consider these steps and take action accordingly.

Is there a way to determine whether the pipeline method was stored remotely or inline?

This information is available through our OPA policies. To illustrate, you can create a policy to validate the pipeline YAML/JSON when running the pipeline. Here is an example policy:

How do I parse multiple YAML manifests in policy steps?

OPA evaluations are performed using JSON inputs for evaluation purposes. The system automatically converts YAML data into JSON and then forwards it to the OPA service for evaluation. While this process works for single YAML files, for multiple YAML files it will not work since we do not support it.

Is it possible to access the JSON/YAML input passed to the policy engine in the pipeline?

Unfortunately, you cannot refer to this JSON within the pipeline. However, you can access all evaluated policies, along with their input, through the UI.

Is there a method for enforcing pipeline naming conventions during pipeline creation or cloning?

There is no built-in mechanism to enforce pipeline naming conventions when creating or cloning pipelines in Harness. Nevertheless, you can establish an OPA policy and apply it using the On Save event for a pipeline to enforce the naming convention.

Does OPA policy evaluate by resolving expressions present in pipeline YAML?

OPA policies cannot evaluate runtime input variables on their own. You can implement policy steps in the pipeline to run the policy against the provided variable value.

Is there a way to update the ECS scaling policy without redeploying the ECS service?

Many users opt for a shell script approach, where a configuration file is utilized and set as an environment variable. Subsequently, a shell script is crafted to execute the relevant AWS CLI commands, facilitating the update of scaling policies for a deployed service. This versatile method allows for customization and automation across various scenarios and configurations.

How do I know if a deployment is failing due to a Service Control Policy implemented in my AWS account?

If there is any restriction from SCP, you get an error with an explicit deny in a service control policy:

What does the term delegate expiration mean?

Delegates expire after six months. Delegate expiration does not mean the delegate stops working. You may experience issues because the backend has moved too far ahead, and the delegate is no longer backward compatible. For more information, go to . For delegate release notes, go to [Delegate release notes](../../../../../release-notes/platform/delegate.md).

Why is the GitConfig block not available for remote pipeline policy evaluation?

Policies are evaluated first in case of pipelines being saved and for the first time, we create the pipeline inline and then perform git sync to sync the file with git repo. This may cause a false alert for the first save but should not have an issue in the next modifications.

What limitations in Go template rendering of manifests compared to Helm have been identified, and how has the decision been made to address this issue by running it as a Helm job?

Helm template can render the manifests but Go template cannot. There are limitations in the Go template. You can run it as a Helm job.

For a Helm template and a network policy update that uses Blue-Green or Canary deployments, run the Apply step and apply the network policies before deploying. For more information, go to [Kubernetes Apply step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/cd-k8s-ref/kubernetes-apply-step.md).

Can manual approval stages in Harness be configured to make approverInputs mandatory?

The approver inputs are optional by default. However, it is possible to enforce a policy that denies a pipeline from proceeding if the approver input is not provided. Below is an example of a policy that can be applied using the On Run/On Save event for a pipeline:

Can I implement a system that enables customers to define quotas or limits for service instances?

No, we do not have a mechanism to let users cap their service instance below their subscribed amount and have the system warn you. But, one can always bake an OPA policy step that triggers a warning in their pipelines if their quota is reached. For more information, go to [Add a Policy step to a pipeline](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/advanced/cd-governance/add-a-governance-policy-step-to-a-pipeline.md).

What permissions are required to restrict access to creating or editing OPA policies?

To control the ability to create or edit OPA policies, use the `core_governancePolicy_edit` permission. For a list of permissions, go to .

Is there a method to configure the Harness GitOps agent auto updater to use our Artifactory proxy for Docker Hub, considering a policy of not allowing Kubernetes clusters to access the public internet directly?

Organizations can import the GitOps Image from the specified [Docker Hub repository](https://hub.docker.com/r/harness/gitops-agent/tags) into their JFrog Artifactory. However, utilizing the auto updater feature may not be feasible in this scenario. Nonetheless, manual copying of the image to the Artifactory and subsequent pulling from there remains an alternative approach. For more information, go to [Install a Harness GitOps Agent](../../../../../continuous-delivery/use-gitops/gitops-entities/agents/install-a-harness-git-ops-agent.md).

Can one use OPA policies for Terraform lint?

Yes, for Infrastructure as Code Management \(IaCM\) within Continuous Delivery \(CD\), you can use OPA \(Open Policy Agent\) policies for Terraform linting.
- For CD, you need to export the lint to a variable, limited to `256KB`, and pass it to the policy step, as we do not have a native lint step.
- For IaCM, while there is not a built-in `tflint` step, it can be accomplished using a plugin. OPA policies can be written against Terraform plan, workspace, and state for enforcing governance. For more information, go to [Add a Policy step to a pipeline](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/advanced/cd-governance/add-a-governance-policy-step-to-a-pipeline.md).

Is there any OPA policy to prevent certain expressions in pipelines?

To create an OPA policy that prevents certain expressions in pipelines, define rules that evaluate the expressions used in your pipelines and deny execution based on specific criteria. The following is a simplified example:

How do I write a policy that restricts a step from a template to come from a branch named testing?

The following policy denies a step if it comes from a branch named `testing`:

How do I ensure a stage with a step group appears before a stage with a Kubernetes deployment?

You can create an OPA policy to ensure this.

How can I force a template consumer to a new version?

You can use the provided OPA policies to enforce this. For more information, go to [Sample policy use cases](../../../../../harness-platform/use-harness-platform/governance/policy-as-code/sample-policy-use-case.md).

Can I write a policy that restricts the Build and Push to GCR, GAR, and ACR step types?

Yes. For example:

What is Harness' pipeline execution history retention policy?

Harness retains pipeline execution data for 6 months. For more information, go to [Data retention](../../../../../harness-platform/use-harness-platform/references/data-retention.md).

Can I enforce the reconciliation of changes in a template with consuming pipelines?

Yes, one can utilize Open Policy Agent \(OPA\) to enforce the use of a stable template, ensuring consistency across consuming pipelines. Here is an example OPA policy:

You can always update the template versions manually. Go to [Reconcile pipeline templates](../../../../../harness-platform/use-harness-platform/templates/reconcile-pipeline-templates.md) for more information.

Does Harness enforce any policy that denies the fetching of the latest tag of an image, as indicated by the error message \`admission webhook: denied the request. Validation error: An image tag is required. rule require-image-tag failed at path\`?

Harness does not enforce any policy regarding fetching the latest image tags. To debug this error, consider the following implementations:
- Ensure the correct image tag is specified in the YAML configuration.
- For more details, go to [Latest Published Tag](../../../../../continuous-delivery/troubleshooting-and-resources/knowledge-base-article/last-published-tag.md).

How can I prevent Terraform state drift caused by AWS ECR permissions policies created by Harness?

There are a couple of approaches you can take to mitigate this issue:
- Pre-create ECR repository: To avoid state drift, consider creating the ECR repository with the necessary permissions beforehand. Create an IAM policy that grants the required permissions for Harness actions, such as creating and updating services, tasks, and container instances. Attach this policy to the IAM role used by the ECS cluster. By doing this, ensure that the ECR repository has the correct permissions from the start, reducing the likelihood of drift.
- Modify Harness AWS connector permissions: Another option is to prevent Harness from altering IAM policies by adjusting the permissions within the Harness AWS connector. However, be cautious with this approach as it may impact the functionality of your deployment pipeline. Removing permissions related to the IAM policy from the Harness AWS connector can prevent unwanted changes to ECR permissions policies. Evaluate the impact on your workflow before implementing this solution.

By managing permissions and considering the implications of changes made by Harness, you can effectively address Terraform state drift and maintain the stability of your deployment environment.

What ECR permissions policy does Harness create as part of the AWS Lambda service deployment?

Harness creates the policy which is essential for performing various ECS-related actions like creating and updating services, tasks, and container instances.

How do I avoid Terraform state drift when Harness creates a permissions policy and applies it to the AWS ECR repository that I specify as an artifact location for my AWS Lambda deployment?

To prevent Terraform state drift, we recommend that you create the ECR repository with the required permissions beforehand. This can be achieved by crafting an IAM policy that grants the necessary permissions and attaching it to the IAM role utilized by the ECS cluster.

Alternatively, you can prevent Harness from altering IAM policies by removing the relevant permissions from the Harness AWS connector. However, this could affect the functionality of your deployment pipeline.

How can policy evaluations be conducted through an API?

Policy evaluations cannot be done through APIs.

| [Previous OPA policies for CD entities](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/advanced/cd-governance/opa-policies-for-cd-entities.md) | [Next Failure strategy support for Service and Environment](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/failure-strategy-service-env.md) |

Last updated 4 days ago

Was this helpful?

```
"pipeline": {
  "gitConfig": {
   "branch": "master",
   "filePath": ".harness/test_GITX_OAUTH.yaml",
   "repoName": "harness-pipeline"
  },
  "identifier": "test_GITX_OAUTH",
```
```
"pipeline": {
  "identifier": "test",
  "name": "test1234",
```
```
package pipeline