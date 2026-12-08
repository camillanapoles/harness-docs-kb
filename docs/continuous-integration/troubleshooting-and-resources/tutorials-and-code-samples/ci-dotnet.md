---
title: "ci-dotnet"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-dotnet.md
depth: 3
in_degree: 3
out_degree: 17
images_b64: 0
---
### Specify architectureDirect link to heading(specify-architecture)

You can use a Linux or Windows platform to build and test C\# \(.NET Core\) apps. These examples use Linux build infrastructure.

```
stages:
 - stage:
   name: build
   identifier: build
   type: CI
   spec:
    cloneCodebase: true
    platform:
     os: Linux
     arch: Amd64 ## Can be Amd64 or Arm64
    runtime:
     type: Cloud
     spec: {}
```
There are several self-managed build infrastructure options. This example uses a [Kubernetes cluster build infrastructure](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md).

```
stages:
 - stage:
   name: build
   identifier: build
   description: ""
   type: CI
   spec:
    cloneCodebase: true
    infrastructure:
     type: KubernetesDirect
     spec:
      connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
      namespace: YOUR_NAMESPACE
      automountServiceAccountToken: true
      nodeSelector: {}
      os: Linux
```
### Install dependenciesDirect link to heading(install-dependencies)

The .NET Core SDK and other .NET libraries are pre-installed on Harness Cloud runners. Go to for details about all available tools and versions. You can use [Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install additional dependencies or run `dotnet restore`.

You can use [Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install dependencies or run commands such as `dotnet restore`.

### Cache dependenciesDirect link to heading(cache-dependencies)

Add caching to your Build \(`CI`\) stage.

Cache your .NET dependencies with [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

Add caching to your `stage.spec`:

You can use built-in steps to:
- [Save and Restore Cache from S3](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
- [Save and Restore Cache from GCS](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)

YAML example: Save and restore cache steps

Here is an example of a pipeline with **Save Cache to S3** and **Restore Cache from S3** steps.

### Build and run testsDirect link to heading(build-and-run-tests)

Add [Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to build and run your tests.

#### Visualize test resultsDirect link to heading(visualize-test-results)

You can [view test results](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) on the **Tests** tab of your pipeline executions. Harness supports JUnit XML and TRX test report formats.

For .NET projects, you can generate TRX reports natively using `dotnet test -l:trx` without needing a converter. Alternatively, you can use a converter to output JUnit XML reports, such as [NUnit to JUnit](https://github.com/nunit/nunit-transforms/tree/master/nunit3-junit) or [.NET trx2JUnit](https://github.com/gfoidl/trx2junit).

For your pipeline to produce test reports, you need to modify the **Run** step that runs your tests. Make sure the `command` generates test reports and add the `reports` specification.

#### Run tests with Test IntelligenceDirect link to heading(run-tests-with-test-intelligence)

[Test Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) is available for C\# \(.NET Core\); however, it is behind the feature flag `TI_DOTNET`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

With this feature flag enabled, you can use **Run Tests** steps to [run unit tests with Test Intelligence on C\# codebases](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md).

#### Test splittingDirect link to heading(test-splitting)

Harness CI supports [test splitting \(parallelism\)](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) for both **Run** and **Run Tests** steps.

### Specify versionDirect link to heading(specify-version)

The .NET SDK is pre-installed on Hosted Cloud runners. Go to for details about all available tools and versions.

If you need a specific .NET Core SDK version that is not already installed, you can use a **Run** step to install it.

Install one .NET SDK versionInstall multiple .NET SDK versions
1. Add the [matrix looping strategy](../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) configuration to your stage.
1. Reference the matrix variable in your steps.

Specify the desired [.NET SDK image](https://mcr.microsoft.com/en-us/product/dotnet/framework/sdk/tags) tag in your steps. There is no need for a separate install step when using Docker.

Use one .NET SDK version

On Windows platforms, you might also need to [install Microsoft Build Tools into the container](https://learn.microsoft.com/en-us/visualstudio/install/build-tools-container?view=vs-2019).

Use multiple .NET SDK versions
1. Reference the matrix variable in the `image` field of your steps.

### Full pipeline examplesDirect link to heading(full-pipeline-examples)

The following full pipeline examples are based on the partial examples above.

If you copy this example, replace the placeholder values with appropriate values for your and repository name. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

YAML example

If you copy this example, replace the placeholder values with appropriate values for your , [Kubernetes cluster connector](../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md), Kubernetes namespace, and repository name. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

YAML example

### TroubleshootingDirect link to heading(troubleshooting)

The build fails with a missing NuGet package error

Run `dotnet restore` before the build step, and cache the NuGet package directory so dependencies resolve on every run.

Test results do not appear in the Tests tab

Confirm `dotnet test` writes TRX or JUnit XML output, convert TRX results with a tool such as `trx2junit` if needed, and point the Run step `reports` specification at the converted file.

### Next stepsDirect link to heading(next-steps)

Now that you have created a pipeline that builds and tests a C\# \(.NET Core\) app, you could:
- Create [triggers](../../../harness-platform/use-harness-platform/triggers.md) to automatically run your pipeline.
- Add steps to [build and upload artifacts](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md).
- Add a step to [build and push an image to a Docker registry](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md).

| [Previous C/C\+\+](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-c.md) | [Next Go](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-golang.md) |

Last updated 1 month ago

Was this helpful?
```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   shell: Sh
   command: |-
    dotnet add package Newtonsoft.json --version 12.0.1
```
```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:7.0
   command: |-
    dotnet add package Newtonsoft.json --version 12.0.1
```
```
- stage:
  spec:
   caching:
    enabled: true
    key: cache-{{ checksum "packages.lock.json" }}
    paths:
     - "~/.local/share/NuGet/cache"
   sharedPaths:
    - ~/.local/share/NuGet/cache
```
```
      steps:
       - step:
         type: RestoreCacheS3
         name: Restore Cache From S3
         identifier: Restore_Cache_From_S3
         spec:
          connectorRef: YOUR_AWS_CONNECTOR_ID
          region: us-east-1
          bucket: YOUR_S3_BUCKET
          key: cache-{{ checksum "packages.lock.json" }}
          archiveFormat: Tar
       - step:
         type: Run
         ...
       - step:
         type: BuildAndPushDockerRegistry
         ...
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: YOUR_AWS_CONNECTOR_ID
          region: us-east-1
          bucket: YOUR_S3_BUCKET
          key: cache-{{ checksum "packages.lock.json" }}
          sourcePaths:
           - ~/.local/share/NuGet/cache
          archiveFormat: Tar
```
```bash
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   shell: Sh
   command: |-
    dotnet restore
    dotnet build --no-restore
    dotnet test --no-build --verbosity normal
```
```bash
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:6.0
   shell: Sh
   command: |-
    dotnet restore
    dotnet build --no-restore
    dotnet test --no-build --verbosity normal
```
```bash
- step:
  type: Run
  identifier: install_converter
  name: install converter
  spec:
   shell: Sh
   command: |-
    dotnet tool install -g trx2junit
    export PATH="$PATH:/root/.dotnet/tools"
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   shell: Sh
   command: |-
    dotnet restore
    dotnet build
    dotnet test --no-build --verbosity normal
    trx2junit results.trx
   reports:
    type: JUnit
    spec:
     paths:
      - results.xml
```
```bash
- step:
  type: Run
  identifier: install_converter
  name: install converter
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:6.0
   shell: Sh
   command: |-
    dotnet tool install -g trx2junit
    export PATH="$PATH:/root/.dotnet/tools"
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:6.0
   shell: Sh
   command: |-
    dotnet restore
    dotnet build
    dotnet test --no-build --verbosity normal
    trx2junit results.trx
   reports:
    type: JUnit
    spec:
     paths:
      - results.xml
```
```bash
- step:
  type: RunTests
  identifier: runTestsWithIntelligence
  name: runTestsWithIntelligence
  spec:
   language: Csharp
   buildEnvironment: Core
   frameworkVersion: "6.0"
   buildTool: Dotnet
   args: --no-build --verbosity normal ## Equivalent to 'dotnet test --no-build --verbosity normal' in a Run step or shell.
   namespaces: aw,fc
   runOnlySelectedTests: true
   preCommand: |-
    dotnet tool install -g trx2junit
    export PATH="$PATH:/root/.dotnet/tools"
    dotnet restore
    dotnet build
   postCommand: trx2junit results.trx
   reports:
    type: JUnit
    spec:
     paths:
      - results.xml
```
```bash
- step:
  type: RunTests
  identifier: runTestsWithIntelligence
  name: runTestsWithIntelligence
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:6.0
   language: Csharp
   buildEnvironment: Core
   frameworkVersion: "6.0"
   buildTool: Dotnet
   args: --no-build --verbosity normal ## Equivalent to 'dotnet test --no-build --verbosity normal' in a Run step or shell.
   namespaces: aw,fc
   runOnlySelectedTests: true
   preCommand: |-
    dotnet tool install -g trx2junit
    export PATH="$PATH:/root/.dotnet/tools"
    dotnet restore
    dotnet build
   postCommand: trx2junit results.trx
   reports:
    type: JUnit
    spec:
     paths:
      - results.xml
```
```bash
- step:
  type: Run
  name: Install dotnet
  identifier: install_dotnet
  spec:
   shell: Sh
   command: |-
    curl -fsSL https://dot.net/v1/dotnet-install.sh | bash -s -- --channel 8.0
    export DOTNET_WORKSPACE=$HOME/.dotnet
    export PATH=$DOTNET_WORKSPACE:$PATH
    dotnet --info
```
```
strategy:
 matrix:
  dotnetVersion:
   - "8.0"
   - "6.0"
```
```bash
- step:
  type: Run
  name: Install dotnet
  identifier: install_dotnet
  spec:
   shell: Sh
   command: |-
    curl -fsSL https://dot.net/v1/dotnet-install.sh | bash -s -- --channel <+matrix.dotnetVersion>
    export DOTNET_WORKSPACE=$HOME/.dotnet
    export PATH=$DOTNET_WORKSPACE:$PATH
    dotnet --info
```
```bash
- step:
  type: Run
  name: dotnet version
  identifier: dotnet_version
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:7.0
   shell: Sh
   command: |-
    dotnet --info
```
```
- stage:
  strategy:
   matrix:
    dotnetVersion:
     - 7.0
     - 6.0
```
```bash
- step:
  type: Run
  name: dotnet Version
  identifier: dotnet_version
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:<+stage.matrix.dotnetVersion>
   shell: Sh
   command: |-
    dotnet --info
```
```bash
pipeline:
 name: default
 identifier: default
 projectIdentifier: default
 orgIdentifier: default
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
 tags: {}
 stages:
  - stage:
    name: build
    identifier: build
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     caching:
      enabled: true
      key: cache-{{ checksum "packages.lock.json" }}
      paths:
       - "~/.local/share/NuGet/cache"
     execution:
      steps:
       - step:
         type: Run
         identifier: dependencies
         name: Dependencies
         spec:
          shell: Sh
          command: |-
           dotnet add package Newtonsoft.json --version 12.0.1
       - step:
         type: Run
         identifier: install_converter
         name: install converter
         spec:
          shell: Sh
          command: |-
           dotnet tool install -g trx2junit
           export PATH="$PATH:/root/.dotnet/tools"
       - step:
         type: Run
         identifier: build_dotnet_app
         name: Build DotNet App
         spec:
          shell: Sh
          command: |-
           dotnet restore
           dotnet build
           dotnet test --no-build --verbosity normal
           trx2junit results.trx
          reports:
           type: JUnit
           spec:
            paths:
             - results.xml
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     sharedPaths:
      - ~/.local/share/NuGet/cache
```
```bash
pipeline:
 name: default
 identifier: default
 projectIdentifier: default
 orgIdentifier: default
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
 tags: {}
 stages:
  - stage:
    name: build
    identifier: build
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
       namespace: YOUR_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
     execution:
      steps:
       - step:
         type: RestoreCacheS3
         name: Restore Cache From S3
         identifier: Restore_Cache_From_S3
         spec:
          connectorRef: YOUR_AWS_CONNECTOR_ID
          region: us-east-1
          bucket: YOUR_S3_BUCKET
          key: cache-{{ checksum "packages.lock.json" }}
          archiveFormat: Tar
       - step:
         type: Run
         name: dotnet version
         identifier: dotnet_version
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: mcr.microsoft.com/dotnet/sdk:7.0
          shell: Sh
          command: |-
           dotnet --info
       - step:
         type: Run
         identifier: dependencies
         name: Dependencies
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: mcr.microsoft.com/dotnet/sdk:7.0
          command: |-
           dotnet add package Newtonsoft.json -- version 12.0.1
       - step:
         type: Run
         identifier: install_converter
         name: install converter
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: mcr.microsoft.com/dotnet/sdk:7.0
          shell: Sh
          command: |-
           dotnet tool install -g trx2junit
           export PATH="$PATH:/root/.dotnet/tools"
       - step:
         type: Run
         identifier: build_dotnet_app
         name: Build DotNet App
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: mcr.microsoft.com/dotnet/sdk:7.0
          shell: Sh
          command: |-
           dotnet restore
           dotnet build
           dotnet test --no-build --verbosity normal
           trx2junit results.trx
          reports:
           type: JUnit
           spec:
            paths:
             - results.xml
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: YOUR_AWS_CONNECTOR_ID
          region: us-east-1
          bucket: YOUR_S3_BUCKET
          key: cache-{{ checksum "packages.lock.json" }}
          sourcePaths:
           - ~/.local/share/NuGet/cache
          archiveFormat: Tar
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can build and test a [C\#](https://learn.microsoft.com/en-us/dotnet/csharp/tour-of-csharp/) and [.NET Core](https://learn.microsoft.com/en-us/dotnet/core/introduction) application using a Linux or Windows platform on [Harness Cloud](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) or a [self-managed Kubernetes cluster](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) build infrastructure.

This guide assumes you have [created a Harness CI pipeline](../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).