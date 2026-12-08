---
title: "ci-ruby"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-ruby.md
depth: 3
in_degree: 2
out_degree: 17
images_b64: 0
---
### Install dependenciesDirect link to heading(install-dependencies)

Run [Bundler](https://bundler.io/guides/getting_started.md) commands in a [Run step](../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install dependencies in the build environment.

```
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   shell: Sh
   command: |-
    bundle check || bundle install
```
```
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: ruby:latest
   command: |-
    bundle check || bundle install
```
### Cache dependenciesDirect link to heading(cache-dependencies)

You can cache your Ruby dependencies with [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md). Add `caching.enabled.true` to your `stage.spec` and specify the cache paths \(in `paths` and `sharedPaths`\).

```
- stage:
  spec:
   caching:
    enabled: true
    key: cache-{{ checksum "Gemfile.lock" }}
    paths:
     - "vendor/bundle"
   sharedPaths:
    - vendor/bundle
```
You can use built-in steps to:
- [Save and Restore Cache from S3](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
- [Save and Restore Cache from GCS](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)

Here is an example of a pipeline with **Save Cache to S3** and **Restore Cache from S3** steps.

```
      steps:
       - step:
         type: RestoreCacheS3
         name: Restore Cache From S3
         identifier: Restore_Cache_From_S3
         spec:
          connectorRef: AWS_connector
          region: us-east-1
          bucket: some_s3_bucket
          key: cache-{{ checksum "Gemfile.lock" }}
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
          connectorRef: AWS_connector
          region: us-east-1
          bucket: some_s3_bucket
          key: cache-{{ checksum "Gemfile.lock" }}
          sourcePaths:
           - vendor/bundle
          archiveFormat: Tar
```
### Build and run testsDirect link to heading(build-and-run-tests)

You can use **Run** and **Test** steps to [run tests in Harness CI](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md).

The following examples run tests in a **Run** step.

#### Visualize test resultsDirect link to heading(visualize-test-results)

If you want to [view test results in Harness](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md), your test reports must be in JUnit XML format.

If you use a **Run** step to run tests, your **Run** step must include the `reports` specification. The `reports` specification is not required for .

The following examples use the [Minitest JUnit Formatter](https://github.com/aespinosa/minitest-junit). Go to for an RSpec example.

#### Run tests with Test IntelligenceDirect link to heading(run-tests-with-test-intelligence)

[Test Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) is available for Ruby unit tests.

#### Test splittingDirect link to heading(test-splitting)

Harness CI supports [test splitting \(parallelism\)](../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) for both **Run** and **Test** steps.

### Specify versionDirect link to heading(specify-version)

Ruby is pre-installed on Harness Cloud runners. Go to for details about all available tools and versions.

If your application requires a specific Ruby version, add a **Run** step to install it.

Install one Ruby versionUse multiple Ruby versions
1. Add a [matrix looping strategy](../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) configuration to your stage.
1. Reference the matrix variable in your steps.

Specify the desired [Ruby Docker image](https://hub.docker.com/_/ruby) tag in your steps. There is no need for a separate install step when using Docker.

Use a specific Ruby versionUse multiple Ruby versions
1. Reference the matrix variable in the `image` field of your steps.

### Full pipeline examplesDirect link to heading(full-pipeline-examples)

The following YAML examples describe pipelines that install dependencies, run tests, use caching, and build and push images to Docker Hub.

This pipeline uses [Harness Cloud build infrastructure](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) and [Cache Intelligence](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

If you copy this example, replace the placeholder values with appropriate values for your connector IDs, account/user names, and repo names. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

This pipeline uses [self-managed Kubernetes cluster build infrastructure](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) and [Save and Restore Cache from S3 steps](../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md).

If you copy this example, replace the placeholder values with appropriate values for your connector IDs, account/user names, repo names, and other settings. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

### TroubleshootingDirect link to heading(troubleshooting)

The build fails with a missing gem error

Run `bundle install` before the build step, and cache the bundler gem directory so dependencies resolve on every run.

Test results do not appear in the Tests tab

Confirm the test command writes JUnit XML output with the Minitest JUnit Formatter or an equivalent RSpec formatter, and that the Run step `reports` specification points at the correct output path.

### Next stepsDirect link to heading(next-steps)

Now that you have created a pipeline that builds and tests a Ruby app, you could:
- Create [triggers](../../../harness-platform/use-harness-platform/triggers.md) to automatically run your pipeline.
- Add steps to [build and upload artifacts](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md).
- Add a step to [build and push an image to a Docker registry](../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md).

| [Previous Python](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/ci-python.md) | [Next Browser Testing](../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/browser.md) |

Last updated 1 month ago

Was this helpful?
```
- step:
  type: Run
  name: Run Ruby Tests
  identifier: run_ruby_tests
  spec:
   shell: Sh
   command: |-
    bundle exec rake test
```
```
- step:
  type: Run
  name: Run Ruby Tests
  identifier: run_ruby_tests
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: ruby:latest
   shell: Sh
   command: |-
    bundle exec rake test
```
```bash
- step:
  type: Run
  name: Run Ruby Tests
  identifier: run_ruby_tests
  spec:
   shell: Sh
   command: |-
    bundle exec rake test --junit
  reports:
   type: JUnit
   spec:
    paths:
     - report.xml
```
```bash
- step:
  type: Run
  name: Run Ruby Tests
  identifier: run_ruby_tests
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: ruby:latest
   shell: Sh
   command: |-
    bundle exec rake test --junit
   reports:
    type: JUnit
    spec:
     paths:
      - report.xml
```
```php
- step:
  type: Run
  name: Install Ruby
  identifier: installruby
  spec:
   shell: Sh
   command: |-
    curl -fsSL https://github.com/rbenv/rbenv-installer/raw/HEAD/bin/rbenv-installer | bash
    export PATH=$HOME/.rbenv/bin:$HOME/.rbenv/shims:$PATH
    rbenv install 3.2.2
    rbenv global 3.2.2
    ruby --version
```
```
- stage:
  strategy:
   matrix:
    rubyVersion:
     - 3.2.2
     - 2.7.8
```
```php
- step:
  type: Run
  name: Install Ruby
  identifier: installruby
  spec:
   shell: Sh
   command: |-
    curl -fsSL https://github.com/rbenv/rbenv-installer/raw/HEAD/bin/rbenv-installer | bash
    export PATH=$HOME/.rbenv/bin:$HOME/.rbenv/shims:$PATH
    rbenv install <+matrix.rubyVersion>
    rbenv global <+matrix.rubyVersion>
    ruby --version
```
```bash
- step:
  type: Run
  name: Ruby Version
  identifier: rubyversion
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: ruby:latest
   shell: Sh
   command: |-
    ruby --version
```
```bash
- step:
  type: Run
  name: Ruby Version
  identifier: rubyversion
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: ruby:<+ stage.matrix.rubyVersion >
   shell: Sh
   command: |-
    ruby --version
```
```bash
pipeline:
 name: ruby
 identifier: ruby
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
    name: build
    identifier: build
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     caching:
      enabled: true
      key: cache-{{ checksum "Gemfile.lock" }}
      paths:
       - vendor/bundle
     sharedPaths:
      - vendor/bundle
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
         identifier: dependencies
         name: Dependencies
         spec:
          shell: Sh
          command: bundle install --path vendor/bundle
       - step:
         type: Run
         name: Run Ruby Tests
         identifier: run_ruby_tests
         spec:
          shell: Sh
          command: bundle exec rake test --junit
         reports:
          type: JUnit
          spec:
           paths:
            - report.xml
       - step:
         type: BuildAndPushDockerRegistry
         name: BuildAndPushDockerRegistry_1
         identifier: BuildAndPushDockerRegistry_1
         spec:
          connectorRef: YOUR_DOCKER_CONNECTOR_ID
          repo: YOUR_DOCKER_HUB_USERNAME/YOUR_DOCKER_REPO_NAME
          tags:
           - <+pipeline.sequenceId>
```
```bash
pipeline:
 name: ruby-k8s
 identifier: ruby_k8s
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
    name: build
    identifier: build
    description: ""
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
          region: us-east-1 ## Set to your bucket's AWS region
          bucket: YOUR_AWS_BUCKET_NAME
          key: cache-{{ checksum "Gemfile.lock" }}
          archiveFormat: Tar
       - step:
         type: Run
         identifier: dependencies
         name: Dependencies
         spec:
          shell: Sh
          command: bundle install --path vendor/bundle
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: ruby:latest
       - step:
         type: Run
         name: Run Ruby Tests
         identifier: run_ruby_tests
         spec:
          shell: Sh
          command: bundle exec rake test --junit
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: ruby:latest
         reports:
          type: JUnit
          spec:
           paths:
            - report.xml
       - step:
         type: BuildAndPushDockerRegistry
         name: BuildAndPushDockerRegistry_1
         identifier: BuildAndPushDockerRegistry_1
         spec:
          connectorRef: YOUR_DOCKER_CONNECTOR_ID
          repo: YOUR_DOCKER_HUB_USERNAME/YOUR_DOCKER_REPO_NAME
          tags:
           - <+pipeline.sequenceId>
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: YOUR_AWS_CONNECTOR_ID
          region: us-east-1 ## Set to your bucket's AWS region
          bucket: YOUR_AWS_BUCKET_NAME
          key: cache-{{ checksum "Gemfile.lock" }}
          sourcePaths:
           - vendor/bundle
          archiveFormat: Tar
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
       namespace: YOUR_KUBERNETES_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can build and test a [Ruby](https://www.ruby-lang.org/en/) application using a Linux platform on [Harness Cloud](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) or a [self-managed Kubernetes cluster](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) build infrastructure.

This guide assumes you have [created a Harness CI pipeline](../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).