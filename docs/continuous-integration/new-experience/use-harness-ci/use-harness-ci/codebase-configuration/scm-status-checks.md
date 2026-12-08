---
title: "status=\"<+execution.steps.STEP_ID.status>\""
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/scm-status-checks.md
depth: 5
in_degree: 6
out_degree: 12
images_b64: 0
---
# status="<+execution.steps.STEP_ID.status>"
# name="harness-ci/tests"

echo "Send Commit Status"

curl -i -u YOUR_GITHUB_ORGANIZATION:<+secrets.getValue("account.YOUR_GITHUB_TOKEN_SECRET_ID")> \

-X POST \

-d "{\"state\":\"$state\",\"target_url\":\"<+pipeline.execution.url>\",\"description\":\"$description\",\"context\":\"$name\"}"
```
```php
template:
name: Send GitHub Status
type: Step
projectIdentifier: YOUR_HARNESS_PROJECT_ID
orgIdentifier: YOUR_HARNESS_ORGANIZATION_ID
spec:
type: Run
spec:
connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
image: curlimages/curl:7.82.0
shell: Sh
command: |+
# status="<+execution.steps.STEP_ID.status>"
# name="harness-ci/tests"

if [[ "$status" == "SUCCEEDED" ]]; then
state="success"
description="$name scan passed for <+pipeline.properties.ci.codebase.repoName>"
elif [[ "$status" == "PENDING" ]]; then
state="pending"
description="$name scan pending for <+pipeline.properties.ci.codebase.repoName>"
else
state="failure"
description="$name scan failed for <+pipeline.properties.ci.codebase.repoName>"
fi

envVariables:
status: <+input>
name: <+input>
imagePullPolicy: IfNotPresent
when:
stageStatus: Success
condition: <+codebase.build.type>=="PR"
identifier: Send_Git_Status
versionLabel: 1.0.0
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If your pipelines use webhook triggers, you can get . However, you must configure your protection rules *in your SCM provider* if you want failed/running builds to block PR merges.

Failed pipelines don't inherently block PR merges. Harness can send pipeline statuses to your PRs, but you must configure branch protections and checks \(such as protection rules, CODEOWNERS, linting, and other checks or restrictions\) in your source control provider.

If you want to pull PR status check information into a Harness pipeline, such as to determine whether to run a specific step based on the outcome of a check, you can .

### SCM links in build detailsDirect link to heading(scm-links-in-build-details)

When [viewing builds](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md) in Harness, builds triggered by webhooks can include a link to the PR or commit that started the build.

### Pipeline links in PRsDirect link to heading(pipeline-links-in-prs)

When viewing a PR in your SCM provider, if a manual or webhook build ran from that PR, then you can follow the **Details** link from the PR's Git status to the build details page in Harness. This is supported for both manual and webhook PR builds, but it is not supported for all SCM providers.

To get status updates in your PRs, you must:
1. Your pipeline must have a Build stage. Build updates are only exported for Build stages.
2. Make sure you enable API access in your settings.
3. Run PR builds. Branch and tag builds don't send PR status updates. You can use webhook triggers to automatically run builds when PRs are created or updated.

**CUSTOM STATUS CHECK NAMES**

You can customize the status check names that appear on your PRs by configuring the **Send status to Git** option in your pipeline stages. This allows you to use business-friendly names \(like `Quality Gate` or `Security Scan`\) instead of technical stage names.

### Custom SCM status checksDirect link to heading(custom-scm-status-checks)

If you want to pull PR status check information into a Harness pipeline, you can use [Run steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to query your SCM provider's API and include custom SCM status checks in your CI pipelines.

#### Add a custom status checkDirect link to heading(add-a-custom-status-check)

These steps explain how to add a status check that uses the GitHub API. For information about leveraging another SCM provider's API, refer to that provider's API documentation.
1. You need a [CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md) where you'll add the **Run** step.
2. Create [GitHub Personal Access Token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) to use for authentication, and save the token as a [Harness text secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md).
3. Add a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to your **Build** \(`CI`\) stage.
4. Enter a **Name** for the step.
5. If required by your build infrastructure, provide the **Container Registry** and **Image**. For more information on how to set this up, please
  - **Container Registry** is a container registry connector, such as a Docker connector.
  - **Image** is the FQN or artifact name and tag of a Docker image that has cURL installed, such as `curlimages/curl:latest` for the [official cURL Docker Hub image](https://hub.docker.com/r/curlimages/curl).
  - To learn more about this setting and when it is required,
6. For **Shell**, select **Sh**.
7. In **Command**, enter a script that calls the GitHub API, for example:
  The above example calls the GitHub API and uses the GitHub token secret for authentication. It uses [expressions](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md) to pull information from the pipeline, such as the target repository name \(`<+pipeline.properties.ci.codebase.repoName`>\) and the pipeline build link \(`<+pipeline.execution.url>`\).
  If you use the above script, replace `YOUR_GITHUB_ORGANIZATION` with your GitHub organization name, and replace `YOUR_GITHUB_TOKEN_SECRET_ID` with the ID of the Harness text secret that contains your GitHub personal access token.
8. Configure additional settings as necessary for your script and build infrastructure. For example, you might want to set container resource limits, export output variables, or inject environment variables. For more information about **Run** step settings, go to [Use Run steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

The above script is a basic GitHub status check. You can modify the script to include more commands, get other information from the payload, or call a different SCM provider's API. For example, the following script takes different actions depending on the resulting status, and it includes environment variables and [conditional execution settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md):

#### Create reusable status check stepsDirect link to heading(create-reusable-status-check-steps)

If you want to include status checks in multiple pipelines, you might want to create reusable templates or plugins.

[Step templates](../../../../../harness-platform/new-experience/harness-platform-resources/templates-overview/v1-step-template.md) help you quickly reuse customized or complex steps in multiple pipelines. For example, here is a YAML example of a step template for a GitHub status check step:

You can package your status check script in a [custom plugin](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/custom-plugins.md) and then add it to your pipelines in a .

#### Container Registry and ImageDirect link to heading(container-registry-and-image)

The build environment must have the necessary binaries for the **SCM Status Checks**. Depending on the stage's build infrastructure, **SCM Status Checks** steps can use binaries that exist in the build environment, or use **Container Registry** and **Image** to pull an image, such as a public or private Docker image, that contains the required binaries.

### Troubleshoot status checksDirect link to heading(troubleshoot-status-checks)

Go to the [Harness CI Knowledge Base](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for common questions and issues related to codebases and SCM status checks, such as:
| [Previous CI codebase variables reference](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md) | [Next Set Up Build Infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure.md) |

Last updated 5 days ago

Was this helpful?
```bash
curl -i -X POST \

-H "Authorization: Bearer <+secrets.getValue('account.YOUR_GITHUB_TOKEN_SECRET_ID')>" \

-H "Accept: application/vnd.github.v3+json" \

https://api.github.com/repos/YOUR_GITHUB_ORGANIZATION/<+pipeline.properties.ci.codebase.repoName>/statuses/<+codebase.commitSha> \

-d '{"state":"pending","target_url":"<+pipeline.execution.url>","description":"Test is running","context":"harness-ci/tests"}'
```
```