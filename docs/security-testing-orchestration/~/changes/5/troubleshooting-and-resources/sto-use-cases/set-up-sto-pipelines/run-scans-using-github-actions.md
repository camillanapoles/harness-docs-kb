---
title: "run-scans-using-github-actions"
path: /security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/run-scans-using-github-actions.md
depth: 7
in_degree: 6
out_degree: 7
images_b64: 1
---
#### Important notes for using GitHub Action and Drone Plugin steps in STODirect link to heading(important-notes-for-using-github-action-and-drone-plugin-steps-in-sto)
- You can run GitHub Action security scans in both STO-only pipelines and integrated CI/STO pipelines.
- You can run scans using [GitHub Action steps](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/ci-github-action-step.md) and [Plugin steps](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/run-a-git-hub-action-in-cie.md).
- The type of step to use depends on your build infrastructure. For Harness Cloud infrastructures, use Action steps. For Kubernetes infrastructures, you can use Action or Plugin steps.
- [GitHub](https://docs.github.com/en/actions/learn-github-actions/understanding-github-actions#the-components-of-github-actions) and [Harness](../../../../../../../harness-platform/new-to-harness-platform/overview.md) use slightly different terminologies for similar concepts:
 - GitHub **workflow** = Harness **pipeline**
 - GitHub **job** = Harness **Stage**
 - GitHub **step** = Harness **step**
![][img-1]
- Harness recommends that you output your scan results to a data file in [SARIF format](https://docs.github.com/en/code-security/code-scanning/integrating-with-code-scanning/sarif-support-for-code-scanning). You can then use a [Custom Ingestion step](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md) to ingest the results into your pipeline.
For a description of the end-to-end workflow, go to [Ingest SARIF scan results](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/ingest-sarif-data.md).
- As described below, you need to translate settings from the GitHub Action YAML to the Harness pipeline YAML. It is good practice to configure these settings in the YAML editor.

#### Example workflows for using GitHub Action and Drone Plugin steps in STODirect link to heading(example-workflows-for-using-github-action-and-drone-plugin-steps-in-sto)
1. Open the CI or STO pipeline where you want to run the action, then go to the Build or Security stage where you want to run the action.
2. Click **Add Step** and then add a **GitHub Action plugin** step.
3. Use **Settings** to specify the Github Action you want to use and to pass variables and attributes required by the Action.
For information about the settings to set, go to the external scanner documentation.
For a complete description of how to set up a GitHub Action step, go to [Use the GitHub Action step](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/ci-github-action-step.md).
Key
Description
Value format
Value example
`uses`
Specify the Action's repo, along with a branch or tag.
`[repo]@[tag]`
`ajinabraham/njsscan-action@master`
`with`
Provide a map of key-value pairs representing settings required by the action itself. At a minimum, make sure you configure the action to publish results in SARIF format.
`key: value`
`args: . --sarif --output result.sarif || true`
`env`
Specify a map of environment variables to pass to the Action. For example, you might need to pass an access token to scan a private repository.
`key: value`
`GITHUB_TOKEN: <+secrets.getValue("github_pat")>`
4. Add a [**Custom Ingest**](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md) step and set it up to ingest the data file.

**Example setup**

This example uses the [njsscan action](https://github.com/ajinabraham/njsscan-action) to scan a container. As noted in the [Github Code Scanning SARIF upload](https://github.com/ajinabraham/njsscan-action) snippet, you can configure the `args` value to output the scan results to a SARIF file:

Given this, you would set up the Action step in your Harness pipeline like this. You can then set up a CustomIngest step to ingest the `trivy-results.sarif` file that gets generated.

YAML pipeline example

If you copy this example, replace the placeholder values with appropriate values for your project, organization, and connector.
1. Open the CI or STO pipeline where you want to run the action, then go to the Build or Security stage where you want to run the action.
2. Click **Add Step** and then add a **Plugin** step.
3. For **Container Registry**, select a container registry connector that has Docker Hub access.
4. In the **Image** field, enter the name of the GitHub Actions Drone Plugin image: `plugins/github-actions`.
5. Use **Settings** to specify the Github Action you want to use and to pass variables and attributes required by the Action.
For information about how to set up the specific action, go to the external scanner documentation.
For a complete description of how to set up a GitHub Action Plugin step, go to [Use the GitHub Actions Drone plugin](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/run-a-git-hub-action-in-cie.md).
Key
Description
Value format
Value example
`uses`
Specify the Action's repo, along with a branch or tag.
`[repo]@[tag]`
`ajinabraham/njsscan-action@master`
`with`
Provide a map of key-value pairs representing settings required by the GitHub Action itself. This example configures the Action to output a data file in SARIF format.
`key: value`
`args: . --sarif --output result.sarif || true`
`env`
Specify a map of environment variables to pass to the Action. For example, you might need to pass an access token to scan a private repository.
`key: value`
`GITHUB_TOKEN: <+secrets.getValue("github_pat")>`
6. Add a [**Custom Ingest**](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md) step and set it up to ingest the data file.

YAML pipeline example

If you copy this example, replace the placeholder values with appropriate values for your project, organization, and connectors.

| [Previous\(STO/CI licenses\) Create a build-scan-push pipeline](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/build-scan-push-workflows/build-scan-push-sto-ci.md) | [Next Scan Java binaries](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/java-scans.md) |

Last updated 1 month ago

Was this helpful?
```perl
name: njsscan
on:
 push:
  branches: [ master ]
 pull_request:
  branches: [ master ]
jobs:
 njsscan:
  runs-on: ubuntu-latest
  name: njsscan code scanning
  steps:
  - name: Checkout the code
   uses: actions/checkout@v2
  - name: nodejsscan scan
   id: njsscan
   uses: ajinabraham/njsscan-action@master
   # ARGUMENTS THAT SPECIFY THE SARIF OUTPUT FILE
   with:
    args: '. --sarif --output results.sarif || true'
  - name: Upload njsscan report
   uses: github/codeql-action/upload-sarif@v2
   with:
    sarif_file: results.sarif
```
```bash
- step:
  type: Action
  name: njsscan
  identifier: njsscan
  spec:
   uses: ajinabraham/njsscan-action@master
   # ARGUMENTS THAT SPECIFY THE SARIF OUTPUT FILE
   with:
    args: . --sarif --output result.sarif || true
```
```bash
pipeline:
 projectIdentifier: YOUR_PROJECT_ID
 orgIdentifier: YOUR_HARNESS_ORG_ID
 tags: {}
 identifier: nodejs_repo_scan
 name: nodejs_repo_scan
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: https://github.com/OWASP/NodeGoat
    build: <+input>
 stages:
  - stage:
    name: njsscan
    identifier: njsscan
    type: CI
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: Action
         name: njsscan
         identifier: njsscan
         spec:
          uses: ajinabraham/njsscan-action@master
          with:
           args: . --sarif --output result.sarif || true
       - step:
         type: CustomIngest
         name: CustomIngest_1
         identifier: CustomIngest_1
         spec:
          mode: ingestion
          config: default
          target:
           name: nodegoat
           type: repository
           variant: develop
          advanced:
           log:
            level: info
          ingestion:
           file: /harness/result.sarif
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     sharedPaths:
      - /shared/scan_results/
```
```bash
      steps:
       - step:
         type: Plugin
         name: Plugin_1
         identifier: Plugin_1
         spec:
          connectorRef: YOUR_CONTAINER_IMAGE_REGISTRY_CONNECTOR_ID
          image: plugins/github-actions
          privileged: true
          settings:
           uses: ajinabraham/njsscan-action@master
           # ARGUMENTS THAT SPECIFY THE SARIF OUTPUT FILE
           with:
            args: . --sarif --output result.sarif || true
```
```bash
pipeline:
 projectIdentifier: YOUR_PROJECT_ID
 orgIdentifier: YOUR_HARNESS_ORG_ID
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: https://github.com/OWASP/NodeGoat
    build: <+input>
 stages:
  - stage:
    name: njsscan
    identifier: checkmarxone
    type: CI
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: Plugin
         name: Plugin_1
         identifier: Plugin_1
         spec:
          connectorRef: YOUR_CONTAINER_IMAGE_REGISTRY_CONNECTOR_ID
          image: plugins/github-actions
          privileged: true
          settings:
           uses: ajinabraham/njsscan-action@master
           with:
            args: . --sarif --output result.sarif || true
       - step:
         type: CustomIngest
         name: CustomIngest_plugin
         identifier: CustomIngest_2
         spec:
          mode: ingestion
          config: default
          target:
           name: nodegoat
           type: repository
           variant: develop
          advanced:
           log:
            level: info
          privileged: true
          ingestion:
           file: /harness/result.sarif
     sharedPaths:
      - /shared/scan_results/
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
       namespace: YOUR_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
 identifier: njsscan_example
 name: njsscan_example
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[GitHub Actions](https://docs.github.com/en/actions/learn-github-actions/understanding-github-actions) is a GitHub feature that enables you to automate various event-driven activities, such as security scanning, in GitHub. This topic describes how to run GitHub Action scans and ingest the results into your Harness pipelines.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
