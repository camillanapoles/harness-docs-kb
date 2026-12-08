---
title: "No sendGitStatus configuration in stage"
path: /harness-ai/use-harness-platform/triggers/triggering-pipelines.md
depth: 3
in_degree: 16
out_degree: 13
images_b64: 0
---
# No sendGitStatus configuration in stage
stages:
 - stage:
identifier: Build
type: CI
spec:
# ... stage configuration
```
```
stages:
 - stage:
identifier: Build
type: CI
spec:
# ... stage configuration
advanced:
sendGitStatus:
enabled: true
name: "Quality Gate"
```
```
stages:
 - stage:
identifier: Build
type: CI
spec:
# ... stage configuration
advanced:
sendGitStatus:
enabled: false
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create Git webhook triggers to start CI and CD pipelines from Git provider events. Configure triggers for GitHub, GitLab, Bitbucket, Azure, and Harness Code events, including pull requests, merge requests, pushes, tags, and comments.

Use trigger conditions to filter Git webhook payloads by branches, changed files, headers, pull requests, and artifact tags. This runs the correct pipeline for each repository event.

This topic demonstrates how to create a GitHub webhook trigger with payload conditions. **Conditions** are optional. You can create simple triggers for Pull Request activity in a repository. Go to the [Webhook triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md) to configure trigger settings. Go to the [Harness Git Experience overview](../../../harness-ai/use-harness-platform/git-experience/git-experience-overview.md) to use Harness Git Experience.

Currently, Harness supports Git-based triggers for the most common Git providers. You can use a [Custom Trigger](../../../harness-ai/use-harness-platform/triggers/trigger-deployments-using-custom-triggers.md) for other repo providers.

With [Harness RBAC](../../../harness-ai/use-harness-platform/platform-access-control.md), you can control who can create and use triggers *within Harness*, but you must use your Git provider's RBAC to control who can initiate the Git events that start your Harness Git event triggers.

Harness variable expressions are not supported in triggers for pipeline or stage variables.

Video summary

Here's a two minute video showing you how to create and run a Trigger in response to Git events.

### Add a trigger to a pipelineDirect link to heading(add-a-trigger-to-a-pipeline)

These steps assume you're familiar with [creating CD pipelines](../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-cd-quickstart.md) or [creating CI pipelines](../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md). Your pipeline must have a for the trigger to listen on.
1. Go to your pipeline in Harness.
2. Select **Triggers** in the Pipeline Studio header.
3. Select **New Trigger**.
4. Choose the trigger type for your SCM provider. For unsupported Git providers, you can [create a Custom trigger](../../../harness-ai/use-harness-platform/triggers/trigger-deployments-using-custom-triggers.md).

#### Configure the triggerDirect link to heading(configure-the-trigger)

All triggers in a Harness account have the same URL: `https://app.harness.io/gateway/ng/api/webhook?accountIdentifier=ACCOUNT_ID`. This means that you must set up your trigger conditions carefully to ensure that triggers start pipelines for relevant events only.
1. On the trigger's **Configuration** tab, enter a **Name** and **Description**.
2. **Payload Type** is automatically populated based on the selected SCM provider.
3. For **Connector**, select a [code repo connector](../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md) for your SCM provider.
  - A connector is required for all Git trigger types except **Custom** and **Harness Code**. In the connector's **Credentials** settings, make sure API access is enabled and that the token has the .
  - For **Custom** triggers, you must set up the external tool to send payloads to the trigger URL. Check your tool's documentation for instructions on sending payloads.
4. For **Event**, select a , and, if required, select one or more **Actions**.
5. Configure additional settings, such as **Auto-abort Previous Execution**, **Configure Secret**, and **Polling Frequency**, according to your desired trigger configuration.

For details on trigger settings, go to the [Triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md).

**Webhook registration when you save a trigger**

When you save a trigger for the first time, Harness registers a webhook if it does not already exist in the repository and configures it with the selected trigger secret if configured.

For subsequent trigger registrations for the same repo, if a webhook with the same URL already exists and the webhook in git includes all the required events, Harness reuses the existing webhook without modifying it or updating its secret.

If any required event is missing, Harness deletes the existing webhook on git and creates a new webhook with all the required events. The secret is set on the new webhook when a secret is configured.

**Code repo connector permissions for webhook triggers**

Git event webhook triggers require specific permissions in the connector:
- The user account you use to create the token must have the permission to configure repo webhooks in your Git provider.
- The personal access token used for must have the appropriate permissions scopes depending on the Git provider.

For example, for GitHub, you must be a repo admin and the GitHub personal access token used in the must have all `repo`, `user`, and `admin:repo_hook` scopes.



GitHub personal access token scopes.

For information about other provider's token scopes, go to:
- [GitLab - Personal access token scopes](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.md#personal-access-token-scopes)
- [Bitbucket Cloud - Repository access token permissions](https://support.atlassian.com/bitbucket-cloud/docs/repository-access-token-permissions/)
- [AWS - Permissions for actions on triggers](https://docs.aws.amazon.com/codecommit/latest/userguide/auth-and-access-control-permissions-reference.md#aa-triggers)

#### Set trigger conditionsDirect link to heading(set-trigger-conditions)

**Conditions** specify additional trigger criteria beyond the **Event** and **Actions**. Conditions are optional, but they are necessary if you want to create specific, limited-scope triggers. Conditions can use Harness built-in expressions for accessing trigger settings, Git payload data, and headers.

Here are some examples of trigger conditions:
- Trigger a pipeline when a specific value is passed in the source payload.
- Trigger a pipeline when there's a change in a specific file or a pull request.
- Trigger a pipeline based on a specific artifact tag convention.
- Trigger a pipeline if the source or target branch in the Git event matches a specified pattern.
- Trigger a pipeline if there are file changes in specific directories in the Git repo \(This is useful when working with a mono-repository; it ensures that pipelines only run in response to certain changes, rather than every change\).

**CONDITIONS ARE CUMULATIVE**

Triggers are like complex filters in which the **Conditions** are `AND`-ed together. To execute a trigger, the event payload must match *all* trigger conditions.

For example, the configuration in the following image requires that the event match all conditions for **Source Branch**, **Target Branch**, **Changed Files**, **Header Conditions**, **Payload Conditions**, and **JEXL Condition** to activate the trigger.



If you want a trigger that uses `OR`, `NOT`, or other operators across the payload, define only a **JEXL Condition** and leave the other conditions empty \(unless you want to `AND` them to your JEXL condition\).

Some information about **Conditions** is provided in the following sections. For much more detail on **Conditions**, including **Operators**, go to the [Triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md).

Branches and Changed Files

You can configure triggers based on the source branches, target branches, and changed files involved in a Git event.

If you want to specify multiple paths, use the **Regex** operator. You can also use a Regex to specify all files in a parent folder, such as `ci/.*`. This is shown in the **Changed Files** row in the following screenshot.



Go to the [Triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md) to review **Attributes**, **Operators**, **Matching Values**, and **Conditions**.

Header Conditions

In **Header Conditions**, define attributes for Git webhook header data and corresponding values to match.

In the **Attribute** field, the header expression format is `<+trigger.header['key-name']>`, such as `<+trigger.header['X-GitHub-Event']>`.

Go to the [Triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md) to review **Attributes**, **Operators**, **Matching Values**, and **Header Conditions**.

Payload Conditions

CThese conditions are based on the values of the webhook's JSON payload. Harness treats the JSON payload as a data model and parses the payload and listens for events on a JSON payload key.

To reference payload values, you use `<+eventPayload.[path-to-key-name]`, for example `<+eventPayload.repository.full_name>`.

Go to the [Triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md) to review **Attributes**, **Operators**, **Matching Values**, and **Payload Conditions**.

JEXL Condition

You can reference payload data and headers using [JEXL expressions](https://commons.apache.org/proper/commons-jexl/reference/syntax.md). That includes all constants, methods, and operators in [JexlOperator](https://commons.apache.org/proper/commons-jexl/apidocs/org/apache/commons/jexl3/JexlOperator.md).

Be careful when you combine Harness variables and JEXL expressions:
- **Invalid expression format:** `<+pipeline.variables.MAGIC.toLowerCase()>`
 - This expression is ambiguous. It could be evaluated as a Harness variable \(return the value of variable `pipeline.variables.MAGIC.toLowerCase()`\) or as a JEXL operation \(return the lowercase of literal string `pipeline.variables.MAGIC`\).
- **Valid expression format:** `<+<+pipeline.variables.MAGIC>.toLowerCase()>`
 - First, this expression gets the value of the variable `pipeline.variables.MAGIC`, and then it returns the value converted to all lowercase.

Here are some examples of valid combined JEXL and Harness expressions:
- `<+trigger.payload.pull_request.diff_url>.contains("triggerNgDemo")`
- `<+trigger.payload.pull_request.diff_url>.contains("triggerNgDemo") || <+trigger.payload.repository.owner.name> == "wings-software"`
- `<+trigger.payload.pull_request.diff_url>.contains("triggerNgDemo") && (<+trigger.payload.repository.owner.name> == "wings-software" || <+trigger.payload.repository.owner.name> == "harness")`

Go to the [Triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md) to review **Attributes**, **Operators**, **Matching Values**, and **JEXL Conditions**.

#### Set pipeline inputDirect link to heading(set-pipeline-input)

Pipelines often have [runtime inputs](../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-inputs.md), such as codebase branch names or artifact versions and tags.

When configuring pipeline inputs for a trigger, you can use either an **input set** or provide **runtime values** directly, but not both at the same time. If you select an input set, any fields not covered by the input set use their default values. To override specific values from an input set while keeping the rest, use the [override YAML approach](../../../harness-ai/use-harness-platform/triggers/customize_trigger_input_configuration_using_override_yaml.md) in the trigger configuration.
1. Provide values for the inputs or use [input sets](../../../harness-ai/use-harness-platform/pipelines/input-sets.md).
  Any time you change the settings that require runtime input in the pipeline, you must also update the pipeline inputs in the trigger. If the trigger doesn't have a value for a runtime input, then the pipeline can fail due to the missing value.
2. Select **Create Trigger** to save your trigger.

The trigger is added to the triggers page. The last step in trigger set up is .

#### Load pipeline and input sets from Git tags \(Optional\)Direct link to heading(load-pipeline-and-input-sets-from-git-tags-optional)

This feature requires delegate version **26.04.89002** or later and supports all Git providers including GitHub, GitLab, and Bitbucket.

When your pipeline and input sets are stored in Git, you can configure the trigger to load them from specific Git tags instead of branches. This is especially useful for tag-based release workflows where you want to execute versioned configurations.

You can add the `pipelineBranchName` and `inputSetBranchName` properties to your trigger YAML to specify Git tags:
- `pipelineBranchName` - Specifies the branch or tag from which to load the pipeline YAML
- `inputSetBranchName` - Specifies the branch or tag from which to load input sets

To reference a Git tag, use the `$tag:` format \(for example, `$tag:v1.0.0` or `<+"$tag:"+<+trigger.tag>>`\).

**Example use case:** When a new tag \(for example, `v1.0.0`\) is pushed to your repository, you can configure the trigger to load both the pipeline YAML and input sets from that same tag, ensuring that your pipeline executions use versioned configurations that match your Git tags.

For detailed information and examples, go to:
#### Register the webhook in the Git providerDirect link to heading(register-the-webhook-in-the-git-provider)

For all Git providers supported by Harness, non-custom webhooks are automatically created in the repo. For details about automatically-registered Git events, go to the [Triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md).

However, if or you created a custom webhook, you must manually copy the webhook URL and add it to your repo webhooks.
1. Go to your pipeline in Harness and select **Triggers**.
2. Select your custom webhook.
3. Select the link icon to copy the webhook URL.
  
4. Log in to your repo in your SCM provider and navigate to the repo's webhook settings.
5. Create a new webhook and paste the webhook URL you copied from Harness.
6. Make sure that the content type for outbound requests is **Application/json**.
7. Make sure that **Enable verification** is enabled.
8. Select the events that you would like to trigger this webhook. The following example selected **Just the push event**, which means that this webhook is only triggered if there is a push event.
9. Select **Update webhook**.
  

Go to the [Triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md) to review manual webhook registration.

In general, ensure that multiple webhooks are not registered for the same event type for the same repo. This can trigger multiple builds or deployments for a single occurrence of an event.

For GitLab repos, ensure that no more than 20 webhooks are registered for a single GitLab repo to prevent multiple pipeline executions. Otherwise, Harness registers a webhook each time a GitLab trigger is updated or created with that repository, and it can result in redundant pipeline executions.

#### Test the triggerDirect link to heading(test-the-trigger)

To test the trigger, make \(and push\) a change in your repo. If you created a Pull Request \(or similar\) trigger, you'll also need to create a Pull Request.

In your Git repo, you can see that the request and response were successful.



Note that if you specified the payload data must match your conditions to activate the trigger.

In Harness, view the **Pipeline execution**. In Harness CI, click **Builds** \(1\). You can see the source branch \(2\), target branch \(3\), and the pull request comment and number \(4\).





Select the pull request number to go to your repo at the pull request event.

On the list of triggers for a pipeline, you can see when each trigger was last activated.



**Activation** means the trigger was able to *request* pipeline execution; it doesn't mean that the webhook didn't work.

**Failed** usually means the pipeline has a configuration issue that prevented the trigger from initiating a pipeline.

### Trigger type expressionDirect link to heading(trigger-type-expression)

You can use the Harness expression `<+pipeline.triggerType>` to get information about how a pipeline was executed or to create conditional execution conditions that react to specific trigger types.

#### Echo the trigger typeDirect link to heading(echo-the-trigger-type)

To echo the expression in step logs, use a command like:

If the pipeline was run manually, the `<+pipeline.triggerType>` expression resolves to `MANUAL`. If the pipeline was run by a webhook trigger, the expression resolves to `WEBHOOK`. For example:

#### Null comparisonsDirect link to heading(null-comparisons)

You can create JEXL comparisons with trigger expressions.

For example, here's an example that uses the `?` ternary operator in a JEXL expression. This ternary operator takes three operands: a Boolean expression and two values or expressions that are evaluated based on the Boolean expression.

The ternary operator is also known as the conditional operator because it evaluates a Boolean expression and returns one of two possible values, depending on whether the expression is true or false.

In the following example, the `<+pipeline.triggerType>` expression is used to determine how the pipeline run started. Then, if the expression evaluates to `WEBHOOK` \(`true`\), Harness resolves the expression `<+trigger.commitSha>` to print the commit SHA that initiated the trigger. If the `triggerType` expression isn't `WEBHOOK` \(`false`\), Harness resolves the expression `<+pipeline.executionId` to print the pipeline execution identifier instead.

Similarly, you can create logic for the `MANUAL` trigger type value:

YAML example: Pipeline with trigger expressions comparisons

This pipeline demonstrates usage of JEXL comparisons with trigger type expressions.

### GitHub merge queue triggersDirect link to heading(github-merge-queue-triggers)

[GitHub's merge queue feature](https://github.blog/2023-07-12-github-merge-queue-is-generally-available/) is compatible with Harness webhook triggers. Use the following settings to configure a merge queue trigger:
- Trigger type: GitHub webhook
- : GitHub.
- : Your Harness GitHub connector.
- : Push.
- : Configure conditions that detect branches with the GitHub temporary merge queue branch name prefix \(`gh-readonly-queue`\) and a non-empty commit SHA for that branch. The `<+trigger.payload.head_commit>` gets the commit SHA from the webhook payload for the temporary merge queue branch push event.
 - : **Branch Name** **Starts With** `gh-readonly-queue`.
 - : `<+trigger.payload.head_commit>` **Not Equals** `null`.

Here is a YAML example of a webhook trigger configured for the GitHub merge queue:

**NOTE**

For UI to render the branch name at the top of the pipeline executions, we must configure codebase in the pipeline. The codebase is responsible for rendering the branch name, PR message and PR link on the UI. In the UI, the PR link, PR message and branch are displayed for Harness Builds\(CI\) and it is not applicable for other modules.



### ExecutionsDirect link to heading(executions)

Currently this feature is behind the Feature Flag `PIPE_FILTER_EXECUTIONS_BY_GIT_EVENTS`. Contact [Harness Support](mailto:support@harness.io) to enable this feature.

The **My Executions** filter on the listing page displays both manual executions and those triggered automatically by Git events \(PRs, Push, Issue Comments\) i.e execution executed by their Git events as well as manually execution pipeline execution will appear in the My Execution list.

#### Pre-RequisiteDirect link to heading(pre-requisite)

In order to list the execution triggered by Git events\(such as push, pull request, Issue comment, etc\), user must be link their Git Provider Account in the User Profile Page.



In this example, we are configuring it for Github, similarly it can be done for Gitlab and BitBucket.
1. Select **Github** and click on the **Connect** button.
  
2. When you click on Github it will take you to **Sign In** page of Github.
  
3. Sign in to your Github account and authorize **Harness.io**. Once done you will see **Oauth Configured successfully** in the profile page along with your Github account username under **Access token for Git Providers**
  

Once done, when pipeline gets triggered via Git event, you will see the executions listed under **My Execution** in the Execution Page.

This feature is supported for Github, Gitlab and Bitbucket.

### Troubleshoot Git event triggersDirect link to heading(troubleshoot-git-event-triggers)

#### Pipelines don't start after trigger eventsDirect link to heading(pipelines-dont-start-after-trigger-events)

If a pipeline doesn't start in response to an incoming event, do the following:
- Check the execution history \(select **Execution History** in the top right of the Pipeline Studio\).
- Verify that the runtime inputs are correct.
- Check the payloads sent from the Git provider and compare the relevant fields with your trigger conditions. For example, in GitHub you can view the full payload of each event sent from a specific webhook.
- If you are using a self-hosted Git server, check to be sure your server can make HTTPS requests to the Harness Git webhooks URL `https://app.harness.io/gateway/ng/api/webhook`.

#### Common causes of Webhook registration failureDirect link to heading(common-causes-of-webhook-registration-failure)

 is immediate but the **Triggers** page in Harness doesn't refresh immediately. First, refresh the page to see if the webhook registered successfully.

If you see **Webhook registration failed**, here are the common causes:
- The specified repository doesn't exist. Check the repository name in the trigger settings or the code repo connector.
- The token in the code repo connector doesn't have the required permissions. Make sure the token has the . If you use SAML SSO in your Git provider, make sure the token is authorized for SAML SSO.
- The connector doesn't have API access. Check the connector configuration to confirm that the **Enable API access** option is selected. Use the same token you used for the connector's credentials for API access authentication.

After addressing one or more of the above issues, edit the trigger in Harness, select **Continue** to navigate through the settings, and then select **Update Trigger** to reattempt webhook registration. Then, refresh the **Triggers** page again to verify that the webhook was registered.

If registration fails and none of the above conditions apply, try .

#### Pipeline fails with "couldn't find remote ref" when triggered from a Bitbucket forked repo PRDirect link to heading(pipeline-fails-with-couldnt-find-remote-ref-when-triggered-from-a-bitbucket-forked-repo-pr)

Currently, CI pipeline webhook triggers don't support PRs that are attempting to merge changes from a Bitbucket forked repo into the original, base repo. This applies only to Bitbucket repos when attempting to merge a fork back into the base repo and the base repo is set as the pipeline's codebase. Although the trigger initiates, the pipeline fails with `couldn't find remote ref`. This issue occurs due to the Bitbucket PR reference URL format.

#### Pipeline with a PR Event Trigger and an On Push Trigger fires the pipeline execution twiceDirect link to heading(pipeline-with-a-pr-event-trigger-and-an-on-push-trigger-fires-the-pipeline-execution-twice)

You can configure multiple triggers for the same pipeline. By scoping the action events, you can ensure that the pipeline only runs for a particular trigger scenario. The Push trigger and PR trigger can overlap because they listen on similar events. Below are the required events for the PR to ensure there is no overlap with the Push trigger.

**Pull Request Actions**
- Edit
- Open
- ReOpen
- Label
- Unlabel
- Ready for Review

Leave out by the `synchronize` and `close` events from the event selection. These events cause both triggers to execute the pipeline.

#### OAuth misconfiguration caused trigger creation failureDirect link to heading(oauth-misconfiguration-caused-trigger-creation-failure)

When connecting to Git, if your organization has enabled OAuth App access restrictions, then you might receive an error like `Although you appear to have the correct authorization credentials, <your-org> organization has enabled OAuth App access restrictions, meaning that data access to third-parties is limited`.

If you receive this error, it likely means you have not integrated [OAuth with Git Experience](../../../harness-ai/use-harness-platform/git-experience/oauth-integration.md) in Harness. Go to [Harness Git Experience Overview](../../../harness-ai/use-harness-platform/git-experience/git-experience-overview.md) to review the OAuth integration requirements.

### Skipping CI/CD pipeline buildsDirect link to heading(skipping-cicd-pipeline-builds)

You can skip CI/CD pipeline builds based on specified keywords within commit messages. It ensures that builds are triggered only when necessary, enhancing efficiency in development workflows.

#### UsageDirect link to heading(usage)

To skip a build, include one of the following keywords in the commit message:
- \[skip ci\]
- \[ci skip\]
- \[skip pipeline\]
- \[pipeline skip\]
- \[no\_ci\]

#### Text PositionDirect link to heading(text-position)

The keywords must appear anywhere within the commit message, even if surrounded by other text. For example, **This is a \[ci skip\] commit**.

#### Supported PlatformsDirect link to heading(supported-platforms)

This functionality is applicable across various version control platforms, including:
- GitHub
- GitLab
- Bitbucket

#### EventsDirect link to heading(events)

The skipping mechanism operates for both **push** and **pull request** events in Git repositories.

### Send stage execution status to Git on Pull RequestsDirect link to heading(send-stage-execution-status-to-git-on-pull-requests)

Currently, this feature is behind the feature flag `PIPE_ENABLE_SEND_STATUS_TO_GIT`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

The **Send status to Git** option allows you to control how your CI pipeline reports build status to Git providers \(GitHub, GitLab, Bitbucket\) for Pull Request builds. You can find this option in your pipeline at **Pipeline > CI Stage > Advanced Tab > Send status to Git**.

With this feature, you can:
- Control which stages appear as status checks on Pull Requests.
- Use custom, business-friendly names for status checks instead of technical stage names.
- Selectively configure which stages affect PR merge requirements.

#### How Status Updates WorkDirect link to heading(how-status-updates-work)

When a Git Pull Request event triggers a pipeline, status updates can be sent by either CI or the Harness Pipeline service, depending on your configuration.

Configuration

PR Builds

Branch/Manual/Tag Builds

Status Check Name Format

Who Sends Status

**Not Configured**

Works

`PipelineIdentifier - StageName`

CI

**Enabled \(Custom Name\)**

`PipelineIdentifier - CustomName`

Harness \(PR\) / CI \(others\)

**Disabled**

No status sent

N/A

No one

Custom status check names only apply to PR-triggered builds. For branch, manual, or tag builds, the default `PipelineIdentifier - StageName` format is used.

#### Preventing Duplicate Status ChecksDirect link to heading(preventing-duplicate-status-checks)

When **Send status to Git** is configured with a custom name, Harness Pipeline service sends the status update for PR builds. To prevent duplicate status checks appearing on your PR, CI automatically skips sending its own status update when it detects that custom status reporting is enabled.

**Without this behavior \(previous\):**
- Both CI and Harness would send status updates for PR builds.
- PRs showed duplicate status checks for the same stage \(for example, both `MyApp_CI - Build` from CI and `MyApp_CI - Quality Gate` from Harness\).

**With this behavior \(current\):**
- CI detects the custom configuration and skips sending status for PR builds.
- Only Harness sends the status update with your custom name.
- PRs show a single, clean status check.

#### Configuration ExamplesDirect link to heading(configuration-examples)

**Default Behavior \(No Configuration\)**

When `sendGitStatus` is not configured in your stage YAML, CI automatically sends status updates for all build types.

**Result for all build types:**
- CI sends status updates.
- Status check appears as `PipelineIdentifier - StageName` \(for example, `MyApp_CI - Build`, where `MyApp_CI` is the pipeline identifier and `Build` is the stage name\).
- Status transitions from `Pending` to `Success` or `Failure`.

**Custom Status Names \(Enabled\)**

When `sendGitStatus` is enabled with a custom name, Harness sends status updates for PR builds while CI handles other build types.

**Result for PR builds:**
- Harness sends status updates.
- CI skips sending status \(no duplicates\).
- Status check appears as `PipelineIdentifier - CustomName` \(for example, `MyApp_CI - Quality Gate`\).

**Result for branch/manual/tag builds:**
- CI sends status updates \(custom config is ignored\).
- Status check appears as `PipelineIdentifier - StageName`.

**Disable Status Updates**

When `sendGitStatus` is explicitly disabled, no status updates are sent for that stage.
- No status updates are sent.
- The stage does not appear as a status check on the PR.
- Use this when a stage should not affect PR merge decisions.

#### PrerequisitesDirect link to heading(prerequisites)

To use custom status check names, ensure the following requirements are met:

Requirement

Details

**Feature Flag**

`PIPE_ENABLE_SEND_STATUS_TO_GIT` must be enabled in your account. Contact [Harness Support](mailto:support@harness.io) to enable it.

**Build Trigger**

The build must be triggered by a Pull Request event.

**Git Connector Permissions**

Your Git connector must have write permissions for status checks.

**YAML Configuration**

`sendGitStatus` must be present in the stage YAML with `enabled: true`.

#### Key Capabilities and CustomizationDirect link to heading(key-capabilities-and-customization)

With this feature, you gain the following capabilities:
- **Stage-Level Control:** Option to enable or disable **Send status to Git** for each pipeline stage.
- **Customizable Status Check Names:** Set custom names for the status checks associated with pipeline stages using fixed values or Harness expressions like `<+pipeline.variables.varStage>`. This allows for dynamic and descriptive status names.
 - If the expression cannot be resolved or evaluated, the stage identifier is used as the status check name.



Expression Nomenclature for status check git
- **Visibility on Pull Request:** Receiving status updates as checks directly on the Git Pull Request makes it easier for developers to identify the execution status of each stage in the pipeline without having to navigate to the pipeline run on Harness.
- **Status Updates for Skipped Stages:** If a stage is skipped during a pipeline run, it is represented with a **Success** status in the Git PR.



The order in which status checks are displayed on the Git PR does not necessarily follow the execution order of Harness Pipeline stages. Instead, they are displayed in alphabetical order.

#### Enabling Send Status to GitDirect link to heading(enabling-send-status-to-git)

To configure Git status checks for your pipeline stages:
1. Navigate to your pipeline and select the stage.
2. Go to the **Advanced** tab.
3. Find the **Send status to Git** option and enable it.
4. Enter the desired name or Harness expression for the status check.

| [Previous Trigger pipelines on new Helm chart](../../../harness-ai/use-harness-platform/triggers/trigger-pipelines-on-new-helm-chart.md) | [Next Tutorial - Pipeline Triggers](../../../harness-ai/use-harness-platform/triggers/tutorial-cd-trigger.md) |

Last updated 5 days ago

Was this helpful?
```bash
echo "pipeline.triggerType: " <+pipeline.triggerType>
```
```
pipeline.triggerType: WEBHOOK
```
```bash
echo <+<+pipeline.triggerType> == "WEBHOOK" ? <+trigger.commitSha>:<+pipeline.executionId>>
```
```bash
echo <+<+pipeline.triggerType> == "MANUAL" ? <+pipeline.executionId>:<+trigger.commitSha>>
```
```bash
pipeline:
name: Trigger
identifier: Trigger
projectIdentifier: CD_Docs
orgIdentifier: default
tags: {}
stages:
  - stage:
name: Custom
identifier: Custom
description: ""
type: Custom
spec:
execution:
steps:
       - step:
type: ShellScript
name: Echo
identifier: Echo
spec:
shell: Bash
onDelegate: true
source:
type: Inline
spec:
script: |-
echo "pipeline.triggerType: " <+pipeline.triggerType>
echo "pipeline.executionId: " <+pipeline.executionId>
echo "trigger.commitSha: " <+trigger.commitSha>
environmentVariables: []
outputVariables: []
timeout: 10m
       - step:
type: ShellScript
name: Triggered by WEBHOOK
identifier: Comparison_2
spec:
shell: Bash
onDelegate: true
source:
type: Inline
spec:
script: echo <+<+pipeline.triggerType> == "WEBHOOK" ? <+trigger.commitSha>:<+pipeline.executionId>>
environmentVariables: []
outputVariables: []
timeout: 10m
       - step:
type: ShellScript
name: Triggered by MANUAL
identifier: Comparison
spec:
shell: Bash
onDelegate: true
source:
type: Inline
spec:
script: echo <+<+pipeline.triggerType> == "MANUAL" ? <+pipeline.executionId>:<+trigger.commitSha>>
environmentVariables: []
outputVariables: []
timeout: 10m
tags: {}
```
```
trigger:
name: merge queue trigger
identifier: merge_queue_trigger
enabled: true
stagesToExecute: []
description: ""
tags: {}
encryptedWebhookSecretIdentifier: ""
orgIdentifier: default
projectIdentifier: YOUR_HARNESS_PROJECT
pipelineIdentifier: YOUR_PIPELINE_TO_TRIGGER
source:
type: Webhook
spec:
type: Github
spec:
type: Push
spec:
connectorRef: YOUR_GITHUB_CONNECTOR
autoAbortPreviousExecutions: false
payloadConditions:
      - key: targetBranch
operator: StartsWith
value: gh-readonly-queue
      - key: <+trigger.payload.head_commit>
operator: NotEquals
value: "null"
headerConditions: []
repoName: YOUR_GITHUB_REPO
actions: []
inputYaml: |
pipeline:
identifier: YOUR_PIPELINE_TO_TRIGGER
properties:
ci:
codebase:
build:
type: branch
spec:
branch: <+trigger.branch>
```
```