---
title: "ci-windows"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-windows.md
depth: 3
in_degree: 2
out_degree: 17
images_b64: 0
---
### Specify architectureDirect link to heading(specify-architecture)

```
stages:
 - stage:
   name: build
   identifier: build
   type: CI
   spec:
    cloneCodebase: true
    platform:
     os: Windows
     arch: Amd64
    runtime:
     type: Cloud
     spec: {}
```
There are several self-managed build infrastructure options. This example uses a Kubernetes cluster build infrastructure. Go to [Run Windows builds in a Kubernetes cluster build infrastructure](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/run-windows-builds-in-a-kubernetes-build-infrastructure.md) for instructions and important information.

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
      connectorRef: YOUR_K8S_CLUSTER_CONNECTOR_ID
      namespace: YOUR_K8S_NAMESPACE
      automountServiceAccountToken: true
      nodeSelector:
       kubernetes.io/os: windows
      os: Windows
```
### Install dependenciesDirect link to heading(install-dependencies)

Harness Cloud runners include pre-installed libraries and tools, and you can use [Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install additional dependencies or additional versions. Go to for details about pre-installed tools and versions.

```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   shell: Powershell
   command: |-
    dotnet add package Newtonsoft.json --version 12.0.1
```
You can use [Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install dependencies.

```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:7.0
   shell: Powershell
   command: |-
    dotnet add package Newtonsoft.json --version 12.0.1
```
### Cache dependenciesDirect link to heading(cache-dependencies)

Add caching to your Build stage.

Cache your Windows app dependencies with [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md). Add caching to your `stage.spec` and specify the `paths` to cache:

You can use built-in steps to:
- [Save and Restore Cache from S3](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
- [Save and Restore Cache from GCS](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)

YAML example: Save and restore cache steps

Here is an example of a pipeline with **Save Cache to S3** and **Restore Cache from S3** steps.

### Build and run testsDirect link to heading(build-and-run-tests)

Add [Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to build and run your tests.

For some languages, you can leverage Harness' [Test Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) feature to reduce unit test time.

Harness CI also supports [test splitting \(parallelism\)](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) for both **Run** and **Test** steps.

#### Visualize test resultsDirect link to heading(visualize-test-results)

You can [view test results](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) on the **Tests** tab of your pipeline executions. Harness supports JUnit XML and TRX test report formats. TRX reports are automatically converted to JUnit XML.

For your pipeline to produce test reports, you need to modify the **Run** step that runs your tests. Make sure the `command` generates test reports and add the `reports` specification.

For .NET projects, you can generate TRX reports natively using `dotnet test -l:trx` without needing a converter. If your test tool does not produce JUnit XML or TRX formatted reports by default, you can use a converter to output compatible JUnit XML reports, such as [NUnit to JUnit](https://github.com/nunit/nunit-transforms/tree/master/nunit3-junit) or [.NET trx2JUnit](https://github.com/gfoidl/trx2junit).

### Install Visual StudioDirect link to heading(install-visual-studio)

Visual Studio 2019 Enterprise is pre-installed on Hosted Cloud runners. Go to for details about all available tools and versions.

You can use a **Run** step to install a different version or edition of Visual Studio.

If not already included on your build machine, you can specify a container image that has the necessary binaries or use a **Run** step to install Visual Studio.

### Specify shellDirect link to heading(specify-shell)

In steps that allow you to supply your own commands, such as and , you specify the `shell` in the step's settings.

Several shell binaries are pre-installed on Hosted Cloud runners, including Bash and PowerShell. Go to for details about all available tools and versions.

You can also use **Run** steps to install different shell tools into the build environment, or specify a container image that has the necessary binaries for the command you want to run.

### Setup .NET SDKDirect link to heading(setup-net-sdk)

Go to the [C\# \(.NET Core\) guide](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-dotnet.md) for details about building and testing .NET with Harness CI, including how to setup different versions of the .NET SDK.

### Full pipeline examplesDirect link to heading(full-pipeline-examples)

The following full pipeline examples are based on the partial examples above.

If you copy this example, replace the placeholder values with appropriate values for your and repository name. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

If you copy this example, replace the placeholder values with appropriate values for your , [Kubernetes cluster connector](../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md), Kubernetes namespace, and repository name. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

### TroubleshootingDirect link to heading(troubleshooting)

The build fails with a missing build tool or SDK error

Confirm the Windows VM or Kubernetes build infrastructure image includes the Visual Studio Build Tools or .NET SDK version your project requires, and install any missing components in a setup step.

Test results do not appear in the Tests tab

Confirm the test runner writes JUnit XML or TRX output, convert TRX results if needed, and point the Run step `reports` specification at the correct output path.

### Next stepsDirect link to heading(next-steps)

Now that you have created a pipeline that builds and tests a Windows app, you could:
- Create [triggers](../../../harness-platform/use-harness-platform/triggers.md) to automatically run your pipeline.
- Add steps to [build and upload artifacts](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md).
- Add a step to [build and push an image to a Docker registry](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md).

| [Previous Java](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-java.md) | [Next NodeJS](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-nodejs.md) |

Last updated 1 month ago

Was this helpful?
```
- stage:
  spec:
   caching:
    enabled: true
    key: cache-{{ checksum "packages.lock.json" }}
    paths:
     - C:\%LocalAppData%\NuGet\Cache
   sharedPaths:
    - C:\%LocalAppData%\NuGet\Cache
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
           - C:\%LocalAppData%\NuGet\Cache
          archiveFormat: Tar
```
```bash
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   shell: Powershell
   command: |-
    dotnet restore
    dotnet build --no-restore
    dotnet test C:\path\to\project.tests.csproj --no-build --verbosity normal
```
```bash
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:6.0
   shell: Powershell
   command: |-
    dotnet restore
    dotnet build --no-restore
    dotnet test C:\path\to\project.tests.csproj --no-build --verbosity normal
```
```bash
- step:
  type: Run
  identifier: install_converter
  name: install converter
  spec:
   shell: Powershell
   command: |-
    dotnet tool install -g trx2junit
    export PATH="C:\Users\USER.dotnet\tools"
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   shell: Powershell
   command: |-
    dotnet restore
    dotnet build
    dotnet test C:\path\to\project.tests.csproj --no-build --verbosity normal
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
   shell: Powershell
   command: |-
    dotnet tool install -g trx2junit
    export PATH="C:\Users\USER.dotnet\tools"
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:6.0
   shell: Powershell
   command: |-
    dotnet restore
    dotnet build
    dotnet test C:\path\to\project.tests.csproj --no-build --verbosity normal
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
  identifier: install_vs2022
  name: install vs2022
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/windows/servercore:ltsc2019
   shell: Powershell
   command: |-
    winget install --id Microsoft.VisualStudio.2022.Enterprise
```
```bash
- step:
  type: Run
  identifier: install_vs2022
  name: install vs2022
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/windows/servercore:ltsc2019
   shell: Powershell
   command: |-
    winget install --id Microsoft.VisualStudio.2019.Enterprise
```
```
- step:
  type: Run
  identifier: dotnet restore
  name: dotnet restore
  spec:
   shell: Powershell ## Set to Bash, Powershell, Pwsh (PowerShell Core), Python, or Sh.
   command: |- ## Enter your script as you would in a command line shell.
    dotnet restore
```
```
- step:
  type: Run
  identifier: build_dotnet_app
  name: Build DotNet App
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: mcr.microsoft.com/dotnet/sdk:6.0
   shell: Powershell ## Set to Bash, Powershell, Pwsh (PowerShell Core), Python, or Sh.
   command: |- ## Enter your script as you would in a command line shell.
    dotnet restore
```
```bash
pipeline:
 name: default
 identifier: default
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
 stages:
  - stage:
    name: build and test
    identifier: build_and_test
    type: CI
    spec:
     cloneCodebase: true
     caching:
      enabled: true
      key: cache-{{ checksum "packages.lock.json" }}
      paths:
       - C:\%LocalAppData%\NuGet\Cache
     execution:
      steps:
       - step:
         type: Run
         identifier: dependencies
         name: Dependencies
         spec:
          shell: Powershell
          command: |-
           dotnet add package Newtonsoft.json --version 12.0.1
       - step:
         type: Run
         identifier: install_converter
         name: install converter
         spec:
          shell: Powershell
          command: |-
           dotnet tool install -g trx2junit
           export PATH="C:\Users\USER.dotnet\tools"
       - step:
         type: Run
         identifier: build_dotnet_app
         name: Build DotNet App
         spec:
          shell: Powershell
          command: |-
           dotnet restore
           dotnet build
           dotnet test C:\path\to\project.tests.csproj --no-build --verbosity normal
           trx2junit results.trx
          reports:
           type: JUnit
           spec:
            paths:
             - results.xml
     sharedPaths:
      - C:\%LocalAppData%\NuGet\Cache
     platform:
      os: Windows
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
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
    name: build and test
    identifier: build_and_test
    type: CI
    spec:
     cloneCodebase: true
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
         identifier: dependencies
         name: Dependencies
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: mcr.microsoft.com/dotnet/sdk:7.0
          shell: Powershell
          command: |-
           dotnet add package Newtonsoft.json --version 12.0.1
       - step:
         type: Run
         identifier: install_converter
         name: install converter
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: mcr.microsoft.com/dotnet/sdk:6.0
          shell: Powershell
          command: |-
           dotnet tool install -g trx2junit
           export PATH="C:\Users\USER.dotnet\tools"
       - step:
         type: Run
         identifier: build_dotnet_app
         name: Build DotNet App
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: mcr.microsoft.com/dotnet/sdk:6.0
          shell: Powershell
          command: |-
           dotnet restore
           dotnet build
           dotnet test C:\path\to\project.tests.csproj --no-build --verbosity normal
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
           - C:\%LocalAppData%\NuGet\Cache
          archiveFormat: Tar
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_K8S_CLUSTER_CONNECTOR_ID
       namespace: YOUR_K8S_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector:
        kubernetes.io/os: windows
       os: Windows
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can build and test a [Microsoft Windows](https://learn.microsoft.com/en-us/windows/apps/get-started/?tabs=net-maui%2Ccpp-win32) application using a Windows platform on [Harness Cloud](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) or a [self-managed Kubernetes cluster](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/run-windows-builds-in-a-kubernetes-build-infrastructure.md) build infrastructure.

This guide assumes you have [created a Harness CI pipeline](../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).