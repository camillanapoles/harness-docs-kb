---
title: "create-and-configure-a-codebase"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md
depth: 5
in_degree: 20
out_degree: 11
images_b64: 0
---
## Configure the default codebaseDirect link to heading(configure-the-default-codebase)

When you add a **Build** stage to a CI pipeline, you specify where your build code is stored. This becomes the pipeline's *default codebase*.
1. In the Pipeline Studio, select **Add Stage**, and then select **Build**.
2. Enter a **Stage Name**. **Description** and **Tags** are optional.
3. Make sure **Clone Codebase** is enabled. This tells Harness to clone the codebase into the build environment before running the steps in the stage. Clone runs containerless by default on all infrastructure types in CI 3.0.
4. Configure your codebase connection.
  - To clone a repo from the [Harness Code Repository module](../../../../../code-repository/index.md), select **Harness Code Repository**, and then select the repo to clone.
  - To clone a repo from a third-party Git provider, select **Third-party Git provider**, select the relevant [code repo connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories.md), and enter the name of the repo to clone, if **Repository Name** is not automatically populated.
5. Select **Set Up Stage**.

If you need to change the connector or other default codebase settings, go to . If you don't want every stage to clone the default codebase, go to . You can also [clone multiple repositories in a stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md).

YAML example: Default codebase configuration

```
pipeline:
 name: tutorial example
 id: tutorial_example
 clone:
  connector: account.YOUR_CODEBASE_CONNECTOR
  enabled: true
  ref:
   type: branch
   name: main
```
YAML example: Harness Code Repository codebase configuration

This configuration is for repositories in the [Harness Code Repository module](../../../../../code-repository/index.md).

```
pipeline:
 name: tutorial example
 id: tutorial_example
 clone:
  repo: YOUR_HARNESS_CODE_REPO_NAME
  enabled: true
  ref:
   type: branch
   name: main
```
## Disable Clone Codebase for specific stagesDirect link to heading(disable-clone-codebase-for-specific-stages)

After defining the default codebase in the first Build stage, when you add subsequent stages to the pipeline, you can disable **Clone Codebase** for individual stages. You can also disable cloning the default codebase, if necessary.

You might disable **Clone Codebase** if the codebase is not needed for the stage's operations, or you need to use specific `git clone` arguments \(such as to [clone a subdirectory instead of an entire repo](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-subdirectory.md)\). You can also [clone multiple code repos in a pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md).

In the Visual editor, you can disable **Clone Codebase** in the stage's **Overview** tab.

In the YAML editor, set `clone.enabled` to `false` in the stage.

For more information about Build stage settings, go to [CI Build stage settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).

## Edit the default codebase configurationDirect link to heading(edit-the-default-codebase-configuration)

To edit a pipeline's default codebase configuration, select **Codebase** on the right side panel of the Pipeline Studio's Visual editor.

To edit a pipeline's default codebase configuration in the YAML editor, edit the `clone` section. For example:

In addition to changing the **Connector** \(`connector`\) or **Repository Name** \(`repo`\), you can edit the following **Advanced** settings.

## DepthDirect link to heading(depth)

The number of commits to fetch when the pipeline clones the codebase repo.

The default depth varies by build and trigger type:
- For manually-triggered branch and tag builds, the default depth is `50`. This means each `git clone` operation fetches the 50 most recent commits.
- For manually-triggered PR builds and all auto-triggered builds \(such as webhook triggers\), the default depth is `0`. This means each `git clone` operation fetches all commits from the relevant branch.

For more information, go to the [git clone documentation](https://git-scm.com/docs/git-clone).

## Pull Request Clone StrategyDirect link to heading(pull-request-clone-strategy)

When a build is triggered by a pull request, this setting determines the branch to use for the artifact after the repo is cloned. Set with `strategy:` in the native `clone:` block.

Value

`merge` \(default\)

Merges the PR branch into the target branch before building. Guarantees the artifact includes all commits from both branches, but fails if the merge fails.

`source-branch`

Builds from the latest commit on the PR branch. Faster and less likely to fail, but may not include recent commits from the target branch.

## Clone DirectoryDirect link to heading(clone-directory)

An optional target path in the pipeline workspace where you want to clone the repo.

You can't specify `/harness/` as a target directory for a **Git Clone** step because this folder is reserved for the **Build** stage's codebase. You can specify **Shared Paths** in your [CI Build stage settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md) to share data across steps in your **Build** stage.

**MACOS WORKSPACE PATH**

On Harness macOS build infrastructure, `/harness` is a protected system directory. The workspace is `/tmp/harness` instead \(`/tmp/harness` is a symlink to `/private/tmp/harness`; both paths work\). If you use macOS infrastructure, specify clone directory paths using either the full macOS workspace path \(for example, `/tmp/harness/my-repo`\) or a relative path \(for example, `./my-repo`\). For more information, go to .

## Persist Credentials \(Optional\)Direct link to heading(persist-credentials-optional)

When selected, Harness persists the Git credentials used during the clone step so they remain available for subsequent steps in the same build.

This is useful when:
- You need to run Git commands \(for example, fetching submodules, tagging, or pushing commits\) after the clone step.
- You’re using a private Harness Code Repository or authenticated third-party repository, and you want to avoid re-authenticating in every step.

The persisted credentials remain available only within the scope of the build environment \(container or VM\) for the duration of the build. They are not stored or reused after the build completes.

## Fetch TagsDirect link to heading(fetch-tags)

Determines whether to fetch all tags when performing a shallow clone \(depth > 0\). Setting this to `true` is equivalent to adding the `--tags` flag.

## Download LFS FilesDirect link to heading(download-lfs-files)

The [Git Large File Storage \(LFS\)](https://git-lfs.com/) client is an extension for versioning large files, such as audio, video, datasets, and graphics.

Set **Download LFS Files** to `true` to download Git-LFS files. Default is `false`.

## Sparse CheckoutDirect link to heading(sparse-checkout)

Do a sparse checkout on given patterns. The subset of files is chosen by providing a list of directories in cone mode. Refer to [git documentation](https://git-scm.com/docs/git-sparse-checkout#_internalscone_pattern_set) for more details.

## Include SubmodulesDirect link to heading(include-submodules)

Determines whether to include submodules in the clone. Default is `false`. Set to `true` to include submodules or recursive to clone submodules recursively.

## Pre Fetch CommandDirect link to heading(pre-fetch-command)

Specify any additional Git commands to run before fetching the code. Use `pre-fetch:` in the native `clone:` block \(or `pre_fetch:` as a string in the explicit clone template's `with:` block\).

This could be used, for example, to set additional LFS configurations or clone specific submodules. For example,

**Example: Partial clone**

[Git partial clone](https://git-scm.com/docs/partial-clone) downloads commit and tree objects upfront but defers blob \(file content\) downloads until those files are accessed. The full commit history is available for `git log` with no extra network calls. Operations that read file content, such as `git blame`, `git show`, and the checkout step performed by `git bisect`, trigger on-demand blob downloads as the files they touch are accessed. The initial fetch size for large repositories is reduced.

Partial clone works with the [Harness Code Repository module](../../../../../code-repository/index.md) and any third-party Git provider that supports the partial clone protocol \(GitHub, GitLab, Bitbucket, and others\).

To enable partial clone, set `depth: 0` so the clone is not shallow, then add a `pre-fetch:` command that runs `git fetch` with a `--filter` flag:

`depth: 0` is required. If `depth` is greater than `0`, the clone is shallow, and combining a shallow clone with a partial-clone filter is not supported and may produce unexpected results.

The expression `<+codebase.branch>` resolves to the codebase branch at runtime. You can also use a literal branch name such as `main` or `master`. For pull request triggers, `<+codebase.branch>` resolves to the source branch of the PR. If you need to fetch from the target branch instead, use `<+codebase.targetBranch>`.

You can substitute any `--filter` value that Git supports. For example:
- **Defer all blobs:** `git fetch --filter=blob:none origin <+codebase.branch>` downloads no blobs upfront and fetches each one on first access.
- **Defer large blobs only:** `git fetch --filter=blob:limit=100k origin <+codebase.branch>` downloads blobs smaller than 100 KB upfront and defers the rest.

Go to the [`git rev-list --filter` reference](https://git-scm.com/docs/git-rev-list#Documentation/git-rev-list.txt---filterltfilter-specgt) to review all supported filter values.

To verify that partial clone is active inside a build step, add a **Run** step that prints the following Git configuration values:

Combine partial clone with [sparse checkout](https://git-scm.com/docs/git-sparse-checkout) to limit which directories are materialized in the working tree. This further reduces disk usage when only a subset of the repository is needed for the build.

Blobs that were not fetched upfront are downloaded on demand the first time they are accessed, for example by `git checkout`, `git show`, or `git blame`.

Partial clone filter is ignored or produces errors when depth is greater than 0

Set depth to 0. Shallow clones \(depth > 0\) are incompatible with partial clone filters. Remove the depth setting or set it explicitly to 0, then re-run the pipeline.

**Example: Conditional Git clean and reset**

When you run builds on persistent workspaces, for example a on a self-managed build infrastructure that retains the cloned repository across executions, you may want to control whether each run discards untracked files or resets the working tree back to the remote branch. You can drive this behavior from `pre-fetch:` using pipeline variables and conditional expressions, so a single pipeline supports both warm and clean runs without editing the pipeline structure.

Declare two string pipeline variables and reference them in `pre-fetch:` with the ternary operator. If the variable resolves to the literal string `"TRUE"`, the prefetch phase runs the corresponding Git command. Otherwise, it runs `git --version` as a no-op so the expression remains valid.

**Behavior:**
- `cleanVar == "TRUE"`**:** Runs `git clean -fdx`, which removes all untracked files and directories, including ignored files. Use this to remove build artifacts and restore a clean working tree.
- `resetVar == "TRUE"`**:** Runs `git fetch origin <branch>` followed by `git reset --hard origin/<branch>`, which moves the local branch pointer to the remote tip and discards any local commits or uncommitted changes.
- **Neither variable set to**`"TRUE"`**:** Both expressions resolve to `git --version`, which leaves the existing workspace untouched.

**Important callouts:**
- **Case-sensitive matching:** The comparison is strict string matching. Only the literal value `TRUE` triggers the command. Values such as `true`, `True`, or `1` are treated as false.
- **Independent toggles:** `cleanVar` and `resetVar` are evaluated separately. You can enable one, both, or neither per execution.
- **Runtime overrides:** Because the variables use `<+input>.default(...)`, you can override `cleanVar`, `resetVar`, or `branch` at runtime from the **Run Pipeline** form or from a [trigger](../../../../../harness-platform/new-experience/harness-platform-resources/triggers/triggers-overview.md), or pin them through an input set.
- **No-op fallback:** The `git --version` placeholder is required so the ternary expression always produces a valid command line when the condition is false.

## Insecure \(skip SSL verification\)Direct link to heading(ssl-verify)

Set `insecure: true` to skip SSL certificate verification during the clone. Default is `false` \(certificates are verified\). Only set this if you have a known certificate issue and accept the risk.

If you want to use self-signed certificates in a Kubernetes cluster build infrastructure, go to [Configure a Kubernetes Build Farm to use Self-Signed Certificates](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/51a93bdb20.md)

## Set Container ResourcesDirect link to heading(set-container-resources)

Set maximum resource limits for the containers that clone the codebase at runtime:
- **Limit Memory:** The maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number using the suffixes `G` or `M`. You can also use the power-of-two equivalents `Gi` and `Mi`. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed; for example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. For more information, go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes).

## Troubleshoot codebasesDirect link to heading(troubleshoot-codebases)

Go to the [Harness CI Knowledge Base](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for common questions and issues related to codebases, such as:
For information about branch protection and status checks for codebases associated with Harness CI pipelines, go to [SCM status checks](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/scm-status-checks.md).

| [Previous Configure Codebases](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration.md) | [Next Git Clone Step in CI](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md) |

Last updated 6 days ago

Was this helpful?
```
- name: build
 id: build
 clone:
  enabled: false
```
```
pipeline:
 name: tutorial example
 id: tutorial_example
 clone:
  connector: account.YOUR_CODEBASE_CONNECTOR
  enabled: true
  ref:
   type: branch
   name: main
  depth: 0
  strategy: merge
  insecure: false
```
```
git config lfs.fetchexclude ".jpg"
```
```bash
clone:
 connector: account.YOUR_CODEBASE_CONNECTOR
 enabled: true
 ref:
  type: branch
  name: main
 depth: 0
 pre-fetch: git fetch --filter=blob:none origin <+codebase.branch>
```
```bash
git config --get remote.origin.promisor       # expected: true
git config --get remote.origin.partialclonefilter  # expected: your filter value, for example blob:none
git rev-parse --is-shallow-repository        # expected: false
```
```bash
clone:
 connector: account.YOUR_CODEBASE_CONNECTOR
 enabled: true
 ref:
  type: branch
  name: main
 pre-fetch: |-
  <+<+pipeline.variables.cleanVar>=="TRUE"?"git clean -fdx":"git --version">
  <+<+pipeline.variables.resetVar>=="TRUE"?"git fetch origin <+pipeline.variables.branch> && git reset --hard origin/<+pipeline.variables.branch>":"git --version">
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

CI pipelines clone a Git repository at the start of each build stage. You configure the repository, connector, and clone behavior once at the pipeline level, and every stage inherits it automatically. This topic explains the pipeline-level codebase configuration and its advanced settings.

This topic assumes you have an understanding of the [CI pipeline creation process](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).