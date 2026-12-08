---
title: "ci-nodejs"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-nodejs.md
depth: 3
in_degree: 2
out_degree: 18
images_b64: 0
---
### Install dependenciesDirect link to heading(install-dependencies)

Use [Run step](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install dependencies in the build environment.

```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   shell: Sh
   command: |-
    npm install express@4.18.2 --no-save
```
```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: node:14.18.2-alpine
   command: |-
    npm install express@14.18.2 --no-save
```
In addition to Run steps, [Plugin steps](../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/explore-ci-plugins.md) are also useful for installing dependencies.

You can use [Background steps](../../../continuous-integration/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) to run dependent services that are needed by multiple steps in the same stage.

### Cache dependenciesDirect link to heading(cache-dependencies)

Cache Node dependencies with [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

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

**NODE CACHE KEY AND PATH REQUIREMENTS**

All Node pipelines must include `node_modules` in the `sourcePaths` for your **Save Cache** step.

```
spec:
 sourcePaths:
  - node_modules
```
If your pipeline uses [npm](https://www.npmjs.com/), the `key` value must reference `package-lock.json` in your **Save Cache** and **Restore Cache** steps.

```
spec:
 key: cache-{{ checksum "package-lock.json" }}
```
If your pipeline uses [yarn](https://yarnpkg.com/), the `key` value must reference `yarn.lock` in your **Save Cache** and **Restore Cache** steps.

```
spec:
 key: cache-{{ checksum "yarn.lock" }}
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
          key: cache-{{ checksum "package-lock.json" }}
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
          key: cache-{{ checksum "package-lock.json" }}
          sourcePaths:
           - node_modules
          archiveFormat: Tar
```
### Build and run testsDirect link to heading(build-and-run-tests)

Add [Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to build and [run tests in Harness CI](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md).

#### Visualize test resultsDirect link to heading(visualize-test-results)

If you want to [view test results in Harness](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md), make sure your test commands produce reports in JUnit XML format and that your steps include the `reports` specification.

#### Test splittingDirect link to heading(test-splitting)

You can use [test splitting \(parallelism\)](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) to improve test times.

### Specify versionDirect link to heading(specify-version)

Node is pre-installed on Hosted Cloud runners. Go to for details about all available tools and versions.

If your application requires a specific Node version, add a **Run** step to install it.

Install one Node versionInstall multiple Node versions
1. Add the [matrix looping strategy](../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) configuration to your stage.
1. Reference the matrix variable in your steps.

Specify the desired [Node Docker image](https://hub.docker.com/_/node) tag in your steps. There is no need for a separate install step when using Docker.

Use a specific Node versionUse multiple node versions
1. Reference the matrix variable in the `image` field of your steps.

### Full pipeline examplesDirect link to heading(full-pipeline-examples)

Here is a YAML example of a pipeline that:
1. Tests a Node code repo.
2. Builds and pushes an image to Docker Hub.

This pipeline uses [Harness Cloud build infrastructure](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) and [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

If you copy this example, replace the placeholder values with appropriate values for your Harness project, connector IDs, account/user names, and repo names.

Pipeline YAML

### TroubleshootingDirect link to heading(troubleshooting)

The build fails with a missing node\_modules error

Run `npm install` or `yarn install` before the build step, and cache the `node_modules` directory so dependencies resolve on every run.

Test results do not appear in the Tests tab

Confirm the test runner writes JUnit XML output with a reporter such as `jest-junit` or `mocha-junit-reporter`, and that the Run step `reports` specification points at the correct output path.

### Next stepsDirect link to heading(next-steps)

Now that you have created a pipeline that builds and tests a Node app, you could:
- Create [triggers](../../../harness-platform/use-harness-platform/triggers.md) to automatically run your pipeline.
- Add steps to [build and upload artifacts](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md).
- Add a step to [build and push an image to a Docker registry](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md).

| [Previous Microsoft Windows](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-windows.md) | [Next Python](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-python.md) |

Last updated 1 month ago

Was this helpful?
```bash
- step:
  type: Run
  name: npm test
  identifier: npm_test
  spec:
   shell: Sh
   command: |-
    npm install
    npm run build --if-present
    npm test
   reports:
    type: JUnit
    spec:
     paths:
      - report.xml
```
```bash
- step:
  type: Run
  name: npm test
  identifier: npm test
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: node:latest
   shell: Sh
   command: |-
    npm install
    npm run build --if-present
    npm test
   reports:
    type: JUnit
    spec:
     paths:
      - report.xml
```
```
reports:
 type: JUnit
 spec:
  paths:
   - report.xml
```
```php
- step:
  type: Run
  name: Install Node
  identifier: installnode
  spec:
   shell: Sh
   envVariables:
    NODE_VERSION: 18.16.0
   command: |-
    mkdir $HOME/nodejs
    curl -L https://nodejs.org/dist/v${NODE_VERSION}/node-v${NODE_VERSION}-linux-x64.tar.xz | tar xJ -C $HOME/nodejs
    export PATH=$HOME/nodejs/node-v${NODE_VERSION}-linux-x64/bin:$PATH
```
```
- stage:
  strategy:
   matrix:
    nodeVersion:
     - 18.16.0
     - 20.2.0
```
```php
- step:
  type: Run
  name: Install node
  identifier: installnode
  spec:
   shell: Sh
   command: |-
    mkdir $HOME/nodejs
    curl -L https://nodejs.org/dist/v${NODE_VERSION}/node-v${NODE_VERSION}-linux-x64.tar.xz | tar xJ -C $HOME/nodejs
    export PATH=$HOME/nodejs/node-v${NODE_VERSION}-linux-x64/bin:$PATH
   envVariables:
    NODE_VERSION: <+matrix.nodeVersion>
```
```
- step:
  type: Run
  name: Node Version
  identifier: nodeversion
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: node:18.16.0
   shell: Sh
   command: |-
    npm version
```
```
- step:
  type: Run
  name: Node Version
  identifier: nodeversion
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: node:<+matrix.nodeVersion>
   shell: Sh
   command: |-
    npm version
```
```bash
pipeline:
 name: nodejs-sample
 identifier: nodejssample
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: Build Node App
    identifier: Build_Node_App
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     caching:
      enabled: true
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     execution:
      steps:
       - step:
         type: Run
         name: npm test
         identifier: npm_test
         spec:
          shell: Sh
          command: |-
           npm install
           npm run build --if-present
           npm test
       - step:
         type: BuildAndPushDockerRegistry
         name: BuildAndPushDockerRegistry_1
         identifier: BuildAndPushDockerRegistry_1
         spec:
          connectorRef: YOUR_DOCKER_CONNECTOR_ID
          repo: YOUR_DOCKER_HUB_USERNAME/DOCKER_REPO_NAME
          tags:
           - <+pipeline.sequenceId>
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can build and test a [Node.js](https://nodejs.org/en/docs/guides/getting-started-guide) application using a Linux platform on [Harness Cloud](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) or a [self-managed Kubernetes cluster](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) build infrastructure.

This guide assumes you have [created a Harness CI pipeline](../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).