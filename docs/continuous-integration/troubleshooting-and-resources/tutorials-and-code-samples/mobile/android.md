---
title: "android"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/mobile/android.md
depth: 4
in_degree: 3
out_degree: 20
images_b64: 0
---
## TroubleshootingDirect link to heading(troubleshooting)

The Gradle build fails with an out-of-memory error

Increase the heap size for the Gradle daemon by setting `org.gradle.jvmargs` in `gradle.properties`, or run the build on a larger Harness Cloud or Kubernetes build machine.

fastlane deploy fails with an authentication error

Confirm the Google Play service account JSON key and package name are correct, and that the secret referenced in the pipeline matches the one stored in your project.

### Next stepsDirect link to heading(next-steps)

Now that you have created a pipeline that builds and tests an Android app, you could:
- Create [triggers](../../../../harness-platform/use-harness-platform/triggers.md) to automatically run your pipeline.
- Add steps to [build and upload artifacts](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md).
- Add a step to [build and push an image to a Docker registry](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md).

| [Previous Mobile development with Harness](../../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/mobile/mobile-dev-with-ci.md) | [Next iOS/macOS](../../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/mobile/ios.md) |

Last updated 1 month ago

Was this helpful?
```
- step:
  type: Run
  identifier: dependencies
  name: dependencies
  spec:
   shell: Sh
   command: |-
    bundle update
```
```bash
- step:
  type: Run
  identifier: dependencies
  name: dependencies
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: fabernovel/android:api-30-v1.7.0
   shell: Sh
   command: |-
    npm install -g firebase-tools
    gem install fastlane

    bundle exec fastlane add_plugin load_json
    bundle exec fastlane add_plugin increment_version_code
    bundle exec fastlane add_plugin firebase_app_distribution
```
```
- stage:
  spec:
   caching:
    enabled: true
    paths:
     - YOUR_CACHE_PATH
   sharedPaths:
    - YOUR_CACHE_PATH
```
```
- stage:
  spec:
   caching:
    enabled: true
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
          key: cache-{{ checksum "package.json" }} ## Example cache key based on checksum.
          archiveFormat: Tar
       - step:
         type: Run
         ...
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum "package.json" }} ## Example cache key based on checksum.
          sourcePaths:
           - "YOUR_CACHE_PATH"
          archiveFormat: Tar
```
```bash
- step:
  type: Run
  name: build and test
  identifier: build_and_test
  spec:
   shell: Sh
   command: |-
    ./gradlew test assemble -YOUR_PROJECT
    ./gradlew testDebug
```
```bash
- step:
  type: Run
  name: build and test
  identifier: build_and_test
  spec:
   shell: Sh
   command: |-
    ./gradlew test assemble -YOUR_PROJECT
    ./gradlew testDebug
   reports:
    type: JUnit
    spec:
     paths:
      - "*/build/test-results/.*xml"
```
```bash
- step:
  type: Run
  name: Test
  identifier: test
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: fabernovel/android:api-30-v1.7.0
   shell: Sh
   command: |-
    ./gradlew test assemble -YOUR_PROJECT
    ./gradlew testDebug
```
```bash
- step:
  type: Run
  name: Test
  identifier: test
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: fabernovel/android:api-30-v1.7.0
   shell: Sh
   command: |-
    ./gradlew test assemble -YOUR_PROJECT
    ./gradlew testDebug
   reports:
    type: JUnit
    spec:
     paths:
      - "*/build/test-results/.*xml"
```
```
- step:
  type: Run
  name: android version
  identifier: android_version
  spec:
   shell: Sh
   command: |-
    fastlane init
    fastlane tests
```
```
- step:
  type: Run
  name: android version
  identifier: android_version
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: fabernovel/android:api-30-v1.7.0
   shell: Sh
   command: |-
    fastlane init
    fastlane tests
```
```
- stage:
  strategy:
   matrix:
    androidVersion:
     - 30
     - 31
     - 33
```
```
- step:
  type: Run
  name: android Version
  identifier: android_version
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: fabernovel/android:api-<+ stage.matrix.androidVersion >-v1.7.0
   shell: Sh
   command: |-
    fastlane init
    fastlane tests
```
```
- step:
  type: Run
  name: fastlane_deploy
  identifier: fastlane_deploy
  spec:
   shell: Sh
   command: |-
    fastlane init
    fastlane android deploy
    fastlane action upload_to_play_store
```
```
- step:
  type: Run
  name: fastlane_deploy
  identifier: fastlane_deploy
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: fabernovel/android:api-<+ stage.matrix.androidVersion >-v1.7.0
   shell: Sh
   command: |-
    fastlane init
    fastlane android deploy
    fastlane action upload_to_play_store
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
      paths:
       - "YOUR_CACHE_PATH"
     execution:
      steps:
       - step:
         type: Run
         identifier: dependencies
         name: dependencies
         spec:
          shell: Sh
          command: |-
           bundle update
       - step:
         type: Run
         name: Test
         identifier: test
         spec:
          shell: Sh
          command: |-
           ./gradlew test assemble -YOUR_PROJECT
           ./gradlew testDebug
          reports:
           type: JUnit
           spec:
            paths:
             - "*/build/test-results/.*xml"
       - step:
         type: Run
         name: fastlane_deploy
         identifier: fastlane_deploy
         spec:
          shell: Sh
          command: |-
           fastlane init
           fastlane android deploy
           fastlane action upload_to_play_store
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     sharedPaths:
      - YOUR_CACHE_PATH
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
      steps:
       - step:
         type: RestoreCacheS3
         name: Restore Cache From S3
         identifier: Restore_Cache_From_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum "package.json" }} ## Example cache key based on checksum.
          archiveFormat: Tar
       - step:
         type: Run
         identifier: dependencies
         name: dependencies
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: fabernovel/android:api-30-v1.7.0
          shell: Sh
          command: |-
           npm install -g firebase-tools
           gem install fastlane

           bundle exec fastlane add_plugin load_json
           bundle exec fastlane add_plugin increment_version_code
           bundle exec fastlane add_plugin firebase_app_distribution
       - step:
         type: Run
         name: Test
         identifier: test
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: fabernovel/android:api-30-v1.7.0
          shell: Sh
          command: |-
           ./gradlew test assemble -YOUR_PROJECT
           ./gradlew testDebug
          reports:
           type: JUnit
           spec:
            paths:
             - "*/build/test-results/.*xml"
       - step:
         type: Run
         name: fastlane_deploy
         identifier: fastlane_deploy
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: fabernovel/android:api-<+ stage.matrix.androidVersion >-v1.7.0
          shell: Sh
          command: |-
           fastlane init
           fastlane android deploy
           fastlane action upload_to_play_store
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum "package.json" }} ## Example cache key based on checksum.
          sourcePaths:
           - "YOUR_CACHE_PATH"
          archiveFormat: Tar
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can build and test [Android](https://developer.android.com/modern-android-development) applications using a Linux or Mac platform on [Harness Cloud](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md), a [self-managed Kubernetes cluster](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md), or a [local runner](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md) build infrastructure.

This guide assumes you have [created a Harness CI pipeline](../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).

### Specify architectureDirect link to heading(specify-architecture)

You can build and test Android apps on a Linux or Mac platform on [Harness Cloud](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) build infrastructure.

```
stages:
 - stage:
   name: Build
   identifier: Build
   type: CI
   spec:
    cloneCodebase: true
    platform:
     os: Linux
     arch: Amd64
    runtime:
     type: Cloud
     spec: {}
```
To use M1 machines with Harness Cloud, use the `Arm64` architecture.

```
stages:
 - stage:
   name: build
   identifier: build
   type: CI
   spec:
    cloneCodebase: true
    platform:
     os: MacOS ## selects macOS operating system
     arch: Arm64 ## selects M1 architecture
    runtime:
     type: Cloud
     spec: {}
```
If you need to use Intel-based architecture, [Rosetta](https://developer.apple.com/documentation/apple-silicon/about-the-rosetta-translation-environment) is pre-installed on Harness Cloud's M1 machines. If you need to use it, add the prefix `arch -x86_64` to commands in your scripts. Keep in mind that running apps through Rosetta can impact performance. Use native Apple Silicon apps whenever possible to ensure optimal performance.

You can build Android apps on a Linux or Mac platform on self-managed [build infrastructures](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure.md), including Kubernetes clusters, VMs, and local runners.

This example sets up a Linux platform on a [Kubernetes cluster build infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md).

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
To configure a self-managed macOS build infrastructure, go to [Set up a macOS VM build infrastructure with Anka Registry](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/define-macos-build-infra-with-anka-registry.md) or [Set up a local runner build infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md).

This example uses a VM build infrastructure:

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
     type: VM
     spec:
      type: Pool
      spec:
       poolName: YOUR_VM_POOL_NAME
       os: MacOS
```
If you need to use Intel-based architecture and [Rosetta](https://developer.apple.com/documentation/apple-silicon/about-the-rosetta-translation-environment) is not already installed on your build infrastructure machines, you can use a **Run** step to . Keep in mind that running apps through Rosetta can impact performance. Use native Apple Silicon apps whenever possible to ensure optimal performance.

### Install dependenciesDirect link to heading(install-dependencies)

Many Android packages, such as command-line tools and an emulator, are already installed on Harness Cloud Linux machines. Go to the for preinstalled tools and libraries.

Use [Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install dependencies in the build environment.

### Cache dependenciesDirect link to heading(cache-dependencies)

Add caching to your stage.

Use [Cache Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md) by adding `caching` to your `stage.spec`:

Cache Intelligence supports Gradle \(as well as additional build tools\). If you are using Gradle and your dependencies are stored in the default location for Gradle, you do not need to include `paths` or `sharedPath`. For example:

You can use built-in steps to:
- [Save and Restore Cache from S3](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
- [Save and Restore Cache from GCS](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)

Here is an example of a pipeline with **Save Cache to S3** and **Restore Cache from S3** steps. It also includes a **Run** step that creates the `.ipa` archive with `xcodebuild archive` and `xcodebuild --exportArchive`.

### Build and run testsDirect link to heading(build-and-run-tests)

You can use **Run** or **Test** steps to [run tests in Harness CI](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md).

If you are using Kotlin, you can improve your unit test times with Harness' [Test Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) feature.

Harness CI also supports [test splitting \(parallelism\)](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) for both **Run** and **Test** steps.

If you want to [view test results in Harness](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md), make sure your test commands produce reports in JUnit XML format and that your steps include the `reports` specification.

### Specify versionDirect link to heading(specify-version)

Android packages, including Android SDK tools and [fastlane](https://docs.fastlane.tools/), are pre-installed on Harness Cloud machines. Go to for details about all available tools and versions.

If you need to install additional versions, use a **Run** step. These examples use [faberNovel/docker-android](https://github.com/faberNovel/docker-android) and fastlane.

Use one versionUse multiple versions
1. Add the [matrix looping strategy](../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) configuration to your stage.
1. Reference the matrix variable in the `image` field of your steps.

Specify the desired Android Docker image tag in your steps. There is no need for a separate install step when using Docker.

These examples use [faberNovel/docker-android](https://github.com/faberNovel/docker-android) and [fastlane](https://docs.fastlane.tools/).

Use one versionUse multiple versions

### Deploy to the Google Play StoreDirect link to heading(deploy-to-the-google-play-store)

The following examples use [fastlane](https://docs.fastlane.tools/) to deploy an app to the Google Play Store. These are intended as examples only. They do not provide complete firebase configuration or app distribution requirements. Go to the Google documentation on [Firebase App Distribution](https://firebase.google.com/docs/app-distribution) and the fastlane documentation on [Deploying to Google Play using fastlane](https://docs.fastlane.tools/getting-started/android/release-deployment/) for app distribution.

### Full pipeline examplesDirect link to heading(full-pipeline-examples)

The following pipeline examples install dependencies, cache dependencies, and build and test an Android app.

This pipeline uses [Harness Cloud build infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) and [Cache Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

If you copy this example, replace the placeholder values with appropriate values for your , repository name, and other applicable values. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

This pipeline uses a [Kubernetes cluster build infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) and [Save and Restore Cache from S3 steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md).