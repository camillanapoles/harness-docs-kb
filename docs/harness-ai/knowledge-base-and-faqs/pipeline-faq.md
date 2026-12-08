---
title: "Step 1"
path: /harness-ai/knowledge-base-and-faqs/pipeline-faq.md
depth: 2
in_degree: 4
out_degree: 20
images_b64: 0
---
# Step 1
name: select_delegate
identifier: select_delegate
spec:
spec:
script: |
HOST_SELECTOR=$HOSTNAME
...
outputVariables:
  - name: HOST_SELECTOR
type: String
value: HOST_SELECTOR
# Step 2
name: use delegate
identifier: use_delegate
spec:
...
delegateSelectors:
  - <+execution.steps.select_delegate.output.outputVariables.HOST_SELECTOR>
```
```bash
json_content='<+pipeline>'
variables=$(echo "$json_content" | jq -r 'recurse | objects | select(has("variables")) | .variables | to_entries | map("\(.key) = \(.value)") | join(" ")')
echo "$variables"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page answers frequently asked questions about pipelines in Harness. For additional information and questions about pipelines generally, pipeline components \(such as delegates, connectors, and secrets\), and module-specific pipelines \(such as build and deploy pipelines\), go to the module and [Platform documentation](../../harness-ai/platform.md) and the other FAQ pages.

## General/miscellaneousDirect link to heading(general-miscellaneous)

How many pipelines can I have?

There is no limit to the number of pipelines you can create in a project.

Is there a character limit for pipeline names?

Pipeline names are limited to 128 characters.

What Harness method does recommend to update all pipelines when underlying configs were updated in the Git repository?

Harness Git Experience typically syncs unidirectional, from Harness to your Git repos. However, with bidirectional sync enabled, changes made on either the Git repo or Harness are automatically synchronized.

Go to [Set up bidirectional sync for Git Experience](../../harness-ai/use-harness-platform/git-experience/gitexp-bidir-sync-setup.md) to configure bidirectional sync.

How does bidirectional sync for Git Experience handle a default pipeline repo with branch protection?

Branch protection rules in Git serve as safeguards that cannot be tampered with or bypassed by Harness. Therefore, actions are restricted to the capabilities of the access token you provide.

When Harness initiates a push, it operates with the same authority as a user issuing commands through their CLI. Harness Git Experience ensures that you are always working with the latest updates, eliminating any chance of stale data.

If you are not utilizing bidirectional sync, Harness will not automatically update anything. While execution utilizes the latest version, outside of that, you might encounter outdated pipelines or entities based on the last time they were executed or manually reloaded. However, with bidirectional sync enabled, you will consistently see the most up-to-date version pulled directly from Git.

To manually pull the latest version of a remote pipeline, input set, or template, go to . You can reload from the UI or through the API.

When I try to open a Git-stored pipeline, why does not the branch dropdown display all the branches?

This behavior is expected. Harness returns a maximum of 100 branches per branch listing API call to limit latency and Git provider rate limit consumption, so a repository with a large number of branches does not show every branch in the dropdown. To select a branch that is not listed, enter the full branch name manually. Pipeline execution uses the branch name directly and does not depend on the branch listing API.

Go to to understand the limit and the per-provider search support.

Why does the Repository dropdown in Git details not filter as you enter text?

Repository search runs only on the V2 repository listing flow, which is behind the `CDS_LIST_REPO_V2` feature flag. Without the V2 flow enabled, the dropdown does not filter as you enter text, so you scroll the paginated list instead. Contact [Harness Support](mailto:support@harness.io) to enable the flag.

A global GitHub connector that uses the `github.com` URL also falls back to the V1 listing flow, which lists repositories without the V2 search and infinite scroll enhancements. Create GitHub connectors at the organization level instead. To select a repository that the dropdown does not list, enter the full repository name manually.

Go to to review every case that affects repository search.

Where to find the callback\_id parameter needed for approving the Harness pipeline via API?

Set the **Callback ID** in the Approval step, under **Approval Callback Identifier**.

Does the Harness NextGen community edition support LDAP login?

Community edition did not support LDAP. As of December 2023, the community edition is retired in favor of [Harness Open Source](../../docs/open-source/overview.md).

Can monitoring be added for changes to a Harness file-store object?

Currently, there is no support for connecting monitoring services for the Harness file-store.

How can I determine which Harness version I am using?

Go to [Harness version](https://app.harness.io/gratis/ng/static/versions.md) to check the version you are running.

Can Harness console output image files?

Harness console does not support rendering image files.

## Pipeline access controlDirect link to heading(pipeline-access-control)

Can I disable a pipeline?

With Harness CD, you can use a [Deployment freeze](../../docs/continuous-delivery/manage-deployments/deployment-freeze/index.md) to do this.

How do I fix the error "You are missing the following permission: Create / Edit Pipelines"?

To create or edit pipelines, you need the Create/Edit or Write pipelines permission in Harness. Your permissions are determined by your assigned .

Can I use RBAC to hide pipelines?

Harness RBAC does not offer a setting to hide pipelines. However, you can achieve this by creating a role and resource group that has visibility \(access\) to specific pipelines. Then assign users to the role and resource group accordingly. This way, users can view a limited set of pipelines and execute them only if permitted by the resource group assignments. Go to [RBAC in Harness](../../harness-ai/use-harness-platform/platform-access-control.md) and [Resource group scope and refinement](../../harness-ai/use-harness-platform/platform-access-control/manage-resource-groups.md) to configure role-based visibility.

Can I provide access to specific pipelines in Harness?

You can use [Harness RBAC](../../harness-ai/use-harness-platform/platform-access-control.md) to create a [resource group](../../harness-ai/use-harness-platform/platform-access-control/manage-resource-groups.md) that has visibility \(access\) to specific pipelines.

Can I allow a user to edit existing pipelines but not create new pipelines?

Harness does not distinguish the create and edit permissions. To block creation while allowing editing of pipelines, you need to use [Harness RBAC](../../harness-ai/use-harness-platform/platform-access-control.md) to create a role with the `Create/Edit` pipeline permission, and define a resource group containing the specific pipelines that you want the user to be able to edit. Then assign the user to that role/resource group accordingly.

By selecting specific, individual pipelines when configuring the resource group, the user can edit the selected existing pipelines only. They cannot create new ones. Note that whenever new pipelines are created, you must adjust this resource group to include the new pipelines if you want the user to be able to edit them.

Can I make my pipeline dependent on the RBAC permissions of the user that runs the pipeline?

Harness does not have a variable like `<+currentuser.role>` that returns the role for user running the pipeline; however, you can use a variable to get the user's email address. Go to the to retrieve the triggering user's email address.

You can also set the first step of the pipeline to call the [Get aggregated user](https://apidocs.harness.io/tag/User#operation/getAggregatedUser) endpoint, which lists all roles assigned to the user, and then configure a [conditional execution](../../harness-ai/use-harness-platform/pipelines/step-skip-condition-settings.md) that only allows the pipeline to proceed if the roles pass a JEXL condition.

Can Harness NextGen sync projects, connectors, etc., to GitHub in addition to pipelines, InputSets, and templates?

No, Harness NextGen Git Experience only supports syncing pipelines, input sets, and templates to Git repositories. Other entities such as projects and connectors cannot be synced to Git repositories using Harness NextGen Git Experience.

How can you trigger a Lambda function from Harness and pass variables such as credentials \(username and password\) during the trigger?

To trigger a Lambda function from Harness and pass variables such as credentials, you can use the below steps:
- In the Payload section, you can pass in any variables or data you want to send to the Lambda function. For example, you can pass in credentials as environment variables or as part of the payload data.
- Save and run the pipeline to trigger the Lambda function with the specified payload.

You can use Harness trigger functionality to trigger the AWS Lambda pipeline execution based on your requirements. You can use Cron-based Triggers, Trigger pipelines on a new artifact or Webhook triggers.

What happens if a test pipeline is triggered from the deployment pipeline?

The triggered test pipeline will run independently and will not be part of the original deployment pipeline. It will have its stages and steps, separate from the deployment pipeline.

How can you handle test failures if the test pipeline is triggered independently?

If the test pipeline fails, you can utilize the rollback feature to revert the deployment. However, this rollback functionality depends on having a previous successful execution to revert to.

Is there a way to integrate the triggered test pipeline within the original deployment pipeline?

No, currently there is no way to fully integrate a triggered test pipeline within the original deployment pipeline. The test pipeline will always operate as a separate entity.

## APIDirect link to heading(api)

Can I run pipelines through the API or CLI?

Yes, you can execute the pipeline through the [Pipeline execution API](https://apidocs.harness.io/tag/Pipeline-Execution).

You can use the API curl or custom webhook curl in your preferred CLI to execute pipelines.

The Harness CLI does not have a built-in command for pipeline execution.

Which RBAC permissions are required to execute pipeline tasks using the API?

The user needs the same permissions to execute pipeline tasks via API as they would need when running the same tasks through the Harness UI.

Can I block API keys used to trigger pipeline execution per environment?

You can use [Harness Service Accounts](../../harness-ai/use-harness-platform/platform-access-control/add-and-manage-service-account.md) to define granular roles and permissions for what users have access to. This allows you to scope the API keys to specific resources/environments and ensure there is no cross-scope access.

Which API method can I use to invoke a pipeline when using multiple dynamic parameters?

It depends of your scenario. If you use the same set of inputs to invoke a pipeline, Harness recommends that you use the [Execute a Pipeline with Input Set References](https://apidocs.harness.io/tag/Pipeline-Execute/#operation/postPipelineExecuteWithInputSetList) endpoint.

You can refer to an existing input set in the InputSet API method, so you do not need to specify all the parameters each time. For example, if you have a pre-defined input set for staging deployments, you can create an input set called `staging-inputset`, as well as others for different environments. Then, you can use the `environment_name` to dynamically select the appropriate input set.

If your pipeline has a very specific context of each execution, where you need to pass different parameters on each execution, Harness recommends that you use the [Pipeline with Runtime Input YAML](https://apidocs.harness.io/tag/Pipeline-Execute#operation/postPipelineExecuteWithInputSetYaml) endpoint.

Can I use a service account token to approve a pipeline through the API?

Service Account API tokens are not supported for the Approval API. You must use a personal access token.

Can I use the API to get a failed pipeline's error details?

You can use the [getExecutionDetailV2 API](https://apidocs.harness.io/tag/Pipeline-Execution-Details/#operation/getExecutionDetailV2) to get the `executionErrorInfo` if the pipeline's status is `failed`.

What is the GraphQL API query to list executions with details between a specific time range?How do I avoid hitting the GitHub API rate limit when using multiple templates and Git-stored pipelines?

To minimize GitHub calls from Harness, enabling the bi-directional Git Experience can significantly reduce the number of requests.

Can you set up separate failure strategies for individual steps in a step group?

No, failure strategies apply to all steps within a step group.

How can I restrict approval for the user who ran the pipeline?

You can select the **Disallow the executor from approving the pipeline** option in the Approval step.

## Pipeline triggersDirect link to heading(pipeline-triggers)

How can I obtain the triggered build version value, trigger ID, or trigger URL during pipeline runtime when a pipeline is triggered by a PR?

Harness provides specific expressions to access information about the trigger during pipeline runtime. For the username associated with the PR changes, you can use `<+pipeline.triggeredBy.name>`, which will give you the name of the user who initiated the PR. To get the ID of the trigger that fired the execution, the expression `<+pipeline.triggeredBy.triggerIdentifier>` can be utilized. However, it is important to note that Harness does not offer an expression to retrieve the URL to the trigger. Therefore, while you can easily access the username and trigger ID, obtaining the trigger URL directly in the pipeline runtime is not supported.

Can I disable pipeline triggers?

On the Triggers page, switch the **Enabled** toggle to disable a trigger.

How do automated pipeline triggers behave when reconciliation is required?

The automated pipeline triggers will not work until the reconciliation is complete.

What is the webhook identifier for a pipeline trigger?

On the Triggers list, you can find a trigger's [identifier \(ID\)](../../harness-ai/use-harness-platform/references/entity-identifier-reference.md) under the trigger name. You can get the webhook URL by selecting the **Link** icon in the **Webhook** column.

What is the recommended time delay before making an API call to a pipeline trigger's apiUrl?

A good average would be 20-30 seconds, but it is impossible to give a precise interval to wait before calling this API.

This API returns successful responses only when pipeline execution kicks in. Between trigger initiation and pipeline start, Harness loads the pipeline YAML and referred templates, which can take some time, especially if the entities are Git-synced and need to be fetched from Git.

To be safe, Harness recommends a polling approach. For example, try calling the API ten seconds after trigger initiation. If this fails, wait another ten seconds and try again, and so on.

Why do I get an X-TRIGGERED-BY-NAME error when a user with accented characters triggers a pipeline?

This error occurs because the triggered-by user name is passed internally as the `X-TRIGGERED-BY-NAME` HTTP header, and HTTP headers only support ASCII characters \(per RFC 7230\). When a user's display name contains non-ASCII characters such as accented letters \(for example, "Andrés" or "Chávez"\), the HTTP stack rejects the header value with an unexpected-byte validation error.

As a workaround, remove any accented or non-ASCII characters from the user's display name in Harness. For example, change "Andrés" to "Andres" and "Chávez" to "Chavez".

Can I create a trigger that starts another pipeline when one pipeline ends?

You cannot create a trigger for this, but you can set up [Pipeline chaining](../../harness-ai/use-harness-platform/pipelines/pipeline-chaining.md).

How can I pass input variables to pipelines using a custom curl trigger in Harness?

You can pass input variables to a pipeline using a custom curl trigger in Harness by making a POST request to the Webhook URL associated with the pipeline trigger.

You can include your custom variables as JSON data in the request body.

For example:

Replace `{"sample_key": "sample_value"}` with your custom variables, such as `{"tag": "stable-perl"}`, which can be declared as part of the pipeline and provided as runtime inputs when triggering the pipeline.

You could also configure the trigger to ingest payload contents by using `<+trigger.payload...>` expressions in the trigger's pipeline input.

Is there a limit to the number of triggers a pipeline can have?

There is no limit to the number of triggers for a pipeline.

Does Harness NextGen support the same cron syntax for triggers as FirstGen?

Yes, Harness NextGen supports both the QUARTZ and UNIX syntax formats for cron triggers. Go to to configure a cron trigger.

## Stop pipelinesDirect link to heading(stop-pipelines)

What is expected when I abort a pipeline, and what actions are taken to ensure a clean state in the system?

When you [abort a pipeline, stage, or step](../../harness-ai/use-harness-platform/pipelines/failure-handling/abort-pipeline.md), the expected behavior is to take actions to halt the task's execution as promptly as possible.

Harness has a method, `io.harness.delegate.service.DelegateAgentServiceImpl#abortDelegateTask`, that aborts a task. This method typically leverages `Thread.interrupt()` to initiate the abort process. The key here is to interrupt or cancel the running task effectively.

An abort could leave the system in a potentially inconsistent or 'dirty' state, it is crucial to consider rollback procedures.

Delegate actions, such as canceling or ending running tasks, should play a central role in preventing system inconsistencies and maintaining system integrity.

If I abort a pipeline while a step is running, is it immediately stopped or does it finish the step first?

When you [abort a pipeline](../../harness-ai/use-harness-platform/pipelines/failure-handling/abort-pipeline.md), the pipeline finishes executing its current task and then stops the pipeline execution.

What happened to the pause button?

Harness deprecated the pause button because it was inconsistent and put pipelines in a bad state.

## Chain pipelinesDirect link to heading(chain-pipelines)

With chained pipelines, when the main pipeline runs, which pipeline settings take precedence?

Settings are triggered and utilized as the pipeline progresses. For example, the main pipeline runs initially and uses the main pipeline's settings. When the pipeline reaches the Pipeline stage \(the chained/child pipeline\), it uses the child pipeline's settings while executing the chained pipeline.

For example, if the main pipeline has notification settings and the child pipeline has different notification settings, the child pipeline settings only apply while the child pipeline runs. Otherwise the main pipeline settings are used.

In pipeline chaining, can I reference the child pipeline's variables in the parent pipeline without using outputs?

You must use output to export the variable and then you can use a Harness expression to reference the variable in the parent pipeline. For example, this expression calls an artifact tag from a stage in a child pipeline.

Make sure the expression is called in the parent pipeline after the child pipeline runs, or else the value will not be available to resolve the expression.

Can I trigger an Azure pipeline from a Harness pipeline?

To trigger an Azure pipeline from a Harness pipeline, you can use a Shell Script or Run step and invoke/trigger any pipeline using a cURL or webhook.

## Delete pipelinesDirect link to heading(delete-pipelines)

Why cannot I remove a pipeline?

In general, you need delete permissions to remove a pipeline, even if you created the pipeline originally. Your permissions my have changed.

If an error occurs where you cannot delete a pipeline you created, go to [Troubleshoot pipeline executions](../../harness-ai/use-harness-platform/pipelines/troubleshoot-pipeline-executions.md) for steps to enable Force Delete of Harness Resources.

Can I restore deleted pipelines?

Unfortunately, it is generally not possible to recover deleted entities. Some entities can be restored using YAML from the [audit trail](../../harness-ai/use-harness-platform/governance/audit-trail/audit-trail.md), but this is not guaranteed.

When I delete a pipeline, are all logs \(delegate, audit, deploy, build\) produced by the pipeline also deleted?

When a pipeline is deleted, the audit details are retained, and the execution logs are deleted.

## Pipeline executions and logsDirect link to heading(pipeline-executions-and-logs)

Why do I get an account verification error with Harness Cloud builds on the Free plan?

Recently Harness has been the victim of several Crypto attacks that use Harness-managed build infrastructure \(Harness Cloud\) to mine cryptocurrencies. Harness Cloud is available to accounts on the Free tier of Harness CI. Unfortunately, to protect the infrastructure, Harness now limits the use of the Harness Cloud build infrastructure to business domains and blocks general-use domains, like Gmail, Hotmail, Yahoo, and other unverified domains.

To address these issues, you can do one of the following:
- Use the local runner build infrastructure option, or upgrade to a paid plan to use the self-managed VM or Kubernetes cluster build infrastructure options. There are no limitations on builds using your own infrastructure.
- Create a Harness account with your work email and not a generic email address, like a Gmail address.

Can I increase the concurrent pipeline execution limit?

Depending on your plan tier, you can [set the pipeline execution concurrency limit](../../harness-ai/use-harness-platform/pipelines/pipeline-settings.md) up to 1000.

Can I get a pipeline's status while it is running?

While you cannot get the status for the entire pipeline, you can call the status of specific stages or steps.

You can use Harness expressions to reference the status of completed stages and steps in a pipeline, such as:

This can be useful, for example, when configuring [conditional executions](../../harness-ai/use-harness-platform/pipelines/step-skip-condition-settings.md).

Why does the Overview page show an active deployment while the pipeline history indicates it finished successfully?

Go to [Troubleshoot pipeline executions](../../harness-ai/use-harness-platform/pipelines/troubleshoot-pipeline-executions.md) to resolve this status mismatch.

How long are Harness deployment logs visible in the UI?

The default pipeline execution [data retention](../../harness-ai/use-harness-platform/references/data-retention.md) period is six months. However, dashboard and list filters in the UI often default to 30 days. If you are looking for executions older than 30 days, make sure the filter is not limiting the visible data.

Is there a line limit on the console log?

Yes. For details, go to [Deployment logs and limitations](../../docs/continuous-delivery/manage-deployments/deployment-logs-and-limitations/index.md).

What permission do I need to see deployments for all projects?

You need permissions to view pipelines at the account scope to access deployments for all projects. Go to [RBAC in Harness](../../harness-ai/use-harness-platform/platform-access-control.md) to review account-scope permissions and examples.

Can I see all pipeline executions for my account in one place if I am an account admin?

It is not possible to view all pipeline executions for an entire account under a single view due to the . You need to drill down into an organization or project to view the execution history for that org/project.

What queries can I use in the pipeline execution history search?

You can search by pipeline name or tag.

Why does a connector error cause my pipeline to fail?

Connectors are often tied to a secret, such as a password or SSH key, that can expire. Expired credentials are a common cause of execution failures with connector errors. If your build fails due to a connector error, check your connector's configuration to confirm that the credentials are not expired.

How frequently does the Harness connector perform status checks?

Status checks typically occur every 30 minutes.

Why do I get a VAULT operation error with decryption failing after 3 retries for a secret?

Go to [Troubleshoot pipeline executions](../../harness-ai/use-harness-platform/pipelines/troubleshoot-pipeline-executions.md) to diagnose and resolve Vault decryption failures.

Can Harness execute TSQL scripts in Azure?

TSQL scripts can be executed with the Run Step or via a shell script, provided that Harness has the correct access within Azure to run the script.

What is "SYSTEM - dashboard\_cleanup" seen in Audit Trail?

It is a scheduled task designed to clean up dashboards that have no tiles. This includes dashboards with no visualization tiles, and even those with hard-coded text tiles.

When encountering the error message "WARNING: Collection ansible.windows does not support Ansible version 2.13.13," what should be checked?

Check if the Harness Delegate was recently updated, and also confirm the version of Ansible being executed.

## Pipeline templatesDirect link to heading(pipeline-templates)

What is the frequency that you need to reconcile pipeline template changes?

Which version will the templates take of an already configured pipeline trigger?

This will depend on how the template is configured. You can select the version that needs to be selected if the latest one is not configured to be used by default.

What is the purpose of reconciliation within pipeline template changes?

Harness detects updates made to referenced entities if those updates are made outside of Pipeline Studio. When you are viewing a pipeline in Pipeline Studio, if a referenced entity has an update, Harness informs you and prompts you to update the pipeline. This process of updating the referenced entities in the pipeline is called pipeline reconciliation. The process ensures that you are aware that referenced entities have updates, and you can choose to integrate those changes into the pipeline.

Go to [Reconcile pipeline template changes](../../harness-ai/use-harness-platform/templates/reconcile-pipeline-templates.md) to reconcile referenced entity updates.

When I try to upgrade a pipeline to a later version, why is it forcing me to reconcile, even after updating and saving the pipeline with a new template version?

This could be due to modifications in the pipeline template. Significant changes in runtime inputs might prompt the appearance of the reconcile option.

If you deploy new versions of templates, what happens when an existing pipeline consumes a fixed version vs "always use a stable version"?

Versioning a template enables you to create a new template without modifying the existing one. When you plan to introduce a major change in a project that depends on an existing template, you can use versioning. You can create multiple versions of a template.

Can I upgrade a pipeline that is using templates without reconciliation?

If changes are made within the pipeline, then no reconciliation is required. However, if changes are made outside of the pipeline and it has an entity that was recently updated, then reconciliation is required. For example, if you update the environment on the **Environment tab** and not in Pipeline Studio, Harness prompts you to reconcile the pipeline.

What causes entities referenced pipeline to go out of sync?

When Harness APIs detect pipeline template changes that require reconciliation, you get the following error.

`Some of the entities referenced in this pipeline have gone out of sync.`

Go to [Reconcile pipeline template changes](../../harness-ai/use-harness-platform/templates/reconcile-pipeline-templates.md) to resolve the out-of-sync error.

Can you initiate a test pipeline from your deployment pipeline template?

No, triggering another pipeline from a custom webhook trigger will not integrate the triggered pipeline within the original pipeline. The triggered pipeline will operate independently with its stages and steps.

## Pipeline notificationsDirect link to heading(pipeline-notifications)

How do I make a pipeline report to Slack?

You can [configure Slack notifications](../../harness-ai/use-harness-platform/notifications-alerts-and-banners/notifications/send-notifications-using-slack.md) to trigger messages for different pipeline events.

When executing the pipeline do not check the box for notifying only me.

Can I include more data in a pipeline's Slack notifications?

Harness does not provide built-in support for adding additional details to Slack notifications; however, you can use a Shell Script or Run step with a script such as the following:

I use a Slack bot to send messages about test job results. What is the job URL variable?

In Harness, use the pipeline execution URL [expression](../../harness-ai/use-harness-platform/variables-and-expressions/harness-variables.md) `<+pipeline.execution.url>`.

Can a PagerDuty notification be sent when a connector is disconnected?

Harness connectors do not support notifications at this time.

## DelegatesDirect link to heading(delegates)

Can I force my pipeline to pick the right delegate for my environment?

You can configure [delegate selectors](../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md).

Can I force my pipeline to select a delegate based on a tag?

Why cannot I resume my pipeline after a delegate release?

Harness maintains a local cache of all connected delegates to execute tasks and optimize performance. The cache is refreshed every 3 minutes, which means that it may take up to 3 minutes for a new delegate to be eligible to execute a task once it is connected. This has been in production for a few years and has proven to be effective.

Go to [Troubleshoot pipeline executions](../../harness-ai/use-harness-platform/pipelines/troubleshoot-pipeline-executions.md) to resolve delegate resume failures, including the `minReadySeconds` grace period configuration.

How can I assign the same delegate replica to all steps in my pipeline?

While there is not a dedicated configuration option for this purpose, you can output the environment variable `$HOSTNAME` in a shell script and then configure the [delegate selectors](../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) of the subsequent steps to ingest that output.

For example, here is some truncated YAML for two steps, one that outputs the `$HOSTNAME` and another that ingest that output for the delegate selector.

Do secrets pulled by a delegate ever flow back to the Harness platform?

The secrets pulled by a delegate during pipeline execution do not make their way back to the Harness platform.

Delegates connect to various [secret managers](../../harness-ai/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md) as the pipeline progresses, but the secret information itself is not sent to Harness. This ensures that production secrets remain secure and are not exposed within the Harness platform.

What is the difference between a GitOps agent and Harness Delegates?

A GitOps agent creates a worker specifically for GitOps tasks, while the delegate is used to connect to other third-party apps for deployments.

Can both the GitOps agent and Harness Delegate be run simultaneously?

The GitOps agent operates independently of the delegate, so there is no conflict between running both simultaneously.

## VariablesDirect link to heading(variables)

How do I make environment variables available to all steps?

In Harness CI, stage variables are environment variables that are inherently available to all steps in the stage. You can also set pipeline variables.

In Harness CD, you can use stage variables or pipeline variables to make variables available throughout the pipeline.

Can I use a shell script to print all custom defined pipeline variables?

Yes. You can do this in a Run step or a Shell Script step. For example, you could install JQ and run the following script:

Why can I not view the contents of a shell script in a step template in my pipeline?

If you are using a step template, you must go to the template itself and view the template YAML to view the shell script contents.

How do I obtain the stage execution ID to use in a template?

You can utilize the expression `<+pipeline.stages.STAGE_ID.executionId>` to retrieve the execution ID of a specific stage in the pipeline. Replace `STAGE_ID` with the identifier of the stage you wish to reference.

Is it possible to set a notification for a failed status check?

Currently there is no support for notifications when a status check fails.

Why did updating the app ID in NextGen to the new Microsoft Entra ID app cause a conflict with FirstGen mapping in SAML authentication, despite them being considered separate instances?

When creating a new SAML app integration in NextGen, it automatically inherits the settings from the existing FirstGen app integration. Consequently, any modifications made to the SAML app integration in NextGen will also impact the integration in FirstGen.

This occurs because the SAML app integration settings are stored at the account level, affecting all instances associated with that account. To prevent conflicts between the SAML app integrations in FirstGen and NextGen, ensure that the email addresses used in both instances match.

How can I create a delegate with Terraform?

The `main.tf` sample file includes a delegate token option, facilitating automatic delegate registration at the token's scope upon installation. For instance, a project token automatically registers the delegate at the project scope. To locate the listed delegate, navigate to the project where the token was generated.

What are there discrepancies between the user list, access control, and dashboard?

Harness includes user login data in audit history, but it is not structured for analytics purposes. Creating a custom view for this data is not currently supported.

How to import multiple template versions with terraform provider?

As of today only one template can be imported at a time. For every version of the template, a new resource is maintained. This applies to all entities regardless of version. Terraform \(TF\) helps manage these resources/entities, with each version of the template being treated as a separate entity.

How can I copy an input set from one pipeline to another if there is no export option available when selecting the input set I want to copy?

Harness does not support built-in functionality for this use case. However, you can manually copy the content from the Inputset YAML and create a new Inputset YAML in the desired project or pipeline, making sure to update the metadata accordingly.

What does this expression do \`\`\`<\+secrets.getValue\(""\)>\`\`\`syntax in a pipeline?

You can retrieve a secret value, such as `GitHub_PAT`, using the `<+secrets.getValue("")>` syntax in a pipeline. If the secret is at the project level, use `<+secrets.getValue("GitHub_PAT")>`. For an organization-level secret, use `<+secrets.getValue("org.GitHub_PAT")>`, and for an account-level secret, use `<+secrets.getValue("account.GitHub_PAT")>`.

Can a trigger be created from a specific directory within a Git repository?

Trigger cannot be created from a specific directory however you can create a trigger for a repository and then use a condition in your trigger such as starts with or Changed Files option to achieve your usecase.

How can you create and utilize variables and input variables within a pipeline?

Currently, creating a variable at any level based on an input at the pipeline level is not supported.

However, you can pass the value from a pipeline-level input to a stage or step-level variable.

Is there a method to create a single pipeline for deployment that can be used across multiple repositories and services, all managed through code? If so, could you provide details on how to set this up effectively?

Yes, you can create a reusable pipeline template that can be used for multiple repos and services. This can be achieved by creating a pipeline template in Harness and then referencing it in your code.

You can then use this template to deploy your services across multiple environments. Go to [Create a pipeline template](../../docs/platform/templates/create-pipeline-template/index.md) and [Configure Git Experience for Harness entities](../../docs/platform/git-experience/configure-git-experience-for-harness-entities/index.md) to create and manage pipeline templates across repositories.

Could you please let me know the maximum number of account variables that can be created per account?

Harness does not have any limits on the number of variables that can be created per account.

After the deployment is completed, I want to automatically send an email that includes details about all the Jira tickets involved in the build. How can I accomplish this?

Harness provides pipeline notifications to alert users about approvals and other events. Go to [Pipeline Notifications Documentation](../../docs/continuous-delivery/x-platform-cd-features/cd-steps/notify-users-of-pipeline-events/index.md) to configure notifications.

How can I access variables defined within a service, infrastructure, environment, or scope?

To access variables in the Service, Infrastructure and Environment, you can use Harness built-in variables. Go to to view available expressions. You can get environment and Infrastructure expressions in a similar way in your pipeline.

Could you please explain how delegate selection is handled in both Service and Infrastructure steps?

The service will use the connector delegate selector during the artifact fetch task. The connector will employ a delegate or delegate selector as specified, and the same delegate will be used if no delegate selector is defined at the step, stage, or pipeline level.

Why does the pipeline name \(or other fields\) appear differently in Pipeline Studio compared to the Pipeline Listing Page?

The difference in pipeline names and other fields between the Pipeline Studio and the Pipeline Listing Page occurs because these interfaces pull data from different sources:
1. **Pipeline Studio**: This interface displays information directly from the YAML file in your Git repository, showing the values as they currently exist in the branch you are working on.
2. **Pipeline Listing Page**: This interface retrieves information from the Harness Database \(DB\), reflecting the last updates made via the Harness UI or API.

Discrepancies arise when the YAML file in any Git branch has different values compared to what's stored in the Harness DB. For example, if the pipeline name in the Git YAML file does not match the name stored in the Harness DB, you’ll see different names in the two interfaces.

When you make updates to the pipeline via the Harness UI, these changes are saved both to the Harness DB and to the YAML file in the selected Git branch. However, other branches in your repository may still carry outdated YAML files with old values.

To maintain consistency across all branches and interfaces, ensure that any manual changes to the YAML in Git are synchronized with updates made in the Harness UI. It’s also a good practice to regularly update all relevant branches to keep them aligned with the Harness DB.

| [Previous FAQs: New navigation](../../harness-ai/knowledge-base-and-faqs/new-navigation-faqs.md) | [Next Reference Architecture](../../harness-ai/reference-architecture/reference-architecture.md) |

Last updated 5 days ago

Was this helpful?
```
{
executions(filters:[{startTime:{operator:AFTER, value:1643285847000}},{endTime:{operator:BEFORE,value:1656332247000}}], limit:30) {
pageInfo {
limit
offset
total
}
nodes {
startedAt
endedAt
tags {
name
value
}
id
application {
id
name
}
status
cause {
... on ExecutedByUser {
user {
email
}
}
... on ExecutedByTrigger {
trigger {
id
name
}
}
}
... on PipelineExecution {
pipeline {
id
name
}
memberExecutions{
nodes{
... on WorkflowExecution{
workflow{
id
name
}
id
artifacts {
buildNo
artifactSource {
name
}
}
outcomes{
nodes{
... on DeploymentOutcome{
service{
id
name
}
environment{
id
name
}
}
}
}
}
}
}
}
... on WorkflowExecution {
workflow {
id
name
}
id
artifacts {
buildNo
artifactSource {
name
}
}
outcomes{
nodes{
... on DeploymentOutcome{
service{
id
name
}
environment{
id
name
}
}
}
}
}
}
}
}
```
```bash
curl -X POST -H 'content-type: application/json' \
--url 'https://app.harness.io/gateway/pipeline/api/webhook/custom/v2?accountIdentifier=&orgIdentifier=default&projectIdentifier=CD_Docs&pipelineIdentifier=Triggers&triggerIdentifier=Custom' \
-d '{"sample_key": "sample_value"}'
```
```
<+pipeline.stages.ID_OF_CHILD_PIPELINE_STAGE_IN_PARENT_PIPELINE.pipeline.stages.ID_OF_STAGE_IN_CHILD_PIPELINE.spec.artifacts.primary.tag>
```
```
<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.status>
<+pipeline.stages.STAGE_ID.status>
<+execution.steps.STEP_ID.status>
```
```bash
curl -X POST -H 'Content-type: application/json' --data '{
"text": "Slack notifications - Harness",
"attachments": [
{
"fallback": "Notification from Harness",
"color": "#3AA3E3",
"fields": [
{
"title": "Pipeline Name",
"value": "<+pipeline.name>",
"short": true
},
{
"title": "Triggered by",
"value": "<+pipeline.triggeredBy.email>",
"short": true
},
{
"title": "Environment",
"value": "<+pipeline.stages.deploynginx.spec.env.name>",
"short": true
},
{
"title": "Service",
"value": "<+pipeline.stages.deploynginx.spec.service.name>",
"short": true
}
]
}
]
}' https://hooks.slack.com/services/<your information>
```
```