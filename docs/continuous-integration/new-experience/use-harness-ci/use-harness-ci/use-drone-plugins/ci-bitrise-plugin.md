---
title: "ci-bitrise-plugin"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/ci-bitrise-plugin.md
depth: 5
in_degree: 5
out_degree: 7
images_b64: 0
---
## Bitrise step usage exampleDirect link to heading(bitrise-step-usage-example)

In the following YAML example, a Harness **Bitrise** step runs the [Android Build Bitrise step](https://bitrise.io/integrations/steps/android-build). It calls the source repo \([bitrise-steplib/bitrise-step-android-build](https://github.com/bitrise-steplib/bitrise-step-android-build)\) and provides configuration parameters as described in the [Android Build README](https://github.com/bitrise-steplib/bitrise-step-android-build#android-build).

```
       - step:
         type: Bitrise
         name: bitrise android build
         identifier: bitrise_android_build
         spec:
          uses: github.com/bitrise-steplib/bitrise-step-android-build.git
          with:
           variant: 'debug'
           build_type: 'apk'
```
## Bitrise step settings and specificationsDirect link to heading(bitrise-step-settings-and-specifications)

Add a `Bitrise` step to your pipeline, for example:

The `spec` parameters define which Bitrise Step to use, the Bitrise Step inputs, and the environment variables that you want to pass in. These are configured according to the Bitrise Step's usage specifications.
- `uses:` Specify the Bitrise Steps's source repo, such as `github.com/bitrise-steplib/bitrise-step-android-build.git`.
- `with:` If required by the Bitrise Step, provide a mapping of key-value pairs representing inputs, such as `build_type: 'apk'`. For more information, go to .
- `env:` If required by the Bitrise Step, provide a mapping of environment variables to pass in. For more information, go to .

If you already configured Bitrise Steps elsewhere, you can .

You can use [expressions](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-inputs.md) in the `with` and `env` settings. For example, `credentials: <+stage.variables.[TOKEN_SECRET]>` uses an expression referencing a [stage variable](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md).

In the Visual editor, add the **Bitrise plugin** step to your pipeline's **Build** stage, and then populate the settings. **Name** and **Uses** are required. Refer to each Bitrise Step's documentation for information about **Settings** and **Environment Variables**.

### NameDirect link to heading(name)

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier Reference](../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id**.

The **Description** is optional.

### UsesDirect link to heading(uses)

Specify the repo of the Bitrise Step that you want to use, for example `github.com/bitrise-steplib/bitrise-step-android-build.git`.

### SettingsDirect link to heading(settings)

If required by the Bitrise Step, add key-value pairs representing inputs, such as `build_type: 'apk'`. Refer to your chosen Bitrise Step's usage specifications for details about specific inputs available for the Bitrise Step that you want to use.
- Settings keys can be supplied as fixed values or runtime input, and values can be supplied as fixed values, runtime input, or expressions. For more information, go to [Fixed values, runtime inputs, and expressions](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-inputs.md).
- In the Visual editor, there are separate fields for keys and values. For example, to specify `build_type: 'apk'` in the Visual editor, you would enter `build_type` in the key field and `apk` in the value field.

### Environment VariablesDirect link to heading(environment-variables)

If required by the Bitrise Step, add key-value pairs representing environment variables that you want to pass to the Bitrise Step, such as `GITHUB_TOKEN: <+secrets.getValue("github_pat")>`.

These are *incoming* environment variables that you are passing to the Bitrise Workflow Step. These are separate from *outgoing* environment variables that might be produced by the Bitrise Step you are using. Refer to your chosen Bitrise Step's usage specifications for details about specific environment variables relevant to the Bitrise Step that you want to use.
- You can use [fixed values, runtime inputs, or expressions](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-inputs.md) for environment variable values. For example, `<+stage.variables.[TOKEN_SECRET]>` is a variable expression [stage variable](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md).
- In the Visual editor, there are separate fields for keys and values. For example, to specify `GITHUB_TOKEN: <+secrets.getValue("github_pat")>` in the Visual editor, you would enter `GITHUB_TOKEN` in the key field and `<+secrets.getValue("github_pat")>` in the value field.

**Empty environment variables**

Currently, support for empty environment variables in CI pipelines is behind the feature flag `CI_USE_LESS_STRICT_EVALUATION_FOR_MAP_VARS`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

If your Bitrise Step requires an empty environment variable, you must contact [Harness Support](mailto:support@harness.io) to enable an that allows empty environment variables in CI pipelines.

### TimeoutDirect link to heading(timeout)

You can set the timeout limit for the step. Once the timeout limit is reached, the step fails and pipeline execution continues. To set skip conditions or failure handling for steps, go to:
- [Step Skip Condition settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md)
- [Step Failure Strategy settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md)

## Transfer Bitrise steps into Harness CIDirect link to heading(transfer-bitrise-steps-into-harness-ci)

If you already configured Bitrise Workflow Steps elsewhere, the Bitrise `inputs` mapping is equivalent to the Harness Bitrise plugin step's `spec: with:` mapping. The following table compares Bitrise `inputs` specification with the equivalent Harness `with` specification.

Bitrise `inputs`

Harness `with`

`inputs: - variant: debug - build_type: apk`

`yaml with: variant: 'debug' build_type: 'apk'`

## Support for Bitrise steps on VM and local runner build infrastructureDirect link to heading(support-for-bitrise-steps-on-vm-and-local-runner-build-infrastructure)

### Prerequisites for self-managed VM infrastructureDirect link to heading(prerequisites-for-self-managed-vm-infrastructure)

To support Bitrise steps in your self-managed VM infrastructure, your build VMs must include a few additional tools at runtime.

These tools are required for the GitHub Actions/Bitrise runners embedded within the Harness build process.

**Required tools**

Ensure that all build VMs \(those provisioned by your runner\) include:
- nodejs version 16 or higher
- python3 \(with python pointing to python3\)
- golang
- A correctly set HOME environment variable

These are prerequisites for the Bitrise step runtimes and are not automatically installed by Harness.

**Recommended: Install via user\_data script**

To automate provisioning of these tools, you can inject setup commands through the runner’s `user_data` in your `pool.yml`.

Here’s an example for Linux-based VMs:

This script:
- Initializes the `HOME` variable for login shells
- Installs the required language runtimes and tooling
- Prepares the VM to run GitHub Actions and Bitrise step definitions reliably

**MINIMUM DELEGATE VERSION**

To use Bitrise step types in Harness CI, your Harness Delegate must be version 863 or later.

Go to for details.

### Prerequisites for local runnerDirect link to heading(prerequisites-for-local-runner)

Starting with **v0.1.19**, local runners support **Bitrise** and **GitHub Action steps**.

To use this feature, make sure:
- You are using **runner version v0.1.19 or later**.
- The **feature flag** `CI_ENABLE_PLUGIN_OUTPUT_SECRETS` is **enabled**.
- The machine has **access to github.com**, since the runner downloads additional binaries during execution.

| [Previous Plugin step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) | [Next Integrate Jira in a CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/ci-jira-int-plugin.md) |

Last updated 5 days ago

Was this helpful?
```bash
user_data: |
 #cloud-config
 runcmd:
  - 'sed -i "1s|^|HOME=/home/ubuntu\n|" /etc/environment'
  - 'curl -fsSL https://deb.nodesource.com/setup_16.x | sudo -E bash -'
  - 'sudo apt install -y python3 python-is-python3 nodejs golang'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

With the **Bitrise plugin** step \(also called the **Bitrise** step\), you can use [Bitrise Workflow Steps](https://bitrise.io/integrations/steps) in your Harness CI pipelines. For more information about plugins in CI pipelines, go to [Explore plugins](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/explore-ci-plugins.md).

Currently, the **Bitrise plugin** step is supported for Harness Cloud build infrastructure only. For other build infrastructures, you can run [Bitrise Workflow Steps](https://bitrise.io/integrations/steps) in a Run step or write a custom plugin.