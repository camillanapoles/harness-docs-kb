---
title: "ci-python"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-python.md
depth: 3
in_degree: 2
out_degree: 19
images_b64: 0
---
### Install dependenciesDirect link to heading(install-dependencies)

Use [Run steps](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install dependencies in the build environment.

```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   shell: Sh
   command: |-
    python -m pip install --upgrade pip
    pip install -r requirements.txt
   envVariables:
    PIP_CACHE_DIR: "/root/.cache"
```
```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: python:latest
   command: |-
    python -m pip install --upgrade pip
    pip install -r requirements.txt
```
[Background steps](../../../continuous-integration/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) can be used to run dependent services that are needed by steps in the same stage.

### Cache dependenciesDirect link to heading(cache-dependencies)

Add caching to your stage.

Cache your Python module dependencies with [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

Add caching to your `stage.spec`:

You can use built-in steps to:
- [Save and Restore Cache from S3](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
- [Save and Restore Cache from GCS](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)

Python cache key and path requirements

Python pipelines typically reference `requirements.txt` in **Save Cache** and **Restore Cache** steps, for example:

Additionally, `spec.sourcePaths` must include the python cache \(typically `/root/.cache`\) in the **Save Cache** step, for example:

YAML example: Save and restore cache steps

Here is an example of a pipeline with **Save Cache to S3** and **Restore Cache from S3** steps.

### Run testsDirect link to heading(run-tests)

You can use **Run** and **Test** steps to [run tests in Harness CI](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md).

These examples run tests in a **Run** step.

#### Visualize test resultsDirect link to heading(visualize-test-results)

If you want to [view test results in Harness](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md), make sure your test commands produce reports in JUnit XML format.

If you run tests in a **Run** step, your **Run** step must include the `reports` specification. The `reports` specification is not required for .

#### Run tests with Test IntelligenceDirect link to heading(run-tests-with-test-intelligence)

[Test Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) is available for Python.

#### Test splittingDirect link to heading(test-splitting)

Harness CI supports [test splitting \(parallelism\)](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) for both **Run** and **Test** steps.

### Specify versionDirect link to heading(specify-version)

Python is pre-installed on Harness Cloud runners. Go to for details about all available tools and versions.

If your application requires a specific Python version, add a **Run** step to install it.

Install one Python versionInstall multiple Python versions
1. Add the [matrix looping strategy](../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) configuration to your stage.
1. Reference the matrix variable in your steps.

Specify the desired [Python Docker image](https://hub.docker.com/_/python) tag in your steps. There is no need for a separate install step when using Docker.

Use a specific Python versionUse multiple Python versions
1. Reference the matrix variable in the `image` field of your steps.

### Full pipeline examplesDirect link to heading(full-pipeline-examples)

The following full pipeline examples are based on the partial examples above.

This pipeline uses [Harness Cloud build infrastructure](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) and [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

If you copy this example, replace the placeholder values with appropriate values for your and repository name. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

Pipeline with default Python versionPipeline with multiple Python versions

If you copy this example, replace the placeholder values with appropriate values for your , [kubernetes cluster connector](../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md), kubernetes namespace, and repository name. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

Pipeline with one specific Python version

Here is a single-stage pipeline, with steps that use Python 3.10.10.

Pipeline with multiple Python versions

Here is a single-stage pipeline, with a matrix looping strategy for Python versions 3.11.2 and 3.10.10.

### TroubleshootingDirect link to heading(troubleshooting)

The build fails with a missing package error

Run `pip install -r requirements.txt` before the build step, and cache the `pip` package directory so dependencies resolve on every run.

Test results do not appear in the Tests tab

Confirm `pytest` writes JUnit XML output with the `--junitxml` flag, and that the Run step `reports` specification points at the generated file.

### Next stepsDirect link to heading(next-steps)

Now that you have created a pipeline that builds and tests a Python app, you could:
- Create [triggers](../../../harness-platform/use-harness-platform/triggers.md) to automatically run your pipeline.
- Add steps to [build and upload artifacts](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md).
- Add a step to [build and push an image to a Docker registry](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md).

| [Previous NodeJS](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-nodejs.md) | [Next Ruby](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-ruby.md) |

Last updated 1 month ago

Was this helpful?
```
- stage:
  spec:
   caching:
    enabled: true
    key: cache-{{ checksum "requirements.txt" }}
    paths:
     - "/root/.cache"
   sharedPaths:
    - /root/.cache
```
```
spec:
 key: cache-{{ checksum "requirements.txt" }}
```
```
spec:
 sourcePaths:
  - "/root/.cache"
```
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
          key: cache-{{ checksum "requirements.txt" }}
          archiveFormat: Tar
       - step:
         type: Run
          envVariables:
           PIP_CACHE_DIR: "/root/.cache"
         ...
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum "requirements.txt" }}
          sourcePaths:
           - "/root/.cache"
          archiveFormat: Tar
```
```bash
- step:
  type: Run
  name: Test
  identifier: test
  spec:
   shell: Sh
   command: |-
    pip install pytest
    pytest tests.py --junit-xml=report.xml
   envVariables:
    PIP_CACHE_DIR: /root/.cache
```
```bash
- step:
  type: Run
  name: Test
  identifier: test
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: python:latest
   shell: Sh
   command: |-
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    pip install pytest
    pytest tests.py --junit-xml=report.xml
```
```
reports:
 type: JUnit
 spec:
  paths:
   - report.xml
```
```bash
       - step:
         type: Test
         name: runTestsWithIntelligence
         identifier: runTestsWithIntelligence
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: python:latest
          command: |-
           python3 -m venv .venv
           . .venv/bin/activate

           python3 -m pip install -r requirements/test.txt
           python3 -m pip install -e .

           pytest
          shell: Python
          intelligenceMode: true
```
```bash
- step:
  type: Run
  name: Install Python
  identifier: installpython
  spec:
   shell: Sh
   command: |-
    sudo apt-get update && sudo apt-get install -y software-properties-common
    sudo add-apt-repository -y ppa:deadsnakes/ppa
    sudo apt-get update
    sudo apt-get install -y python3.10
    python3.10 --version
```
```
- stage:
  strategy:
   matrix:
    pythonVersion:
     - "3.11"
     - "3.10"
```
```bash
- step:
  type: Run
  name: Install Python
  identifier: installpython
  spec:
   shell: Sh
   command: |-
    sudo apt-get update && sudo apt-get install -y software-properties-common
    sudo add-apt-repository -y ppa:deadsnakes/ppa
    sudo apt-get update
    sudo apt-get install -y python<+matrix.pythonVersion>
    python<+matrix.pythonVersion> --version
```
```bash
- step:
  type: Run
  name: Python Version
  identifier: pythonversion
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: python:3.10.10
   shell: Sh
   command: |-
    python --version
```
```
- stage:
  strategy:
   matrix:
    pythonVersion:
     - 3.11.2
     - 3.10.10
```
```bash
- step:
  type: Run
  name: Python Version
  identifier: pythonversion
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: python:<+ stage.matrix.pythonVersion >
   shell: Sh
   command: |-
    python --version
```
```bash
pipeline:
 name: Test a Python app
 identifier: Test_a_Python_app
 projectIdentifier: default
 orgIdentifier: default
 stages:
  - stage:
    name: Test
    identifier: test
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     caching:
      enabled: true
      key: cache-{{ checksum "requirements.txt" }}
      paths:
       - "/root/.cache"
     execution:
      steps:
       - step:
         type: Run
         identifier: dependencies
         name: Dependencies
         spec:
          shell: Sh
          command: |-
           python -m pip install --upgrade pip
           pip install -r requirements.txt
          envVariables:
           PIP_CACHE_DIR: "/root/.cache"
       - step:
         type: Run
         name: Test
         identifier: test
         spec:
          shell: Sh
          command: |-
           pip install pytest
           pytest tests.py --junit-xml=report.xml
          envVariables:
           PIP_CACHE_DIR: /root/.cache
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
     sharedPaths:
      - /root/.cache
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```
```bash
pipeline:
 name: Test a Python app
 identifier: Test_a_Python_app
 projectIdentifier: default
 orgIdentifier: default
 stages:
  - stage:
    name: Test
    identifier: test
    description: ""
    type: CI
    strategy:
     matrix:
      pythonVersion:
       - 3.11.2
       - 3.10.10
    spec:
     cloneCodebase: true
     caching:
      enabled: true
      key: cache-{{ checksum "requirements.txt" }}
      paths:
       - "/root/.cache"
     execution:
      steps:
       - step:
         type: Action
         name: Install python
         identifier: installpython
         spec:
          uses: actions/setup-python@v4
          with:
           python-version: <+ stage.matrix.pythonVersion >
           token: <+ secrets.getValue("github_token") >
       - step:
         type: Run
         identifier: dependencies
         name: Dependencies
         spec:
          shell: Sh
          command: |-
           python -m pip install --upgrade pip
           pip install -r requirements.txt
          envVariables:
           PIP_CACHE_DIR: "/root/.cache"
       - step:
         type: Run
         name: Test
         identifier: test
         spec:
          shell: Sh
          command: |-
           pip install pytest
           pytest tests.py --junit-xml=report.xml
          envVariables:
           PIP_CACHE_DIR: /root/.cache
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
     sharedPaths:
      - /root/.cache
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```
```bash
pipeline:
 identifier: Test a Python app
 name: Test_a_Python_app
 orgIdentifier: default
 projectIdentifier: default
 stages:
  - stage:
    identifier: default
    name: default
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: Run
         name: Test
         identifier: test
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: python:3.10.10
          shell: Sh
          command: |-
           pip install pytest
           pytest tests.py --junit-xml=report.xml
          reports:
           type: JUnit
           spec:
            paths:
             - "report.xml"
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
       namespace: YOUR_KUBERNETES_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
    type: CI
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```
```bash
pipeline:
 identifier: Test a Python app
 name: Test_a_Python_app
 orgIdentifier: default
 projectIdentifier: default
 stages:
  - stage:
    strategy:
     matrix:
      pythonVersion:
       - 3.11.2
       - 3.10.10
    identifier: default
    name: default
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: Run
         name: Test
         identifier: test
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: python:<+ stage.matrix.pythonVersion >
          shell: Sh
          command: |-
           python -m pip install --upgrade pip
           pip install -r requirements.txt
           pip install pytest
           pytest tests.py --junit-xml=report.xml
          reports:
           type: JUnit
           spec:
            paths:
             - "report.xml"
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
       namespace: YOUR_KUBERNETES_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
    type: CI
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can build and test a [Python](https://www.python.org/) application using a Linux platform on [Harness Cloud](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) or a [self-managed Kubernetes cluster](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) build infrastructure.

This guide assumes you have [created a Harness CI pipeline](../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).