---
title: "git-clone-step"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md
depth: 5
in_degree: 4
out_degree: 12
images_b64: 0
---
### Step settingsDirect link to heading(step-settings)

The **Git Clone** step has the following settings. Depending on the stage's build infrastructure, some settings might be unavailable.

#### Name, ID, and descriptionDirect link to heading(name-id-and-description)

Enter a **Name** summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier Reference](../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id**.

The **Description** is an optional text string.

#### ConnectorDirect link to heading(connector)

If you are using [Harness Code Repository \(Code\)](../../../../../code-repository/new-to-harness-code/overview.md), you do not need to configure a connector.

For a third-party Git provider, select a connector for the source control provider hosting the code repo that the step clones.

The following topics explain how to create code repo connectors:
- Azure Repos: [Connect to Azure Repos](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-azure-repos-connector.md)
- Bitbucket: [Bitbucket connector settings reference](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/bitbucket-connector-settings-reference.md)
- GitHub: [GitHub connector settings reference](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/git-hub-connector-settings-reference.md)
- GitLab: [GitLab Connector Settings Reference](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/git-lab-connector-settings-reference.md)
- Other Git providers:
 - [Git connector settings reference](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/git-connector-settings-reference.md)
 - [Add a Git connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md)

You must have delegate version 25.02.85201 and onwards in order to use a connector with an SSH credential that uses a passphrase with Kubernetes build infrastructure. For any earlier delegate version, this will not work.

#### Repository nameDirect link to heading(repository-name)

If the connector's **Repository** is set in , then **Repository Name** is automatically populated based on the repository defined in the connector's configuration.

If the connector's **Repository** is not set, then you must specify the name of the code repo that you want to clone into the pipeline workspace.

#### Build type, branch name, and tag nameDirect link to heading(build-type-branch-name-and-tag-name)

For **Build Type**, select **Git Branch** if you want the step to clone code from a specific branch within the repo, or select **Git Tag** if you want the step to clone code from a specific commit tag. Based on your selection, specify a **Branch Name** or **Tag Name**.

You can use [fixed values, runtime input, or variable expressions](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-inputs.md) for the branch and tag names. For example, you can enter `<+input>` for the branch or tag name to supply a branch or tag name at runtime. You could also use expressions to match the pipeline's [codebase](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) branch or tag so that, for example, the pipeline and the Git Clone step both pull code from the same environment, such as `production` when a production build runs or `development` when a development build runs.

This setting applies only to the repo specified in this **Git Clone** step. It is separate from the `codebase` object for the pipeline's **Build** stage. If you want this **Git Clone** step's repo to use the same branch or commit as the primary codebase, specify either `<+codebase.branch>` or `<+codebase.tag>` for **Branch Name** or **Tag Name**. These expressions pull runtime input from the pipeline; for example, if the pipeline's primary codebase uses the `development` branch, then the **Git Clone** step clones the `development` branch from its repo. For more information, go to the [CI codebase variables reference](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md).

#### Clone directoryDirect link to heading(clone-directory)

An optional target path in the pipeline workspace where you want to clone the repo.

You cannot specify `/harness/` as a target directory for a **Git Clone** step because this folder is reserved for the **Build** stage's [codebase](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md). You can specify **Shared Paths** in your [CI Build stage settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md) to share data across steps in your **Build** stage.

**macOS workspace path**

On Harness macOS build infrastructure, `/harness` is a protected system directory. The workspace is `/tmp/harness` instead \(`/tmp/harness` is a symlink to `/private/tmp/harness`; both paths work\). If you use macOS infrastructure, specify clone directory paths using either the full macOS workspace path \(for example, `/tmp/harness/my-repo`\) or a relative path \(for example, `./my-repo`\). For more information, go to .

### Additional configurationDirect link to heading(additional-configuration)

The following settings are available when you click **Additional Configuration**.

#### PrivilegedDirect link to heading(privileged)

When this setting is enabled, Harness will run all containers with the Docker `--privileged` flag enabled. This option is disabled by default.

This option grants the container elevated privileges within the underlying host environment. This means that the container has access to all Linux kernel capabilities and devices, similar to running processes outside the container. It effectively removes the isolation provided by the container runtime and can potentially pose security risks if not used carefully.

#### DepthDirect link to heading(depth)

The number of commits to fetch when the step clones the repo.

The default depth varies by build and trigger type:
- For manually-triggered branch and tag builds, the default depth is `50`. This means each `git clone` operation fetches the 50 most recent commits.
- For manually-triggered PR builds and all auto-triggered builds \(such as webhook triggers\), the default depth is `0`. This means each `git clone` operation fetches all commits from the relevant branch.

For more information, go to the [git clone documentation](https://git-scm.com/docs/git-clone).

#### Fetch TagsDirect link to heading(fetch-tags)

Determines whether to fetch all tags when performing a shallow clone \(depth > 0\). Setting this to `true` is equivalent to adding the `--tags` flag.

#### Pull request clone strategyDirect link to heading(pull-request-clone-strategy)

When a build is triggered by a pull request, this setting determines the branch to use for the artifact after the repo is cloned.

If this is set to **Merge Commit** \(which is the default setting\), the pipeline tries to merge the pull request branch with the target branch before building the artifact. This guarantees that the artifact includes all commits in both the pull request and the target branch. The disadvantage is that this can take more time and result in build failures: If the merge fails, then the build fails.

If this is set to **Source Branch**, the pipeline builds the artifact from the latest commit in the pull request branch. This can be faster and less likely to result in build failures; however, it might not include some commits in the target branch.

#### Download LFS filesDirect link to heading(download-lfs-files)

The [Git Large File Storage \(LFS\)](https://git-lfs.com/) client is an extension for versioning large files, such as audio, video, datasets, and graphics. Set **Download LFS Files** to `true` to download Git-LFS files. Default is `false`.

#### Sparse CheckoutDirect link to heading(sparse-checkout)

Do a sparse checkout on given patterns. The subset of files is chosen by providing a list of directories in cone mode. Refer to [git documentation](https://git-scm.com/docs/git-sparse-checkout#_internalscone_pattern_set) for more details.

#### Include SubmodulesDirect link to heading(include-submodules)

Determines whether to include submodules in the clone. Default is `false`. Set to `true` to include submodules or recursive to clone submodules recursively.

#### Pre-fetch commandDirect link to heading(pre-fetch-command)

Specify any additional Git commands to run before fetching the code. This field is for Git commands only; separate each command with a new line.

This could be used, for example, to set additional LFS configurations or clone specific submodules. For example,

**Example: Partial clone**

[Git partial clone](https://git-scm.com/docs/partial-clone) downloads commit and tree objects upfront but defers blob \(file content\) downloads until those files are accessed. The full commit history is available for `git log` with no extra network calls. Operations that read file content, such as `git blame`, `git show`, and the checkout step performed by `git bisect`, trigger on-demand blob downloads as the files they touch are accessed. The initial fetch size for large repositories is reduced.

Partial clone works with the [Harness Code Repository module](../../../../../code-repository/index.md) and any third-party Git provider that supports the partial clone protocol \(GitHub, GitLab, Bitbucket, and others\).

To enable partial clone, set `depth: 0` so the clone is not shallow, then add a `preFetchCommand` that runs `git fetch` with a `--filter` flag:

`depth: 0` is required. If `depth` is greater than `0`, the clone is shallow, and combining a shallow clone with a partial-clone filter is not supported and may produce unexpected results.

The expression `<+codebase.branch>` resolves to the pipeline codebase branch at runtime. You can also use a literal branch name such as `main` or `master`. For pull request triggers, `<+codebase.branch>` resolves to the source branch of the PR. If you need to fetch from the target branch instead, use `<+codebase.targetBranch>`.

You can substitute any `--filter` value that Git supports. For example:
- **Defer all blobs:** `git fetch --filter=blob:none origin <+codebase.branch>` downloads no blobs upfront and fetches each one on first access.
- **Defer large blobs only:** `git fetch --filter=blob:limit=100k origin <+codebase.branch>` downloads blobs smaller than 100 KB upfront and defers the rest.

Go to the [`git rev-list --filter` reference](https://git-scm.com/docs/git-rev-list#Documentation/git-rev-list.txt---filterltfilter-specgt) to review all supported filter values.

To verify that partial clone is active after the **Git Clone** step, add a **Run** step that prints the following Git configuration values from inside the cloned directory:

Combine partial clone with [sparse checkout](https://git-scm.com/docs/git-sparse-checkout) to limit which directories are materialized in the working tree. This further reduces disk usage when only a subset of the repository is needed for the build.

Blobs that were not fetched upfront are downloaded on demand the first time they are accessed, for example by `git checkout`, `git show`, or `git blame`.

Partial clone filter is ignored or produces errors when depth is greater than 0

Set depth to 0. Shallow clones \(depth > 0\) are incompatible with partial clone filters. Remove the depth setting or set it explicitly to 0, then re-run the pipeline.

**Example: Conditional Git clean and reset**

When you run builds on persistent workspaces, for example a on a self-managed build infrastructure that retains the cloned repository across executions, you may want to control whether each run discards untracked files or resets the working tree back to the remote branch. You can drive this behavior from `preFetchCommand` using pipeline variables and conditional expressions, so a single pipeline supports both warm and clean runs without editing the pipeline structure.

Declare two string pipeline variables and reference them in `preFetchCommand` with the ternary operator. If the variable resolves to the literal string `"TRUE"`, the prefetch phase runs the corresponding Git command. Otherwise, it runs `git --version` as a no-op so the expression remains valid.

Declare the supporting pipeline variables alongside your other pipeline-level variables:

**Behavior:**
- `cleanVar == "TRUE"`**:** Runs `git clean -fdx`, which removes all untracked files and directories, including ignored files. Use this to remove build artifacts and restore a clean working tree.
- `resetVar == "TRUE"`**:** Runs `git fetch origin <branch>` followed by `git reset --hard origin/<branch>`, which moves the local branch pointer to the remote tip and discards any local commits or uncommitted changes.
- **Neither variable set to**`"TRUE"`**:** Both expressions resolve to `git --version`, which leaves the existing workspace untouched.

**Important callouts:**
- **Case-sensitive matching:** The comparison is strict string matching. Only the literal value `TRUE` triggers the command. Values such as `true`, `True`, or `1` are treated as false.
- **Independent toggles:** `cleanVar` and `resetVar` are evaluated separately. You can enable one, both, or neither per execution.
- **Runtime overrides:** Because the variables use `<+input>.default(...)`, you can override `cleanVar`, `resetVar`, or `branch` at runtime from the **Run Pipeline** form or from a [trigger](../../../../../harness-platform/new-experience/harness-platform-resources/triggers/triggers-overview.md), or pin them through an input set.
- **No-op fallback:** The `git --version` placeholder is required so the ternary expression always produces a valid command line when the condition is false.

#### SSL verificationDirect link to heading(ssl-verify)

If **True**, which is the default value, the pipeline verifies your Git SSL certificates. The build fails if the certificate check fails. Set this to **False** only if you have a known issue with the certificate and you are willing to run your builds anyway.

If you want to use self-signed certificates in a Kubernetes Cluster build infrastructure, go to [Configure a Kubernetes Build Farm to use Self-Signed Certificates](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/51a93bdb20.md)

#### Run as userDirect link to heading(run-as-user)

This setting is available for Kubernetes cluster build infrastructures only.

All Git clone steps, including the default clone codebase step and any additional **Git Clone** steps, use user 1000 by default for Kubernetes.

If necessary, you can specify, in **Run as User**, a user ID to use to run all processes in the pod if running in containers. For more information, go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod).

Specifying **Run as User** at the step level overrides **Run as User** in the , if you had also specified it there.

#### Set container resourcesDirect link to heading(set-container-resources)

Set maximum resource limits for the resources used by the container at runtime:
- **Limit Memory:** The maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number using the suffixes `G` or `M`. You can also use the power-of-two equivalents `Gi` and `Mi`. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed; for example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. For more information, go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes).

#### TimeoutDirect link to heading(timeout)

Set the timeout limit for the step. Once the timeout limit is reached, the step fails and pipeline execution continues. To set skip conditions or failure handling for steps, go to:
- [Step Skip Condition settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md)
- [Step Failure Strategy settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md)

### TroubleshootingDirect link to heading(troubleshooting)

#### SSH-keyscan timeoutDirect link to heading(ssh-keyscan-timeout)
- If your uses SSH authentication, you can add a `PLUGIN_SSH_KEYSCAN_TIMEOUT` [stage variable](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to override the `ssh-keyscan` command's timeout limit \(the default is `5s`\). Stage variables are configured in stage settings, not step settings.

#### Parallel container-less Git Clone steps are not supportedDirect link to heading(parallel-container-less-git-clone-steps-are-not-supported)

Harness CI does not support container-less Git Clone steps in parallel. This can cause intermittent build failures. Run Git Clone steps in sequence when using container-less build infrastructure.

| [Previous Configure codebase](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) | [Next Clone multiple code repos in one pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md) |

Last updated 5 days ago

Was this helpful?
```
git config lfs.fetchexclude ".jpg"
```
```bash
- step:
  type: GitClone
  name: clone repo
  identifier: clone_repo
  spec:
   connectorRef: YOUR_CONNECTOR_ID
   build:
    type: branch
    spec:
     branch: <+codebase.branch>
   depth: 0
   preFetchCommand: git fetch --filter=blob:none origin <+codebase.branch>
```
```bash
git config --get remote.origin.promisor       # expected: true
git config --get remote.origin.partialclonefilter  # expected: your filter value, for example blob:none
git rev-parse --is-shallow-repository        # expected: false
```
```bash
- step:
  type: GitClone
  name: clone repo
  identifier: clone_repo
  spec:
   connectorRef: YOUR_CONNECTOR_ID
   build:
    type: branch
    spec:
     branch: <+codebase.branch>
   preFetchCommand: |-
    <+<+pipeline.variables.cleanVar>=="TRUE"?"git clean -fdx":"git --version">
    <+<+pipeline.variables.resetVar>=="TRUE"?"git fetch origin <+pipeline.variables.branch> && git reset --hard origin/<+pipeline.variables.branch>":"git --version">
```
```
variables:
 - name: cleanVar
  type: String
  value: <+input>.default(TRUE)
 - name: resetVar
  type: String
  value: <+input>.default(TRUE)
 - name: branch
  type: String
  value: <+input>.default(<+codebase.branch>)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes how to use the **Git Clone** step included in Harness Continuous Integration \(CI\) pipelines. The **Git Clone** step clones a repository into the CI stage's workspace. In addition to the pipeline's default [clone codebase](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md), you can use **Git Clone**, **Run**, and **Plugin** steps to clone additional code repos into the pipeline's workspace.

For example, assume the default codebase is a repo that contains app code files, and the Dockerfile necessary to build the app image is in a different repo. You can use a **Git Clone** or **Run** step to clone the second repo into the workspace. Then, you can use a **Build and Push** step to build and push an image using files from both repos.

In VM runners and cloud infrastructure, the step to clone your codebase runs in a container by default. Enable the `CI_GIT_CLONE_CONTAINERLESS` feature flag to run it on the host. This speeds up cloning on Windows by eliminating image download time. Go to to understand this limitation.

Add a **Git Clone** step to clone a second repo into the pipeline's workspace.

```
       - step:
         type: GitClone
         name: clone second repo
         identifier: clone_second_repo
         spec:
          connectorRef: account.git2
          build:
           type: branch
           spec:
            branch: main
```