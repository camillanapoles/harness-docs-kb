---
title: "ci-env-var"
path: /continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/ci-env-var.md
depth: 4
in_degree: 7
out_degree: 11
images_b64: 0
---
### Reference environment variablesDirect link to heading(reference-environment-variables)

You can reference Harness CI environment variables through either:
- Direct reference in scripts and commands, when available, such as `machine ${DRONE_NETRC_MACHINE}`.
- Equivalent [Harness expressions](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md), such as `<+pipeline.sequenceId>` for `HARNESS_BUILD_ID`.

### Variable resolutionDirect link to heading(variable-resolution)

The value of an environment variable depends on the build conditions. A variable is resolved only if the build includes the necessary information for that variable.

For example, `DRONE_PULL_REQUEST` is only resolved if the build started from a pull request. Builds that aren't started from a PR won't have a PR number to assign to that variable.

#### Environment variable values in manual buildsDirect link to heading(environment-variable-values-in-manual-builds)

Manual builds occur when you manually run a pipeline from within Harness. If your pipeline has a [codebase configuration](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md), you can select a branch, PR, or tag to build.
- **Manual branch builds:** Manually run a pipeline and select the **Git Branch** build type. Harness looks for the source code attached to the specified **Branch Name**, and it clones that specific source code for the build.
- **Manual pull request \(PR\) builds**: Manually run a pipeline and select the **Git Pull Request** build type. Harness looks for the source code attached to the specified **Pull Request Number**, and it clones that specific source code for the build.
- **Manual tag builds:** Manually run a pipeline and select the **Git Tag** build type. Harness looks for the source code attached to the specified **Tag Name**, and it clones that specific source code for the build.

#### Environment variable values in webhook trigger buildsDirect link to heading(environment-variable-values-in-webhook-trigger-builds)

You can automatically trigger pipelines using Git events. Webhook triggers listen for specific events in your code repo, and then trigger builds when those events occur.
- **Pull request \(PR\) triggers:** A **Pull Request Webhook Event** automatically starts a build in Harness when there is a new pull request event on the pipeline's associated Git repo. You can specify the type of pull request events to track, such as close, open, update/edit, reopen, and so on.
- **Push triggers:** A **Push Webhook Event** automatically starts a build in Harness when there is a new branch or tag push event on the pipeline's associated Git repo.

### Difference between DRONE\ and PLUGIN\ variablesDirect link to heading(difference-between-drone-and-plugin-variables)

`DRONE_` variables are environment variables that are automatically set at the pipeline level. These are pipeline runtime variables, and they are available to all stages and steps in the pipeline. Many `DRONE_` variables have equivalent `CI_` or `HARNESS_` environment variables. The `DRONE_` variables are derived from Drone, which is part of Harness CI. Providing first-class support for [Drone environment variables](https://docs.drone.io/pipeline/environment/reference/) makes it easier to migrate from standalone Drone to Harness CI and provides better support for [Drone plugins](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/run-a-drone-plugin-in-ci.md) that use those variables.

`PLUGIN_` variables represent . There are three ways they can be defined depending on their usage and the build infrastructure:
- The . For example, `setting.url` becomes `PLUGIN_URL` at runtime.
- Stage variables. For example, you can use the `PLUGIN_DRY_RUN` stage variable to [Build a Docker image without pushing](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md).
- Environment variables in Build and Push steps running on Kubernetes cluster build infrastructure.

### Codebase and trigger variablesDirect link to heading(codebase-and-trigger-variables)

These variables contain codebase attributes and information about how builds start \(triggers\). For more information about codebase attributes and expressions you can use to reference codebase attributes, go to the [CI codebase variables reference](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md).

#### DRONE\BRANCHDirect link to heading(dronebranch)

For branch builds and PR builds, this variable's value is the target branch for the build.

For tag push webhook triggers, this variable's value is the tag reference, such as `refs/tags/TAG_NAME`.

For manual tag builds, this variable is not applicable and can be empty.

Depending on the build type, this can be equivalent to the expressions `<+codebase.targetBranch>` or `<+codebase.branch>`.

This variable is similar to and .

#### DRONE\BUILD\ACTIONDirect link to heading(dronebuildaction)

Only applicable to , this variable describes the PR event that triggered the build, such as `open` or `reopen`.

For all other build types, this variable is not applicable.

This variable is similar, but not equivalent, to the expression `<+trigger.event>`.

#### DRONE\BUILD\EVENTDirect link to heading(dronebuildevent)

The type of event that started the build, such as `push`, `pull_request`, or `tag`.

This is similar to the expressions `<+codebase.build.type>` and `<+pipeline.triggerType>`.

#### DRONE\BUILD\TRIGGERDirect link to heading(dronebuildtrigger)

Source that started the build, a user or webhook. Similar, but not equivalent, to the expressions `<pipeline.triggerType>` or `<pipeline.triggeredBy.name>`. May be empty.

#### DRONE\CALVERDirect link to heading(dronecalver)

Only applicable to build started by tag push webhook triggers. If the Git tag is a valid [calendar version](https://calver.org/) string, this value represents the tag as a valid calver string, such as `19.1.0-beta.20190318`.

Harness CI doesn't support `DRONE_CALVER` variations, such as `DRONE_CALVER_SHORT`.

#### DRONE\COMMITDirect link to heading(dronecommit)

The full Git commit SHA for the latest commit in the branch, tag, or PR. Corresponds with the expressions `<+codebase.commitSha>` or `<+trigger.commitSha>`.

It can be the same as .

For Bitbucket PR builds \(manual or webhook\), this expression returns a shortened SHA due to the Bitbucket webhook payload only sending shortened SHAs.

This isn't the same as the short SHA returned by `<+codebase.shortCommitSha>`.

#### DRONE\COMMIT\AFTERDirect link to heading(dronecommitafter)

This variable provides the Git commit SHA after applying a patch. It can be used in conjunction with to create a diff.

Possible values include: a unique commit SHA, the same SHA as , empty, or all zeros.

#### CI\COMMIT\AUTHOR/DRONE\COMMIT\AUTHORDirect link to heading(cicommitauthordronecommitauthor)

User name of the Git account associated with the build. Equivalent to the expressions `<+codebase.gitUser>` and `<+trigger.gitUser>`. Can sometimes be `null` or masked in build logs.

#### CI\COMMIT\AUTHOR\AVATAR/DRONE\COMMIT\AUTHOR\AVATARDirect link to heading(cicommitauthoravatardronecommitauthoravatar)

User avatar of the Git account associated with the build. Equivalent to the expression `<+codebase.gitUserAvatar>`. Can be empty.

#### CI\COMMIT\AUTHOR\EMAIL/DRONE\COMMIT\AUTHOR\EMAILDirect link to heading(cicommitauthoremaildronecommitauthoremail)

User email of the Git account associated with the build. Equivalent to the expression `<+codebase.gitUserEmail>`. Can be sometimes be empty/`null` or masked in build logs.

#### CI\COMMIT\AUTHOR\NAME/DRONE\COMMIT\AUTHOR\NAMEDirect link to heading(cicommitauthornamedronecommitauthorname)

User-defined display name for the Git user associated with the build. Can be empty.

#### DRONE\COMMIT\BEFOREDirect link to heading(dronecommitbefore)

This variable provides the Git commit SHA before applying a patch. It can be used in conjunction with to create a diff.

#### CI\COMMIT\BRANCH/DRONE\COMMIT\BRANCHDirect link to heading(cicommitbranchdronecommitbranch)

This variable is similar to and .

#### DRONE\COMMIT\LINKDirect link to heading(dronecommitlink)

Provides a link to the commit, PR, or tag in SCM.

For PR builds, this is equivalent to the expression `<+codebase.pullRequestLink>`.

#### CI\COMMIT\MESSAGE/DRONE\COMMIT\MESSAGEDirect link to heading(cicommitmessagedronecommitmessage)

The latest commit message from a tag, branch, or PR. Equivalent to the expression `<+codebase.commitMessage>`.

When referenced in an `echo`, this value can cause execution errors if the message has multiple lines. The shell might attempt to execute the commit message as a command. You might need to include additional handling if you want to echo multiline commit messages.

#### CI\COMMIT\REF/DRONE\COMMIT\REFDirect link to heading(cicommitrefdronecommitref)

Provides a Git reference corresponding to the branch, tag, or PR. For example:
- Branch reference: `refs/heads/main`
- Tag reference: `refs/tags/v1.0.0`
- PR reference: `refs/pull/1/head`

For manual builds, this can be empty.

This is similar to `<+codebase.commitRef>`.

#### CI\COMMIT\SHA/DRONE\COMMIT\SHADirect link to heading(cicommitshadronecommitsha)

It can be the same as .

#### CI\REPO\REMOTE/DRONE\GIT\HTTP\URLDirect link to heading(cireporemotedronegithttpurl)

Provides the HTTP\(S\) URL to clone a pipeline's [codebase](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md), such as `https://github.com/octocat/hello-world.git`.

#### DRONE\GIT\SSH\URLDirect link to heading(dronegitsshurl)

Provides the SSH URL to clone a pipeline's [codebase](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md), such as `ssh://git@github.com:octocat/hello-world.git`.

#### DRONE\PULL\REQUESTDirect link to heading(dronepullrequest)

For pull request builds, this variable provides the pull request number. For other builds, this variable is empty. This is equivalent to the expressions `<+codebase.prNumber>` and `<+trigger.prNumber>`.

#### DRONE\PULL\REQUEST\TITLEDirect link to heading(dronepullrequesttitle)

For pull request builds, this variable provides the pull request title. For other builds, this variable is empty. This is equivalent to the expressions `<+codebase.prTitle>` and `<+trigger.prTitle>`.

#### CI\REMOTE\URL/DRONE\REMOTE\URLDirect link to heading(ciremoteurldroneremoteurl)

Legacy variable provided for backward compatibility only. It is the same as .

#### CI\REPO/DRONE\REPODirect link to heading(cirepodronerepo)

Provides the full repository name \(account/organization namespace and repository name\) for the repo associated with the build, such as `octocat/hello-world`. By comparison, includes only the repo name and no namespace.

#### DRONE\REPO\BRANCHDirect link to heading(dronerepobranch)

Provides the name of the default branch for the repo associated with the build. This can be different from the build's target branch.

#### CI\REPO\LINK/DRONE\REPO\LINKDirect link to heading(cirepolinkdronerepolink)

Provides the standard repository link for the repo associated with the build, such as `https://github.com/octocat/hello-world`. It is equivalent to the expressions `<+codebase.repoUrl>` and `<+trigger.repoUrl>`.

`DRONE_REPO_LINK` is different from , which is formatted to clone the repo.

#### DRONE\REPO\NAMEDirect link to heading(dronereponame)

Provides only the name of the repo associated with the build, such as `hello-world` in `octocat/hello-world`. By comparison, includes both the account/organization namespace and repo name, and includes only the namespace.

#### DRONE\REPO\NAMESPACEDirect link to heading(dronereponamespace)

Provides only the account/organization namespace of the repo associated with the build, such as `octocat` in `octocat/hello-world`. By comparison, includes both the account/organization namespace and repo name, and includes only the repo name.

#### DRONE\REPO\OWNERDirect link to heading(dronerepoowner)

Duplicate of .

#### DRONE\REPO\PRIVATEDirect link to heading(dronerepoprivate)

A Boolean that indicates whether the repository is private or not.

If `true`, the repo is private.

If `false`, the repo is public.

It defaults to `true` for manual builds, regardless of actual privacy.

Similar to .

#### DRONE\REPO\SCMDirect link to heading(dronereposcm)

Identifies the SCM provider, such as `Github`.

#### DRONE\REPO\VISIBILITYDirect link to heading(dronerepovisibility)

Describes repo visibility as `public`, `private`, or `internal`.

It defaults to `private` for manual builds, regardless of actual visibility.

Similar to .

#### DRONE\SEMVERDirect link to heading(dronesemver)

Only applicable to tag builds. If the Git tag is a valid [semantic version](https://semver.org/) string, this value represents the tag as a valid semver string, such as `1.2.3-alpha.1`.

Harness CI also supports these `DRONE_SEMVER` variations:
- `DRONE_SEMVER_MAJOR`: Provides the major version number from the semver string, such as `1` in `1.2.3`.
- `DRONE_SEMVER_MINOR`: Provides the minor version number from the semver string, such as `2` in `1.2.3`.
- `DRONE_SEMVER_PATCH`: Provides the patch number from the semver string, such as `3` in `1.2.3`.
- `DRONE_SEMVER_PRERELEASE`: Provides the prelease value from the semver string, such as `alpha.1` in `1.2.3-alpha.1`.
- `DRONE_SEMVER_SHORT`: Provides the short version of the semver string with truncated labels and metadata,such as `1.2.3` in `1.2.3-alpha.1`.
- `DRONE_SEMVER_BUILD`: Provides the build from the semver string, such as `001` in `1.2.3+001`.
- `DRONE_SEMVER_ERROR`: Provides the semver parsing error if the tag is *not* a valid semver string.

#### DRONE\SOURCE\BRANCHDirect link to heading(dronesourcebranch)

For PR builds, this value provides the PR source branch. You can use this value along with to get the PR base and head branches.

For branch builds, this value can be the same as or .

For manual tag builds, this variable can be empty.

Depending on the build type, this value can be equivalent to the expressions `<+codebase.sourceBranch>` and `<+trigger.sourceBranch>`.

This variable is similar to and .

#### DRONE\TAGDirect link to heading(dronetag)

For tag builds, this is the tag associated with the build. It is equivalent to `<+codebase.tag>`.

#### DRONE\TARGET\BRANCHDirect link to heading(dronetargetbranch)

For branch builds and PR builds, this variable's value is the target branch for the build. You can use this value along with to get the PR base and head branches.

This can be equivalent to the expressions `<+codebase.targetBranch>` or `<+trigger.targetBranch>`.

### Timestamp variablesDirect link to heading(timestamp-variables)

These variables provide unix timestamps.
- `CI_BUILD_CREATED`/`DRONE_BUILD_CREATED`: The unix timestamp indicating the time the build object \(the execution instance\) was created.
- `CI_BUILD_FINISHED`/`DRONE_BUILD_FINISHED`: Provides the unix timestamp for when the build finished. However, a running build cannot have a finish timestamp, therefore, the system always sets this value to the same as `DRONE_BUILD_CREATED`.
- `CI_BUILD_STARTED`/`DRONE_BUILD_STARTED`: Provides the unix timestamp for when the build was started by the system. Equivalent to `<+pipeline.startTs>`, and the same as `DRONE_BUILD_CREATED`.
- `DRONE_STAGE_FINISHED`: Provides the unix timestamp for when the stage ends. However, a running stage cannot have a finish timestamp, therefore, the system always sets this value to the same as `DRONE_STAGE_STARTED`.
- `DRONE_STAGE_STARTED`: Provides the unix timestamp for when a stage started.

If the pipeline's first stage is a CI stage, all timestamps are the same.

### Lite-engine environment variablesDirect link to heading(lite-engine-environment-variables)

These variables are related to the lite-engine service.

#### HARNESS\WORKSPACE/DRONE\WORKSPACEDirect link to heading(harnessworkspacedroneworkspace)

The default path is `/harness`. This is where Harness clones the codebase, and it is the working directory for all steps in a stage. On macOS build infrastructure, the workspace is `/tmp/harness` because `/harness` is a protected system directory.

The `DRONE_WORKSPACE` environment variable doesn't exist in local runner build infrastructures.

#### \ID variablesDirect link to heading(id-variables)
- `HARNESS_ACCOUNT_ID`
- `HARNESS_BUILD_ID`/`DRONE_BUILD_NUMBER`
- `HARNESS_EXECUTION_ID`
- `HARNESS_ORG_ID`
- `HARNESS_PIPELINE_ID`
- `HARNESS_PROJECT_ID`
- `HARNESS_STAGE_ID`

For descriptions of these and other identifier variables, go to .

#### \SERVICE\ variablesDirect link to heading(service-variables)
- `DELEGATE_SERVICE_TOKEN`
- `DELEGATE_SERVICE_ENDPOINT`
- `DELEGATE_SERVICE_ID`
- `HARNESS_LOG_SERVICE_ENDPOINT`
- `HARNESS_LOG_SERVICE_TOKEN`
- `HARNESS_STO_SERVICE_ENDPOINT`: The URL for STO service.
- `HARNESS_STO_SERVICE_TOKEN`: Authentication for the STO service.
- `HARNESS_TI_SERVICE_ENDPOINT`: The URL for Test Intelligence service.
- `HARNESS_TI_SERVICE_TOKEN`: Authentication for the Test Intelligence service.
- `HARNESS_SSCA_SERVICE_ENDPOINT`: The URL for SCS service.
- `HARNESS_SSCA_SERVICE_TOKEN`: Authentication for the SCS service.

#### Other lite-engine variablesDirect link to heading(other-lite-engine-variables)
- `HARNESS_LOG_PREFIX`
- `HARNESS_SECRETS_LIST`
- `DRONE_NETRC_USERNAME`, `DRONE_NETRC_PASSWORD`, `DRON_NETRC_MACHINE`: [.netrc files store Git credentials](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/use-git-credentials-from-codebase-connector-in-ci-pipelines-run-step.md).

### Identifier and status variablesDirect link to heading(identifier-and-status-variables)

These variables provide identifiers, statuses, and other references for pipelines, builds, stages, and steps.

For commit SHAs and other codebase-related identifiers, go to and the [CI codebase variables reference](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md).

#### CIDirect link to heading(ci)

Identifies the build environment as CI.

Enable the feature flag, `CI_POPULATE_CI_VARIABLE` to ensure this variable is always `true` for all builds.

#### DRONEDirect link to heading(drone)

Identifies the build environment is CI. Always `true` for all builds.

#### CI\BUILD\LINK/DRONE\BUILD\LINKDirect link to heading(cibuildlinkdronebuildlink)

Provides a deep link to the Harness [build details](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md). This value is immutable. Equivalent to the expression `<+pipeline.executionUrl>`.

#### CI\BUILD\STATUS/DRONE\BUILD\STATUSDirect link to heading(cibuildstatusdronebuildstatus)

Provides the overall build status at a point in time. If the stages and steps were passing at that time, the build status defaults to `success`. At build initialization, this may be empty.

#### DRONE\FAILED\STAGESDirect link to heading(dronefailedstages)

Can provide a comma-separated list of failed stages at a point in time, if available.

#### DRONE\FAILED\STEPSDirect link to heading(dronefailedsteps)

Can provide a comma-separated list of failed steps at a point in time, if available.

#### DRONE\STAGE\KINDDirect link to heading(dronestagekind)

Always `pipeline`.

#### DRONE\STAGE\NAMEDirect link to heading(dronestagename)

The name of the stage that is running. Equivalent to `<+stage.name>`.

#### DRONE\STAGE\STATUSDirect link to heading(dronestagestatus)

Provides the overall pipeline status. If all steps up to the current time have passed, then the status is `success` or `true`. If any steps have failed, the status is `failed` or `false`.

#### DRONE\STEP\NAMEDirect link to heading(dronestepname)

The name of the currently-running step. Equivalent to `<+step.name>`.

#### DRONE\STEP\NUMBERDirect link to heading(dronestepnumber)

The numerical identifier of the currently-running step, if available.

#### HARNESS\ACCOUNT\IDDirect link to heading(harnessaccountid)

Your Harness account ID. Equivalent to `<+account.identifier>`.

#### HARNESS\BUILD\ID/CI\BUILD\NUMBER/DRONE\BUILD\NUMBERDirect link to heading(harnessbuildidcibuildnumberdronebuildnumber)

The incremental build ID for pipeline runs. This value is immutable. Equivalent to the expression `<+pipeline.sequenceId>`.

#### HARNESS\DELEGATE\IDDirect link to heading(harnessdelegateid)

Delegate identifier.

#### HARNESS\EXECUTION\IDDirect link to heading(harnessexecutionid)

A pipeline's immutable UUID. Equivalent to `<pipeline.executionId>`.

#### HARNESS\ORG\IDDirect link to heading(harnessorgid)

Your Harness organization ID. Equivalent to `<+org.identifier>`.

#### HARNESS\PIPELINE\IDDirect link to heading(harnesspipelineid)

A pipeline's identifier, usually based on the pipeline's name. Equivalent to `<+pipeline.identifier>`.

#### HARNESS\PROJECT\IDDirect link to heading(harnessprojectid)

The Harness project ID. Equivalent to `<+project.identifier>`.

#### HARNESS\STAGE\ID/DRONE\STAGE\NUMBERDirect link to heading(harnessstageiddronestagenumber)

The identifier for a stage. Equivalent to `<+stage.identifier>`.

#### HARNESS\USER\IDDirect link to heading(harnessuserid)

ID of the user that started the build.

### Infrastructure variablesDirect link to heading(infrastructure-variables)
- `HARNESS_INFRA`/`DRONE_STAGE_TYPE`: The stage build infrastructure type, such as `HOSTED_VM`, `KUBERNETES_DIRECT`, or `docker`.
- `PLATFORM`, `VERSION`, `DRONE_STAGE_OS`, and `DRONE_STAGE_MACHINE`: Build infrastructure platform and machine details.
- `DRONE_STAGE_ARCH`: Reports `Amd64` or `Arm64` for VM build infrastructures only.
- `DRONE_SYSTEM_HOST` and `DRONE_SYSTEM_HOSTNAME`: Provides the hostname used by the build infrastructure, such as `localhost`. Combine with `DRONE_SYSTEM_PROTO` to construct the server URL.
- `DRONE_SYSTEM_PROTO`: The protocol used by the build infrastructure, such as `https`. Combine with `DRONE_SYSTEM_HOST` to construct the server URL.

### Matrix strategy variablesDirect link to heading(matrix-strategy-variables)

These variables track [matrix strategies](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md).
- `HARNESS_NODE_INDEX`: Provides the index of a parallel run within a matrix strategy. Ranges from `0` to `parallelism -1`.
- `HARNESS_NODE_TOTAL`: Provides the total number of elements in a matrix strategy. Equivalent to the value of `parallelism` in the pipeline's YAML.
- `HARNESS_STAGE_INDEX`: Matrix index within a stage.
- `HARNESS_STAGE_TOTAL`: Total elements in a matrix within a stage.
- `HARNESS_STEP_INDEX`: Matrix index within a step.
- `HARNESS_STEP_TOTAL`: Total elements in a matrix within a step.

### Other variablesDirect link to heading(other-variables)

Other environment variables might existing in your pipelines depending on the build infrastructure, build tools, specific steps used, and other configurations, for example:
- `AGENT_TOOLSDIRECTORY`
- `ANDROID_HOME`
- `ANT_HOME`
- `BUILD_PURPOSE`
- `CHROME_BIN`
- `GCP_BAZEL_CACHE_CRED_PATH`
- `GCP_KEY`
- `GRADLE_HOME`
- `HOME`: Working directory home path, such as `/home/harness`.
- `JAVA_HOME`
- `JDK`
- `JFROG_PASSWORD`
- `JFROG_USERNAME`
- `LANG`
- `PATH`
- `PLUGIN_ARTIFACT_FILE`: Harness uses this to show links on the [Artifacts tab](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md).
- `PLUGIN_PIPELINE`
- `PWD`: Print working directory.
- `SHELL`
- `SHLVL`
- `SSH_CLIENT`
- `SSH_CONNECTION`
- `USER`: The root or default user ID relative to the build. Not the same as .
- `XDG_CONFIG_HOME`

#### DRONE\OUTPUTDirect link to heading(droneoutput)

As an environment variable, `DRONE_OUTPUT` is the path to a `DRONE_OUTPUT.env` file where Plugin steps can write output variables. This is not supported by all plugins or build infrastructures. For more information, go to .

### Unsupported variablesDirect link to heading(unsupported-variables)

These variables are not supported because they are not applicable or incompatible with Harness CI.
- `DRONE_BUILD_PARENT`: This variable is not applicable because it is for the Drone-specific *promotions* feature.
- `DRONE_CALVER_SHORT`, `DRONE_CALVER_MAJOR_MINOR`, `DRONE_CALVER_MAJOR`, `DRONE_CALVER_MINOR`, `DRONE_CALVER_MICRO`, `DRONE_CALVER_MODIFIER`: Harness CI supports `DRONE_CALVER`, but not it's variations.
- `DRONE_DEPLOY_TO`: This variable is not applicable because it is for continuous delivery in Drone.
- `DRONE_ENV`: Not supported for all builds.
- `DRONE_STAGE_VARIANT`: This variable is not supported because it is optional and only applies to ARM architectures.
- `DRONE_STAGE_DEPENDS_ON`
- `DRONE_SYSTEM_VERSION`: This variable is not applicable because it describes the Drone server version.

| [Previous Debug with SSH](../../../../continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/debug-mode.md) | [Next CI Articles & FAQs](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes environment variables you might encounter when using Harness CI. These variables contain information about the build, such as how the build started, codebase information, build infrastructure, step identifiers, and more. These are pipeline runtime environment variables, and they are available to all stages and steps in the pipeline.

This reference focuses on Harness CI-specific environment variables prefixed by `CI_`, `HARNESS_`, and `DRONE_`. However, additional environment variables can be present based on your build infrastructure, build tools, specific steps used, and other pipeline configuration possibilities. You can use a `printenv` command in a [Run step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to get a list of environment variables for a specific stage.