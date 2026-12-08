---
title: "harness-managed-agents"
path: /harness-ai/new-experience/use-harness-ai/ai-agents/harness-managed-agents.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
## Available agentsDirect link to heading(available-agents)

Agent

What it does

Writes to your repository

Fixes SAST and secret findings from an STO scan and validates the fix.

Yes. Opens one pull request.

Finds the root cause of a failed CI run and fixes it in code.

Yes. Commits and pushes to a branch.

Writes unit tests to close coverage gaps.

Reviews a pull request and posts comments, an overview, and suggested reviewers. Coming soon.

No. Posts comments on the pull request.

Fixes vulnerable base images and package dependencies from a container scan.

Yes. Opens separate pull requests for base images and packages.

Checks a SQL change for zero-downtime safety and returns a pass or fail verdict.

No.

Removes a stale feature flag and keeps the chosen treatment.

Analyzes a failed Kubernetes or Helm deployment and writes a remediation report.

No. Recommends changes only.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
- .
- .
- .
- .
- .
- .

## Before you beginDirect link to heading(before-you-begin)
- **Worker Agents enabled**: Harness AI and Worker Agents must be enabled in your account. Go to [Harness Agents](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/harness-agents.md) for details.
- **Pipeline permissions**: **View**, **Create/Edit**, and **Execute** permissions for pipelines in your project.
- **Model Connector**: An Anthropic or OpenAI connector, or a .

## Find a Harness Managed Worker AgentDirect link to heading(find-a-harness-managed-worker-agent)
1. From the **Module Selector**, go to **AI** and select **Worker Agents**.
2. Select the **Marketplace** tab.
3. Filter by the **Harness Managed** category.
4. Select an agent to view its description, version, status, and YAML definition.

Go to to compare Harness Managed Worker Agents with Harness Certified and Community agents.

## Auto-RemediationDirect link to heading(auto-remediation)

Property

Value

**Agent identifier**

`remediationAgent`

**Author**

Harness

**Version**

1.0.2

The Auto-Remediation agent remediates SAST and secret findings from a selected STO scan, or from the latest succeeded scan on the same pipeline execution. It generates fixes with an LLM, validates the fix branch, and opens one pull request.

### Auto-Remediation use casesDirect link to heading(auto-remediation-use-cases)
- **Fix findings right after a scan**: Place the agent after a SAST or secret scan step and leave **Scan ID** and **Target Name** empty. The agent remediates the findings from that execution and opens a pull request, so developers review a proposed fix instead of a ticket.
- **Remediate on scan completion**: Run the agent from a scan-completion event so every completed scan on a target is remediated without a manual pipeline run.
- **Clear a backlog for a target**: Set **Target Name** and, optionally, **Target Variant** to remediate the findings of a specific application or branch variant on demand.
- **Remediate one scan**: Set **Scan ID** to fix the findings of a scan that you are investigating, such as a release candidate scan.
- **Prioritize by risk**: Limit **Issue Types** and **Severities**, for example `SECRET` with `CRITICAL` and `HIGH`, to fix the highest risk findings first.
- **Prove the fix before review**: Set **Scan Validation Pipeline** and **Build Validation Pipeline** so the agent re-scans and builds the fix branch, and retries up to **Max Fix Attempts**, before it opens the pull request.

### Auto-Remediation prerequisitesDirect link to heading(auto-remediation-prerequisites)
- **STO scan**: A completed scan in Security Testing Orchestration \(STO\) that reports SAST or secret findings.
- **LLM connector**: A connector in the **AI** category. Required. The agent's sub-agents require an Anthropic \(Claude\) backend today.
- **SCM connector \(optional\)**: A GitHub, GitLab, Git, Bitbucket, or Azure Repos connector. Leave it unset to use Harness Code. A worker run does not inherit the connector from the remediation configuration. When a scan-completion event starts the pipeline, Harness fills this value from the remediation configuration.
- **Validation pipelines \(optional\)**: A scan pipeline that re-scans the fix branch and a build pipeline that builds it. Both must be in the same project as the agent pipeline.

### Add Auto-Remediation to a pipelineDirect link to heading(add-auto-remediation-to-a-pipeline)

Reference the agent from a step in your stage with `template.uses`, and pass the through `template.with`.

Replace the placeholder values with connectors and identifiers from your project.

**CHOOSE THE SCAN TO REMEDIATE**

Set **Scan ID** to remediate a specific scan. Set **Target Name** to look up a target in the pipeline project. If you leave **Scan ID** and **Target Name** empty, the agent uses the latest succeeded scan on the current pipeline execution, so place the step after the scan step.

### Auto-Remediation inputsDirect link to heading(auto-remediation-inputs)

Input

Required

Default

Description

**Scan ID** \(`scan_id`\)

Empty

An STO scan ID. The account, organization, and project are taken from the scan.

**Target Name** \(`target_name`\)

The STO target name that a scan step uses, for example `nodegoat_12345`. The target is looked up in the pipeline project.

**Target Variant** \(`target_variant`\)

A variant ID or name. Leave empty to use the target baseline variant.

**Issue Types** \(`scan_types`\)

Yes

One or more of `SAST` and `SECRET`.

**Severities** \(`severity_types`\)

One or more of `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, and `INFO`.

**LLM Connector** \(`llm_connector`\)

The connector used to generate fixes.

**SCM Connector** \(`scm_connector_ref`\)

Unset

The source control connector. Leave unset to use Harness Code.

**Scan Validation Pipeline** \(`scan_pipeline`\)

The pipeline that re-scans the fix branch.

**Build Validation Pipeline** \(`build_pipeline`\)

The pipeline that builds the fix branch.

**Max Fix Attempts** \(`max_fix_attempts`\)

`5`

The number of fix and validate iterations in the joint scan and build loop. One attempt is a single validation round.

If you leave both validation pipelines empty, the agent uses the validation pipelines from the code repository or project agent configuration. If none is configured, the pull request opens without validation.

Every input accepts a fixed value, a runtime input, or an expression.

### How the Auto-Remediation agent worksDirect link to heading(how-the-auto-remediation-agent-works)

Step

**Scope**

Resolves the scan, target, and findings in scope, up to 300 occurrences, and resolves the validation pipelines. If no findings are in scope, the outcome is `ZERO_IN_SCOPE` and the remaining steps are skipped.

**Remediate**

Runs the AI agent with 8 GiB of memory and 4 CPUs, up to 1,200 turns. The agent fixes the findings, validates the fix branch through the scan and build pipelines, and opens one pull request. A failure in this step does not fail the stage.

**Persist**

Records the remediation result against the scan. Runs unless the outcome is `ZERO_IN_SCOPE`.

Each step has a one-hour timeout.

### Auto-Remediation output variablesDirect link to heading(auto-remediation-output-variables)

The **Scope** step publishes the following output variables, which the later steps consume.

Variable

`outcome`

The scoping result. `ZERO_IN_SCOPE` means no findings matched.

`workflowExecutionId`

The remediation execution identifier.

`accountId`, `orgId`, `projectId`

The scope of the selected scan.

`scanId`, `targetId`, `targetName`, `targetVariantName`

The resolved scan and target.

`originalOccurrenceCount`

The number of occurrences in scope.

`scmProvider`, `repoUrl`, `baseBranch`, `scmConnectorRef`

The resolved repository details.

`issueTypes`, `severityTypes`

The resolved selection criteria.

`scanPipelineId`, `buildPipelineId`

The resolved validation pipelines, with matching `*Org`, `*Project`, and `*InputSet` variables.

Go to for the expression that reads an agent output.

### Auto-Remediation troubleshootingDirect link to heading(auto-remediation-troubleshooting)

The agent finishes without opening a pull request

Check the **Scope** step output. If `outcome` is `ZERO_IN_SCOPE`, no findings matched the selected issue types and severities. Add issue types or severities, then run the pipeline again.

## CI Failure AutofixDirect link to heading(ci-failure-autofix)

`autofixAgent`

1.0.0

The CI Failure Autofix agent identifies the root cause of a failed CI pipeline execution, applies a targeted fix to the code, and commits the fix to a branch.

### CI Failure Autofix use casesDirect link to heading(ci-failure-autofix-use-cases)
- **Fix a failing build automatically**: Run the agent when a pipeline fails so that a fix is waiting on the branch when the developer returns.
- **Fix compile, lint, and test failures**: The agent reads the execution details and step logs, identifies the failing stage, step, and command, and fixes the cause in code.
- **Keep fixes small**: The agent applies the smallest change that resolves the failure and does not refactor unrelated code.
- **Fix a past failure**: Set **Failed Execution ID** and **Source Pipeline ID** to remediate an earlier run, such as one that failed overnight.

### CI Failure Autofix prerequisitesDirect link to heading(ci-failure-autofix-prerequisites)
- **LLM connector**: A connector in the **AI** category, such as Anthropic or Bedrock. Required.
- **MCP connectors**: One or more MCP connectors for Harness and source control operations, such as Harness Code MCP or GitHub MCP. The agent uses them to read execution details and logs, read the repository, check the diff, commit, and push.
- **Repository context**: Run the agent after a clone codebase step, or set **Repository** and **Branch** explicitly. When you leave the inputs empty, the agent reads the values from runtime environment variables such as `$DRONE_REPO_LINK` and `$DRONE_BRANCH`, or from the execution metadata.
- **Write access**: The SCM connector must be able to push to the target branch.

### Add CI Failure Autofix to a pipelineDirect link to heading(add-ci-failure-autofix-to-a-pipeline)

Reference the agent from a step in your stage with `template.uses`, and pass the through `template.with`.

The agent step always runs. By default, it uses the execution and pipeline that it runs in, so it analyzes a failure from the same execution when you place it in a stage that runs after the failure, for example with a failure condition. To analyze a different run, set **Failed Execution ID** and **Source Pipeline ID**.

### CI Failure Autofix inputsDirect link to heading(ci-failure-autofix-inputs)

The connector the agent uses to call the model.

**Model Name** \(`model_name`\)

The Anthropic or Bedrock model identifier, or an inference profile ARN. You can also use the `online/anthropic/<model>` form, such as `online/anthropic/claude-sonnet-4-6`.

**MCP Connectors** \(`mcp_connectors`\)

The MCP connectors to mount for Harness and source control operations.

**Failed Execution ID** \(`execution_id`\)

The execution ID of the failed run to remediate. Leave empty to use `$HARNESS_EXECUTION_ID`.

**Source Pipeline ID** \(`source_pipeline_id`\)

The identifier of the pipeline that contains the failed execution. Leave empty to use `$HARNESS_PIPELINE_ID`.

**Repository** \(`repo`\)

The repository identifier: `org/repo` for GitHub-style providers, or the full repository path for Harness Code. Leave empty to derive it from the runtime SCM environment variables.

**Branch** \(`branch`\)

The branch to commit the fix to. Leave empty to use `$DRONE_BRANCH`. The agent confirms that the branch exists through the SCM MCP connector before it commits.

### How the CI Failure Autofix agent worksDirect link to heading(how-the-ci-failure-autofix-agent-works)

The agent runs a single step, **Run Autofix Agent**, that always runs and is limited to 150 turns. The agent works autonomously and follows these steps:
1. Resolves the execution, pipeline, repository, and branch from the inputs, then from runtime environment variables, then from MCP tools. It fails with a message if a value is missing.
2. Fetches the execution details and step logs through the MCP tools, and identifies the failed stage and step, the failing command, and the error output.
3. Confirms that the repository is checked out in `/harness` on the target branch, and clones it if it is missing.
4. Reads the relevant code to understand the failure before it edits anything.
5. Applies the smallest targeted fix for the root cause.
6. Runs the linters, type checkers, build commands, and tests that the repository defines, and fixes errors that its change introduces.
7. Reviews the diff to confirm that it contains only the fix.
8. Stages only the changed files, makes one commit with the message `Autofix: harness-auto-fix created this fix`, and pushes it to the branch.
9. Prints a summary with the branch, the staged files, and the commit SHA.

The agent uses MCP tools first. If an MCP call keeps failing after a few retries, it falls back to Git commands in the step container.

### CI Failure Autofix safety rulesDirect link to heading(ci-failure-autofix-safety-rules)

The agent commits directly to your branch, so it follows these rules:
- It stages files one at a time and never stages by directory or with `git add -A`.
- It makes exactly one commit per run.
- It works only with the commit that was cloned and never pulls, rebases, or merges new commits from the remote.
- It never force pushes. If the push is rejected, it undoes the local commit, prints the rejection, and exits with an error so that a person can resolve it.
- It never prints secrets, tokens, or credentials.

**REVIEW THE COMMIT**

The agent pushes to the branch you specify. Run it against a feature branch, or protect the branch with required reviews, so that a person reviews the fix before it merges.

### CI Failure Autofix troubleshootingDirect link to heading(ci-failure-autofix-troubleshooting)

The push is rejected

Another commit reached the remote branch, or branch protection blocked the push. The agent undoes its local commit and exits with an error. Run the pipeline again after the branch is current, or point **Branch** at a branch that allows the push.

The agent cannot find the failed execution

Confirm that **Failed Execution ID** and **Source Pipeline ID** are correct, and that the MCP connector can read executions in the project. When the inputs are empty, the agent uses the execution that it runs in.

The agent cannot determine the repository or branch

Add a clone codebase step before the agent, or set **Repository** and **Branch** explicitly.

## Code Coverage GenerationDirect link to heading(code-coverage-generation)

`codeCoverageAgent`

The Code Coverage Generation agent analyzes your repository, finds gaps in test coverage, writes unit tests to close them, and commits the tests to a branch.

### Code Coverage Generation use casesDirect link to heading(code-coverage-generation-use-cases)
- **Raise coverage on a legacy service**: Run the agent against a branch to generate tests for untested files and critical code paths.
- **Meet a coverage gate**: The agent targets 90% overall and 80% per file. Use it to bring a repository up to the threshold that your quality gate requires.
- **Add tests alongside a change**: Run the agent on a feature branch so that new code ships with tests that follow the project conventions.
- **Keep a coverage report current**: If the repository root has a `COVERAGE.md`, the agent updates its metrics with the before and after numbers.
- **Review coverage in the logs**: The agent prints a coverage report to the step log, with the overall change, per-file results, and key improvements.

### Code Coverage Generation prerequisitesDirect link to heading(code-coverage-generation-prerequisites)
- **LLM connector**: A connector in the **AI** category, such as Anthropic or Bedrock. Required.
- **MCP connectors**: One or more MCP connectors for source control, such as Harness Code MCP or GitHub MCP. The agent uses them to read the repository, check the diff, commit, and push.
- **Repository context**: Run the agent after a clone codebase step, or set **Repository** and **Branch** explicitly. When you leave the inputs empty, the agent reads the values from runtime environment variables such as `$DRONE_REPO_LINK` and `$DRONE_BRANCH`.
- **Write access**: The SCM connector must be able to push to the target branch.
- **Runnable tests**: The agent runs your tests with coverage in the step container, so the project must build and test in that environment.

### Add Code Coverage Generation to a pipelineDirect link to heading(add-code-coverage-generation-to-a-pipeline)

Reference the agent from a step in your stage with `template.uses`, and pass the through `template.with`.

### Code Coverage Generation inputsDirect link to heading(code-coverage-generation-inputs)

The MCP connectors to mount for source control operations.

The branch to commit the tests to. Leave empty to use `$DRONE_BRANCH`. The agent confirms that the branch exists through the SCM MCP connector before it commits.

### How the Code Coverage Generation agent worksDirect link to heading(how-the-code-coverage-generation-agent-works)

The agent runs a single step, **Run Code Coverage Agent**, that always runs and is limited to 150 turns. The agent works autonomously and follows these steps:
1. Resolves the branch, repository, and Harness context from the inputs, then from runtime environment variables, then from MCP tools. It fails with a message if a value is missing.
2. Confirms that the repository is checked out in `/harness`, and clones it if it is missing.
3. Detects the languages, test frameworks, and coverage tool, then runs the tests to record baseline coverage.
4. Identifies untested and under-tested files and critical code paths.
5. Writes tests that follow the project conventions and cover happy paths, edge cases, error handling, and boundary conditions. It changes production code only as much as testability requires.
6. Runs the full test suite with coverage, linters, and build commands, and fixes failures that its additions introduce.
7. Reviews the diff to confirm that only test additions and minimal testability changes are present.
8. Updates `COVERAGE.md` in place if it already exists. It does not create the file.
9. Stages only the changed files, makes one commit with the message `Code coverage: automated test additions by Harness AI`, and pushes it to the branch.
10. Prints the coverage report and a final summary with the branch, the staged files, and the commit SHA.

### Code Coverage Generation safety rulesDirect link to heading(code-coverage-generation-safety-rules)
- It stages files one at a time and never stages by directory or with `git add -A`.
- It makes exactly one commit per run.
- It works only with the commit that was cloned and never pulls, rebases, or merges new commits from the remote.
- It never force pushes. If the push is rejected, it undoes the local commit, prints the rejection, and exits with an error so that a person can resolve it.
- It does not weaken or delete existing tests, and it does not change production logic to inflate coverage.
- It never prints secrets, tokens, or credentials.

The agent pushes to the branch you specify. Run it against a feature branch, or protect the branch with required reviews, so that a person reviews the tests before they merge.

### Code Coverage Generation troubleshootingDirect link to heading(code-coverage-generation-troubleshooting)

The push is rejected

The agent cannot determine the repository or branch

The agent cannot run the tests

The agent runs tests in the Harness agent container. If your project needs additional toolchains or services to build and test, the baseline run fails and the agent cannot generate verified tests. Confirm that the project builds and tests in that environment.

## Code ReviewDirect link to heading(code-review)

`aiCodeReviewAgent`

**COMING SOON**

The catalog lists this agent as not yet ready for use. The behavior below may change before release.

The Code Review agent reviews the pull request that triggered the pipeline. It generates review instructions from the diff, flags issues, verifies each flagged issue, and posts the results to the pull request: inline comments, an AI overview, success-criteria results, and suggested reviewers.

### Code Review use casesDirect link to heading(code-review-use-cases)
- **First-pass review on every pull request**: Run the agent from a pull request trigger so every change gets an automated review before a human reviewer starts.
- **Reduce noisy comments**: The verify pass removes issues that duplicate existing comments and confirms each flagged issue, so reviewers see fewer false positives.
- **Enforce team guidance**: The verify pass applies project guidance and success criteria, and reports the success-criteria results on the pull request.
- **Route to the right reviewers**: Use the suggested reviewers to route the pull request to the people best placed to review it.
- **Control cost and depth**: Lower **Max Turns** and **Verify Pass Max Turns** for fast feedback on small changes, or raise them for large or sensitive changes.

### Code Review prerequisitesDirect link to heading(code-review-prerequisites)
- **Pull request trigger**: The pipeline must run for a pull request, because the agent reviews the pull request that triggered the run.
- **Review configuration**: The agent reads its LLM connector and any MCP connectors from the generated review instructions, not from agent inputs. Ensure a model connector is configured for code review in your project.

### Add Code Review to a pipelineDirect link to heading(add-code-review-to-a-pipeline)

Reference the agent from a step in your stage with `template.uses`, and pass the through `template.with`.

### Code Review inputsDirect link to heading(code-review-inputs)

The model to use, for example `claude-opus-5`. Leave empty to use the connector default.

**Max Turns** \(`max_turns`\)

`150`

The maximum number of agent iterations in the flag-issues pass before the run ends.

**Verify Pass Max Turns** \(`verify_max_turns`\)

The maximum number of agent iterations in the verify pass.

### How the Code Review agent worksDirect link to heading(how-the-code-review-agent-works)

The agent expands into the **AI PR Review Agent** step group, which runs the following steps in order.

**generate agent instructions**

Generates the review instructions and skill from the pull request diff in two-pass mode, and exposes them, including the LLM and MCP connector references, to later steps.

**print plugin outputs**

Prints the generated files to the step log for troubleshooting.

**flag issues agent**

Runs the AI agent to review the diff and flag candidate issues.

**generate verify instructions**

Generates the instructions for the verify pass.

**verify issues agent**

Runs the AI agent to remove duplicates of existing comments, verify each flagged issue, and apply project guidance and success criteria. It can use the MCP connectors from the review configuration.

**post review results**

Posts the inline comments, AI overview, success-criteria results, and suggested reviewers to the pull request.

## Container and Dependency RemediationDirect link to heading(container-and-dependency-remediation)

`dependencyRemediationAgent`

The Container and Dependency Remediation agent fixes vulnerabilities reported by a container scan. It updates vulnerable base images in Dockerfiles and vulnerable package dependencies, validates the fix branches, and opens separate pull requests for base image updates and package updates.

### Container and Dependency Remediation use casesDirect link to heading(container-and-dependency-remediation-use-cases)
- **Patch vulnerable base images**: Update the base image in your Dockerfiles to a version that resolves the reported container findings. Set **Use STO Approved Base Images** to restrict upgrades to images that STO has already approved.
- **Upgrade vulnerable packages**: Bump vulnerable dependencies to fixed versions. Set **Max Version Update** to `PATCH` or `MINOR` to avoid breaking changes, or `MAJOR` when you accept them.
- **Focus on exploitable risk**: Combine **CISA KEV**, **Exploitable**, **Reachable**, and **EPSS Probability** with a severity filter to fix the vulnerabilities most likely to be exploited first.
- **Gate on a rebuilt image**: Set **Validation Pipeline**, **Build Step Id**, and **Scan Step Id** so the agent rebuilds and re-scans the remediated image and confirms the fix before it opens pull requests.
- **Review changes separately**: The agent opens separate pull requests for base image updates and package updates, so each can be reviewed, tested, and rolled back independently.
- **Monorepos and multiple Dockerfiles**: Set **Dockerfile Path** or **Repository Clone URL Override** to target one image, or leave them empty so the agent discovers Dockerfiles automatically.

### PrerequisitesDirect link to heading(prerequisites)
- **Container scan**: A completed container scan in Security Testing Orchestration \(STO\). The agent reads the findings by scan ID.
- **LLM connector**: A connector in the **AI** category, such as Anthropic or OpenAI. Required.
- **SCM connector \(optional\)**: A GitHub connector with permission to clone the repository, push branches, and open pull requests. Leave it empty for a Harness Code repository, which authenticates with the ephemeral Harness token instead of a connector.
- **Validation pipeline \(optional\)**: A pipeline that rebuilds and re-scans the remediated image. Required only if you want the agent to confirm the fix before opening pull requests.

### Add Container and Dependency Remediation to a pipelineDirect link to heading(add-container-and-dependency-remediation-to-a-pipeline)

In a CI pipeline, run the agent after the container scan step so it can consume the scan output.

Reference the agent from a step in your stage with `template.uses`, and pass the through `template.with`.

**REFERENCE THE SCAN ID FROM THE PRECEDING STEP**

In a CI pipeline, set **Scan ID** to an expression that reads the output of the scan step, for example `<+steps.container_scan.output.scanId>`.

### InputsDirect link to heading(inputs)

Inputs appear in the Agent step form in the groups shown below. Fields marked as optional can be left empty.

**Core**

The container scan ID whose findings the agent remediates.

A GitHub connector used to clone the repository, push branches, and open pull requests.

The connector the agent runner uses to call the model.

**Severity**

**Severities to Remediate** \(`severity_types`\)

**Remediation criteria**

These criteria add findings to the set selected by severity.

**EPSS Probability** \(`epss_probability`\)

`none`

Includes findings at or above an Exploit Prediction Scoring System threshold. `gte_15`, `gte_5`, and `gte_1` correspond to 15%, 5%, and 1%. `none` disables EPSS selection.

**CISA KEV** \(`cisa_kev`\)

`false`

Includes findings for a CVE on the CISA Known Exploited Vulnerabilities catalog.

**Exploitable** \(`exploitable`\)

Includes findings where the scanner found evidence of a known exploit or proof of concept.

**Reachable** \(`reachable`\)

Includes findings whose vulnerable code paths are reachable, based on static analysis.

**Validation**

**Validation Pipeline** \(`validation_pipeline`\)

The pipeline that rebuilds and re-scans the remediated image. Leave empty to skip pipeline validation.

**Build Step Id** \(`build_step_id`\)

The identifier of the step in the validation pipeline that produces the remediated image, for example `build_image`.

**Scan Step Id** \(`scan_step_id`\)

The identifier of the container scan step in the validation pipeline that re-scans the image, for example `container_scan`.

**More options**

**Repository Clone URL Override** \(`repo_url`\)

The Git remote URL where Dockerfiles and application manifests live. Leave empty to resolve it automatically.

**Dockerfile Path** \(`dockerfile_path`\)

The Dockerfile path relative to the repository root, for example `docker/app/Dockerfile`. Leave empty to discover Dockerfiles automatically.

**Max Version Update** \(`max_version_update`\)

`MINOR`

The highest semantic-version bump the agent may apply to a vulnerable package. `PATCH` allows patch bumps only, `MINOR` allows minor and patch, and `MAJOR` allows any bump.

**Use STO Approved Base Images** \(`use_sto_approved_base_images`\)

Restricts base image upgrades to variants that STO has already scanned and approved for the project.

**SCM Provider** \(`scm_provider`\)

The source control provider, such as `github` or `harness_code`. Populated from the scan-completion event. Leave empty to resolve it from the repository URL.

Every field except the three selection lists and the boolean toggles accepts a fixed value, a runtime input, or an expression.

### How the Container and Dependency Remediation agent worksDirect link to heading(how-the-container-and-dependency-remediation-agent-works)

The agent expands into a step group that runs the following steps in order.

Resolves the remediation target from the scan ID and the selection criteria. If no findings are in scope, the outcome is `ZERO_IN_SCOPE` and the remaining steps, other than **Persist**, are skipped.

**Clone Harness Code Repository**

Clones the repository with the ephemeral Harness token. Runs only when the SCM provider is `harness_code`.

**Clone Repository**

Clones the repository with the SCM connector credentials. Runs for every other SCM provider.

**Prepare Scope**

Builds the remediation scope: the default branch, the Dockerfile paths, and the base images in use.

Runs the AI agent with 8 GiB of memory and 4 CPUs, up to 900 turns. The agent updates base images and package dependencies, validates the fix branches, and opens separate pull requests for base image and package updates. A failure in this step does not fail the stage.

Always runs. Records the remediation result against the scan and the pipeline execution.

### Output variablesDirect link to heading(output-variables)

The **Scope** step publishes the following output variables, which downstream steps can reference.

The scoping result. `ZERO_IN_SCOPE` means no findings matched the criteria.

`executionId`

`validationPipeline`, `buildStepId`, `scanStepId`

The resolved validation settings.

`defaultBranch`

The default branch of the target repository.

`scmProvider`, `repoUrl`

The resolved provider and clone URL.

`dockerfilePath`

The resolved Dockerfile path.

`targetName`

The name of the remediation target.

Output variables are read through the step group path. Go to for the expression that reads an agent output.

### TroubleshootingDirect link to heading(troubleshooting)

The agent finishes without opening a pull request

Check the **Scope** step output. If `outcome` is `ZERO_IN_SCOPE`, no findings matched the selected severities and criteria. Add severities or enable additional criteria, then run the pipeline again.

The Remediate step fails but the stage succeeds

The **Remediate** step is configured to ignore failures so that **Persist** can still record the result. Open the **Remediate** step logs to find the cause, such as an unreachable LLM connector or missing repository write access.

The agent cannot push branches or open pull requests

Confirm that the SCM connector has write permission on the target repository. For a Harness Code repository, leave **SCM Connector** empty and confirm the pipeline identity can push to the repository.

## Database Impact AnalysisDirect link to heading(database-impact-analysis)

`databaseImpactAnalysis`

The Database Impact Analysis agent reviews a SQL migration or change script and decides whether it is safe to run against a production database with zero downtime. It reports a `PASS` or `FAIL` verdict and a short summary as output variables that later steps can use to gate a deployment.

### Database Impact Analysis use casesDirect link to heading(database-impact-analysis-use-cases)
- **Gate a database migration**: Run the agent before the step that applies a migration, and proceed only when `VALIDATION_STATUS` is `PASS`.
- **Catch risky schema changes before production**: The agent flags changes that can lock tables for more than 500 ms, cause an outage, lose data, or cannot be undone.
- **Check backward compatibility**: The agent checks that the old and new versions of the application can run against the database at the same time, which supports rolling and blue-green deployments.
- **Explain the verdict to reviewers**: Include the `SUMMARY` output in a notification or approval message so that approvers see why the change passed or failed.
- **Add schema context**: Mount MCP connectors to give the agent more schema or database context for the analysis.

### Database Impact Analysis prerequisitesDirect link to heading(database-impact-analysis-prerequisites)
- **LLM connector**: A connector in the **AI** category. The default is the Harness-managed `account.harnessAnthropic` connector. Go to for details.
- **SQL script**: The migration or change script to analyze, supplied as the input value.
- **MCP connectors \(optional\)**: Connectors that give the agent schema or database context.

### Add Database Impact Analysis to a pipelineDirect link to heading(add-database-impact-analysis-to-a-pipeline)

Reference the agent from a step in your stage with `template.uses`, and pass the through `template.with`.

### Database Impact Analysis inputsDirect link to heading(database-impact-analysis-inputs)

**SQL** \(`sql`\)

The SQL migration or change script to analyze.

`account.harnessAnthropic`

`global.anthropic.claude-haiku-4-5-20251001-v1:0`

The Anthropic or Bedrock model identifier, or an inference profile ARN.

The MCP connectors to mount for additional schema or database context. Listed under **More** in the step form.

### How the Database Impact Analysis agent worksDirect link to heading(how-the-database-impact-analysis-agent-works)

The agent runs a single step, **Analyze Database Impact**, that always runs and is limited to 150 turns. The agent evaluates the SQL against the following criteria.

The SQL must:
- Be backward compatible, so that the old and new application versions can run against the database at the same time and always see the same data.
- Preserve database consistency and integrity.
- Be performant.

The SQL must not:
- Create locks that last more than 500 ms.
- Cause an outage when run in production.
- Cause data loss.
- Perform an operation that cannot be undone.

### Database Impact Analysis output variablesDirect link to heading(database-impact-analysis-output-variables)

`VALIDATION_STATUS`

`PASS` if the SQL is safe to run, or `FAIL` if it is not.

`SUMMARY`

A single-line explanation of what the change does and why it is or is not safe to run.

The step always exits successfully, whatever the verdict. A `FAIL` verdict does not fail the stage, so add a condition on `VALIDATION_STATUS` to a later step to stop the pipeline. Go to for the expression that reads an agent output.

**THE VERDICT IS ADVISORY**

The analysis is generated by a model. Treat a `PASS` verdict as an additional check and keep your normal migration review and testing in place.

### Database Impact Analysis troubleshootingDirect link to heading(database-impact-analysis-troubleshooting)

The stage succeeds even though the SQL is unsafe

The step does not fail on a `FAIL` verdict. Add a condition or a failure step that checks `VALIDATION_STATUS` in a later step.

The analysis is shallow or misses context

Mount an MCP connector that exposes your schema or database metadata, or select a more capable model in **Model Name**. The default model is optimized for speed.

## Feature Flag CleanupDirect link to heading(feature-flag-cleanup)

`featureFlagCleanupAgent`

The Feature Flag Cleanup agent removes references to a stale feature flag from your codebase, keeps only the code path for the treatment you choose, and commits the cleanup to a branch.

### Feature Flag Cleanup use casesDirect link to heading(feature-flag-cleanup-use-cases)
- **Remove a fully rolled out flag**: Set **Treatment** to the value that shipped, such as `on`, so the agent deletes the flag evaluation and the losing code path.
- **Retire an abandoned experiment**: Set **Treatment** to the value you are keeping, such as `off`, to delete the experiment code.
- **Clean up after a release**: Run the agent in a pipeline that is triggered when a flag is marked stale, so cleanup does not wait for a developer.
- **Remove dead code and unused imports**: The agent also removes variables, imports, and SDK client construction that become unused once the flag evaluation is gone.
- **Clean up shared constants**: When a flag is defined in an exported constant, the agent searches for the other files that use it and cleans them as well.

### Feature Flag Cleanup prerequisitesDirect link to heading(feature-flag-cleanup-prerequisites)
- **LLM connector**: A connector in the **AI** category, such as Anthropic or Bedrock. Required.
- **MCP connectors**: One or more MCP connectors for source control, such as Harness Code MCP or GitHub MCP. The agent uses them to read the repository, check the diff, commit, and push.
- **Repository context**: Run the agent after a clone codebase step, or set **Repository** and **Branch** explicitly. The agent reads the repository and branch from runtime environment variables such as `$DRONE_REPO_LINK` and `$DRONE_BRANCH` when you leave the inputs empty.
- **Write access**: The SCM connector must be able to push to the target branch.

**HARNESS CODE REQUIRES AN MCP SERVER CONNECTOR**

A `git push` from the agent sandbox to Harness Code can return a `403` error, and the sandbox has no git author identity. To commit to a Harness Code repository, add a Harness MCP Server connector to **MCP Connectors**. The agent then commits through the Harness MCP commit API.

Without the connector, the agent edits and tests the code, then rolls back and commits nothing. A failed commit does not always fail the step, so check the branch for the new commit after each run.

### Add Feature Flag Cleanup to a pipelineDirect link to heading(add-feature-flag-cleanup-to-a-pipeline)

Reference the agent from a step in your stage with `template.uses`, and pass the through `template.with`.

### Feature Flag Cleanup inputsDirect link to heading(feature-flag-cleanup-inputs)

**Feature Flag** \(`feature_flag`\)

The name of the feature flag to clean up.

No. Yes, when the repository is in Harness Code.

The MCP connectors to mount for source control operations. Required to commit to Harness Code, because git push can return 403.

**Treatment** \(`treatment`\)

`on`

The treatment whose code path is kept after cleanup.

The branch to commit the cleanup to. Leave empty to use `$DRONE_BRANCH`. The agent confirms that the branch exists through the SCM MCP connector before it commits.

### How the Feature Flag Cleanup agent worksDirect link to heading(how-the-feature-flag-cleanup-agent-works)

The agent runs a single step, **Run Feature Flag Cleanup Agent**, that always runs and is limited to 150 turns. The agent works autonomously and follows these steps:
1. Resolves the branch, repository, and Harness context from the inputs, then from runtime environment variables, then from MCP tools. It fails with a message if a value is missing.
2. Confirms that the repository is checked out in `/harness`, and clones it if it is missing.
3. Searches the code for every reference to the flag and removes each flag evaluation, keeping only the code for the selected treatment.
4. Removes variables, imports, and SDK client code that become unused, and follows exported constants to other files.
5. Runs the available linters, formatters, build commands, and tests, and fixes failures caused by the cleanup.
6. Reviews the diff to confirm that only flag-related removals are present.
7. Stages only the changed files, makes one commit with the message `FF cleanup: remove feature flag <flag> (keep <treatment>)`, and pushes it to the branch.

### Feature Flag Cleanup safety rulesDirect link to heading(feature-flag-cleanup-safety-rules)
- It stages files one at a time and never stages by directory or with `git add -A`.
- It makes exactly one commit per run.
- It works only with the commit that was cloned and never pulls, rebases, or merges new commits from the remote.
- It never force pushes. If the push is rejected, it undoes the local commit, prints the rejection, and exits with an error so that a person can resolve it.
- It never removes code paths that the flag does not control, and never removes unrelated tests or code.
- It never prints secrets, tokens, or credentials.

The agent pushes to the branch you specify. Run it against a feature branch, or protect the branch with required reviews, so that a person reviews the cleanup before it merges.

### Feature Flag Cleanup troubleshootingDirect link to heading(feature-flag-cleanup-troubleshooting)

The push is rejected

The agent cannot determine the repository or branch

## Kubernetes Manifest RemediationDirect link to heading(kubernetes-manifest-remediation)

`manifestRemediatorAgent`

The Kubernetes Manifest Remediation agent analyzes a failed Kubernetes or Helm deployment, finds the root cause, and writes a structured remediation report with actionable fixes. The agent recommends changes only. It does not modify or commit your manifests.

### Kubernetes Manifest Remediation use casesDirect link to heading(kubernetes-manifest-remediation-use-cases)
- **Diagnose a failed deployment**: Run the agent after a failed deployment to get the failed step, the failure category, the root cause, and the supporting log evidence in one report.
- **Fix common manifest errors**: The agent inspects image pull failures, resource constraints, validation errors, Helm template errors, missing required fields, RBAC issues, and readiness and liveness probe failures.
- **Get proposed changes**: Each recommended fix lists the file, a before and after snippet, and the rationale, so that a developer can apply it directly.
- **Review without write access**: The agent never applies or commits changes, so you can use it where automated commits are not allowed.
- **Analyze a past failure**: Set **Failed Execution ID** and **Pipeline ID** to analyze an earlier run.

### Kubernetes Manifest Remediation prerequisitesDirect link to heading(kubernetes-manifest-remediation-prerequisites)
- **LLM connector**: A connector in the **AI** category, such as Anthropic or Bedrock. Required.
- **Harness MCP connector**: An MCP connector that can fetch execution details and step logs. Add source control connectors as needed.
- **Failed deployment**: A failed execution with a `K8sRollingDeploy` or `HelmDeploy` step.
- **Manifest repository \(optional\)**: If the manifests or values files are in `/harness` or the workspace, the agent correlates the failure with them. Without them, the agent works from the execution logs alone.

### Add Kubernetes Manifest Remediation to a pipelineDirect link to heading(add-kubernetes-manifest-remediation-to-a-pipeline)

Reference the agent from a step in your stage with `template.uses`, and pass the through `template.with`.

### Kubernetes Manifest Remediation inputsDirect link to heading(kubernetes-manifest-remediation-inputs)

The MCP connectors to mount. Include a Harness MCP connector to fetch logs and execution metadata.

**Failed Execution ID** \(`harness_execution_id`\)

The execution ID of the failed deployment. Leave empty to use `$HARNESS_EXECUTION_ID`.

**Pipeline ID** \(`harness_pipeline_id`\)

The identifier of the pipeline that contains the failed deployment. Leave empty to use `$HARNESS_PIPELINE_ID`.

**Harness Account ID** \(`harness_account_id`\)

The account identifier. Leave empty to use `$HARNESS_ACCOUNT_ID`.

**Harness Org ID** \(`harness_org_id`\)

The organization identifier. Leave empty to use `$HARNESS_ORG_ID`.

**Harness Project ID** \(`harness_project_id`\)

The project identifier. Leave empty to use `$HARNESS_PROJECT_ID`.

**Harness Base URL** \(`harness_base_url`\)

The Harness base URL. Set it for self-managed installs. Leave empty to derive it from `$HARNESS_TI_SERVICE_ENDPOINT`, for example `https://qa.harness.io/ti-service` becomes `https://qa.harness.io`.

### How the Kubernetes Manifest Remediation agent worksDirect link to heading(how-the-kubernetes-manifest-remediation-agent-works)

The agent runs a single step, **Run Manifest Remediator Agent**, that always runs and is limited to 150 turns. The agent works autonomously and follows these steps:
1. Resolves the execution, pipeline, account, organization, project, and base URL from the inputs, then from runtime environment variables. It fails with a message if a value is missing.
2. Looks for the manifest or values repository in the workspace. It clones one only if none is accessible, and can work from the execution logs alone.
3. Fetches the execution through the MCP tools and identifies the failed `K8sRollingDeploy` and `HelmDeploy` steps.
4. Fetches the logs of those steps and inspects the events and errors.
5. Correlates the failure with the manifest and values configuration that the execution references.
6. Writes a remediation report to `manifest_remediation_results.yaml` in the workspace.
7. Prints the report to the step log.

### Kubernetes Manifest Remediation reportDirect link to heading(kubernetes-manifest-remediation-report)

The report is a YAML file with the following structure.

Field

`execution_id`, `pipeline_id`

The analyzed execution and pipeline.

`analysis`

The `failed_step`, the `failure_type` category, a one-paragraph `root_cause`, and the supporting `evidence` log lines and events.

`recommended_fixes`

A list of fixes. Each has the `file`, a one-line `change`, the `before` and `after` YAML, and the `rationale`.

`deployment_strategy_adjustments`

Optional notes on the deployment strategy.

`next_steps`

Ordered, actionable steps.

The agent does not embed secrets or tokens in the report, and it never applies or commits the recommended changes.

### Kubernetes Manifest Remediation troubleshootingDirect link to heading(kubernetes-manifest-remediation-troubleshooting)

The report has no recommended fixes for a manifest file

The manifests were not available to the agent, so it worked from the execution logs alone. Add a clone codebase step that checks out the manifest or values repository before the agent.

The agent cannot find the failed execution

Confirm that **Failed Execution ID** and **Pipeline ID** are correct, and that the MCP connector can read executions and logs in the project. For a self-managed installation, set **Harness Base URL**.

| [Previous Agents](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/harness-agents.md) | [Next Harness LLM Connector](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/harness-llm-connector.md) |

Last updated 7 days ago

Was this helpful?
```
- name: Auto-Remediation
 id: Auto_Remediation
 template:
  uses: remediationAgent
  with:
   scan_types: [SAST]
   severity_types: [CRITICAL, HIGH]
   llm_connector: <llm_connector_id>
```
```
- name: CI Failure Autofix
 id: CI_Failure_Autofix
 template:
  uses: autofixAgent
  with:
   llm_connector: <llm_connector_id>
   model_name: <model_name>
   mcp_connectors: [<mcp_connector_id>]
```
```
- name: Code Coverage Generation
 id: Code_Coverage_Generation
 template:
  uses: codeCoverageAgent
  with:
   llm_connector: <llm_connector_id>
   model_name: <model_name>
   mcp_connectors: [<mcp_connector_id>]
```
```
- name: Code Review
 id: Code_Review
 template:
  uses: aiCodeReviewAgent
```
```
- name: Container and Dependency Remediation
 id: Container_and_Dependency_Remediation
 template:
  uses: dependencyRemediationAgent
  with:
   scan_id: <scan_id>
   severity_types: [CRITICAL, HIGH]
   llm_connector: <llm_connector_id>
```
```
- name: Database Impact Analysis
 id: Database_Impact_Analysis
 template:
  uses: databaseImpactAnalysis
  with:
   sql: <sql_script>
   llm_connector: <llm_connector_id>
   model_name: <model_name>
```
```
- name: Feature Flag Cleanup
 id: Feature_Flag_Cleanup
 template:
  uses: featureFlagCleanupAgent
  with:
   feature_flag: <flag_name>
   llm_connector: <llm_connector_id>
   model_name: <model_name>
   mcp_connectors: [<mcp_connector_id>]
```
```
- name: Kubernetes Manifest Remediation
 id: Kubernetes_Manifest_Remediation
 template:
  uses: manifestRemediatorAgent
  with:
   llm_connector: <llm_connector_id>
   model_name: <model_name>
   mcp_connectors: [<mcp_connector_id>]
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Managed Worker Agents are maintained and versioned by Harness, and are loaded into your account by default. Use them from the **Marketplace** tab of the Worker Agent Catalog without writing a prompt or container definition.

**DECLARE STAGE PERMISSIONS**

If the stage declares a `permissions` block, add `ai_llm_gateway: access` when an agent uses a Harness-managed LLM connector. Go to for details.