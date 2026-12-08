---
title: "ci-golang"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-golang.md
depth: 3
in_degree: 2
out_degree: 16
images_b64: 0
---
### Install dependenciesDirect link to heading(install-dependencies)

If necessary, add a [Run step](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install any dependencies.

```
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   shell: Sh
   command: |-
    go get example.com/my-go-module
```
```
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: golang:latest
   command: |-
    go get example.com/my-go-module
```
### Cache dependenciesDirect link to heading(cache-dependencies)

Add caching to your stage.

Cache your Go module dependencies with [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

Add `caching.enabled.true` to your `stage.spec`:

```
- stage:
  spec:
   caching:
    enabled: true
```
You can use built-in steps to:
- [Save and Restore Cache from S3](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
- [Save and Restore Cache from GCS](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)

**GO CACHE KEY AND PATH REQUIREMENTS**

Go pipelines must reference `go.sum` for `spec.key` in **Save Cache** and **Restore Cache** steps, for example:

```
spec:
 key: cache-{{ checksum "go.sum" }}
```
Additionally, `spec.sourcePaths` must include `/go/pkg/mod` and `/root/.cache/go-build` in the **Save Cache** step, for example:

```
spec:
 sourcePaths:
  - /go/pkg/mod
  - /root/.cache/go-build
```
YAML example: Save and restore cache steps

Here is an example of a pipeline with **Save Cache to S3** and **Restore Cache from S3** steps.

```
      steps:
       - step:
         type: RestoreCacheS3
         name: Restore Cache From S3
         identifier: Restore_Cache_From_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum "go.sum" }}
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
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum "go.sum" }}
          sourcePaths:
           - /go/pkg/mod
           - /root/.cache/go-build
          archiveFormat: Tar
```
### Build and run testsDirect link to heading(build-and-run-tests)

Add [**Run**](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) steps to build and run your tests.

#### Visualize test resultsDirect link to heading(visualize-test-results)

You can [view test results](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) on the **Tests** tab of your pipeline executions. Test results must be in JUnit XML format.

You can use [go-junit-report](https://github.com/jstemmer/go-junit-report) to output compatible JUnit XML reports.

For your pipeline to produce test reports, you need to modify the **Run** step that runs your tests. Make sure the `command` generates JUnit XML reports and add the `reports` specification.

#### Test splittingDirect link to heading(test-splitting)

You can use [test splitting \(parallelism\)](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) to improve test times.

### Specify versionDirect link to heading(specify-version)

Go is pre-installed on Hosted Cloud runners. Go to for details about all available tools and versions.

If your application requires a specific version of Go, add a **Run** step to install it.

Install a specific version of GoInstall multiple versions of Go
1. Add the [matrix looping strategy](../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) configuration to your stage.
1. Reference the matrix variable in your steps.

Specify the desired [Golang Docker image](https://hub.docker.com/_/golang) tag in your steps. There is no need for a separate install step when using Docker.

Build using a specific version of GoBuild using multiple versions of Go
1. Reference the matrix variable in the `image` field of your steps.

### Full pipeline examplesDirect link to heading(full-pipeline-examples)

The following full pipeline examples are based on the partial examples above.

If you copy this example, replace the placeholder values with appropriate values for your and repository name. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

Pipeline with one specific Go version

Here is a single-stage pipeline using Cache Intelligence with steps to install Go 1.20, build, and test.

Pipeline with multiple Go versions

Here is a single-stage pipeline using Cache Intelligence with a matrix looping strategy for Go versions 1.19 and 1.20.

If you copy this example, replace the placeholder values with appropriate values for your , [Kubernetes cluster connector](../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md), Kubernetes namespace, and repository name. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

Pipeline with one specific Go version

Here is a single-stage pipeline, with steps to install Go 1.20, build and test.

Pipeline with multiple Go versions

Here is a single-stage pipeline, with a matrix looping strategy for Go versions 1.19 and 1.20.

### TroubleshootingDirect link to heading(troubleshooting)

The build fails with a missing module or package error

Run `go mod download` or `go mod tidy` before the build step, and cache the Go module directory so dependencies resolve on every run.

Test results do not appear in the Tests tab

Confirm the test command writes JUnit XML output with a tool such as `gotestsum`, and that the Run step `reports` specification points at the correct output path.

### Next stepsDirect link to heading(next-steps)

Now that you have created a pipeline that builds and tests a Go app, you could:
- Create [triggers](../../../harness-platform/use-harness-platform/triggers.md) to automatically run your pipeline.
- Add steps to [build and upload artifacts](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md).
- Add a step to [build and push an image to a Docker registry](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md).

| [Previous C\# \(.NET Core\)](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-dotnet.md) | [Next Java](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-java.md) |

Last updated 1 month ago

Was this helpful?
```bash
- step:
  type: Run
  identifier: build
  name: Build
  spec:
   shell: Sh
   command: |-
    go build
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   shell: Sh
   command: |-
    go test -v ./...
```
```bash
- step:
  type: Run
  identifier: build
  name: Build
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: golang:latest
   command: |-
    go build
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: golang:latest
   command: |-
    go test -v ./...
```
```bash
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   shell: Sh
   command: |-
    export PATH=$(go env GOPATH)/bin:$PATH
    go install github.com/jstemmer/go-junit-report/v2@latest
    go test -v ./... | tee report.out
    cat report.out | go-junit-report -set-exit-code > report.xml
   reports:
    type: JUnit
    spec:
     paths:
      - report.xml
```
```bash
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: golang
   command: |-
    go install github.com/jstemmer/go-junit-report/v2@latest
    go test -v ./... | tee report.out
    cat report.out | go-junit-report -set-exit-code > report.xml
   reports:
    type: JUnit
    spec:
     paths:
      - report.xml
```
```php
- step:
  type: Run
  identifier: installgo
  name: Install Go
  spec:
   shell: Sh
   # install version 1.20 of Go
   command: |-
    export PATH=$(go env GOPATH)/bin:$PATH
    go install golang.org/dl/go1.20@latest
    go1.20 download
```
```
strategy:
 matrix:
  # matrix strategy with Go versions 1.19 and 1.20
  goVersion:
   - "1.19"
   - "1.20"
```
```php
- step:
  type: Run
  identifier: installgo
  name: Install Go
  spec:
   shell: Sh
   command: |-
    export PATH=$(go env GOPATH)/bin:$PATH
    go install golang.org/dl/go<+matrix.goVersion>@latest
    go<+matrix.goVersion> download
```
```
- step:
  type: Run
  identifier: build
  name: Build
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   # use version 1.20 of Go
   image: golang:1.20
   command: |-
    go build
```
```
- step:
  type: Run
  identifier: build
  name: Build
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: golang:<+matrix.goVersion>
   command: |-
    go build
```
```bash
pipeline:
 name: Build and test Go app
 identifier: Build_and_test_Go_app
 projectIdentifier: default
 orgIdentifier: default
 stages:
  - stage:
    name: Build
    identifier: Build
    type: CI
    spec:
     caching:
      enabled: true
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: Run
         identifier: installgo
         name: Install Go
         spec:
          shell: Sh
          command: |-
           export PATH=$(go env GOPATH)/bin:$PATH
           go install golang.org/dl/go1.20@latest
           go1.20 download
       - step:
         type: Run
         identifier: build
         name: Build
         spec:
          shell: Sh
          command: |-
           export PATH=$(go env GOPATH)/bin:$PATH
           go1.20 build
       - step:
         type: Run
         identifier: test
         name: Test
         spec:
          shell: Sh
          command: |-
           export PATH=$(go env GOPATH)/bin:$PATH
           go1.20 install github.com/jstemmer/go-junit-report/v2@latest
           go1.20 test -v | tee report.out
           cat report.out | go-junit-report -set-exit-code > report.xml
          reports:
           type: JUnit
           spec:
            paths:
             - report.xml
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```
```bash
pipeline:
 name: Build and test Go app
 identifier: Build_and_test_Go_app
 projectIdentifier: default
 orgIdentifier: default
 stages:
  - stage:
    name: Build
    identifier: Build
    type: CI
    strategy:
     matrix:
      goVersion:
       - "1.19"
       - "1.20"
    spec:
     caching:
      enabled: true
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: Run
         identifier: installgo
         name: Install Go
         spec:
          shell: Sh
          command: |-
           export PATH=$(go env GOPATH)/bin:$PATH
           go install golang.org/dl/go<+matrix.goVersion>@latest
           go<+matrix.goVersion> download
       - step:
         type: Run
         identifier: build
         name: Build
         spec:
          shell: Sh
          command: |-
           export PATH=$(go env GOPATH)/bin:$PATH
           go<+matrix.goVersion> build
       - step:
         type: Run
         name: Test
         identifier: test
         spec:
          shell: Sh
          command: |-
           export PATH=$(go env GOPATH)/bin:$PATH
           go<+matrix.goVersion> install github.com/jstemmer/go-junit-report/v2@latest
           go<+matrix.goVersion> test -v ./... | tee report_<+matrix.goVersion>.out
           cat report_<+matrix.goVersion>.out | go-junit-report -set-exit-code > report_<+matrix.goVersion>.xml
          reports:
           type: JUnit
           spec:
            paths:
             - report_*.xml
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```
```bash
pipeline:
 name: Build and test Go app
 identifier: Build_and_test_Go_app
 projectIdentifier: default
 orgIdentifier: default
 stages:
  - stage:
    name: Build
    identifier: Build
    type: CI
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: Run
         identifier: build
         name: Build
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: golang:1.20
          command: |-
           go build
       - step:
         type: Run
         identifier: test
         name: Test
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: golang:1.20
          command: |-
           go install github.com/jstemmer/go-junit-report/v2@latest
           go test -v ./... | tee report.out
           cat report.out | go-junit-report -set-exit-code > report.xml
          reports:
           type: JUnit
           spec:
            paths:
             - report.xml
     infrastructure:
      spec:
       connectorRef: YOUR_KUBERNETES_CONNECTOR_ID
       namespace: YOUR_KUBERNETES_NAMESPACE
      type: KubernetesDirect
     platform:
      arch: Amd64
      os: Linux
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```
```bash
pipeline:
 name: Build and test Go app
 identifier: Build_and_test_Go_app
 projectIdentifier: default
 orgIdentifier: default
 stages:
  - stage:
    name: Build
    identifier: Build
    type: CI
    strategy:
     matrix:
      goVersion:
       - "1.19"
       - "1.20"
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: Run
         identifier: build
         name: Build
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: golang:<+matrix.goVersion>
          command: |-
           go build
       - step:
         type: Run
         name: Test
         identifier: test
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: golang:<+matrix.goVersion>
          command: |-
           go install github.com/jstemmer/go-junit-report/v2@latest
           go test -v ./... | tee report_<+matrix.goVersion>.out
           cat report_<+matrix.goVersion>.out | go-junit-report -set-exit-code > report_<+matrix.goVersion>.xml
          reports:
           type: JUnit
           spec:
            paths:
             - report_*.xml
     infrastructure:
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
       namespace: YOUR_KUBERNETES_NAMESPACE
      type: KubernetesDirect
     platform:
      arch: Amd64
      os: Linux
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can build and test a [Go](https://go.dev/) application using a Linux platform on [Harness Cloud](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) or a [self-managed Kubernetes cluster](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) build infrastructure.

This guide assumes you have [created a Harness CI pipeline](../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).