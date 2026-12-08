---
title: "ios"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/mobile/ios.md
depth: 4
in_degree: 4
out_degree: 18
images_b64: 0
---
## TroubleshootingDirect link to heading(troubleshooting)

The build fails with a code signing error

Confirm the provisioning profile and signing certificate referenced in the pipeline match an active profile in your Apple Developer account, and that the secret holding the certificate has not expired.

fastlane deploy fails with an authentication error

Confirm the App Store Connect API key and app identifier are correct, and that the secret referenced in the pipeline matches the one stored in your project.

### Next stepsDirect link to heading(next-steps)

Now that you have created a pipeline that builds and tests an iOS/macOS app, you could:
- Create [triggers](../../../../harness-platform/use-harness-platform/triggers.md) to automatically run your pipeline.
- Add steps to [build and upload artifacts](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md).
- Add a step to [build and push an image to a Docker registry](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md).

| [Previous Android](../../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/mobile/android.md) | [Next Tutorial - React Native and iOS pipeline](../../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/mobile/e2e-ios-tutorial.md) |

Last updated 1 month ago

Was this helpful?
```
- step:
  type: Run
  identifier: dependencies_ruby_gems
  name: dependencies-ruby-gems
  spec:
   shell: Sh
   command: |-
    brew install fastlane
```
```bash
- step:
  type: Run
  identifier: dependencies
  name: Dependencies
  spec:
   shell: Sh
   command: |-
    xcodebuild -resolvePackageDependencies
```
```bash
- step:
  type: Run
  identifier: dependencies_install_brew
  name: dependencies-install-brew
  spec:
   shell: Sh
   command: |-
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
- step:
  type: Run
  identifier: dependencies_ruby_gems
  name: dependencies-ruby-gems
  spec:
   shell: Sh
   command: |-
    brew install fastlane
```
```
- stage:
  spec:
   caching:
    enabled: true
    paths:
     - /Users/anka/Library/Developer/Xcode/DerivedData
   sharedPaths:
    - /Users/anka/Library/Developer/Xcode/DerivedData
```
```bash
      steps:
       - step:
         type: RestoreCacheS3
         name: Restore Cache From S3
         identifier: Restore_Cache_From_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum "cache.ipa" }}
          archiveFormat: Tar
       - step:
         type: Run
         ...
       - step:
         type: Run
         ...
       - step:
         type: Run
         identifier: create_cache
         name: create cache
         spec:
          shell: Sh
          command: |-
           xcodebuild archive
           xcodebuild -exportArchive
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum "cache.ipa" }}
          sourcePaths:
           - "/Users/anka/Library/Developer/Xcode/DerivedData"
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
    xcodebuild
    xcodebuild test -scheme SampleApp
```
```bash
- step:
  type: Run
  name: Test
  identifier: test
  spec:
   shell: Sh
   command: |-
    brew install xcpretty
- step:
  type: Run
  name: Test
  identifier: test
  spec:
   shell: Sh
   command: |-
    xcodebuild
    xcodebuild test -scheme SampleApp | xcpretty -r junit
   reports:
    type: JUnit
    spec:
     paths:
      - "build/reports/junit.xml"
```
```bash
- step:
  type: Run
  name: set_xcode_version
  identifier: set_xcode_version
  spec:
   shell: Sh
   command: |-
    sudo xcode-select -switch /Applications/Xcode_15.1.0.app
    xcodebuild -version
```
```bash
- step:
  type: Run
  name: Fastlane Build
  identifier: Fastlane_Build
  spec:
   shell: Sh
   command: |-
    export LC_ALL=en_US.UTF-8
    export LANG=en_US.UTF-8

    export APP_ID="osx.hello-harness"
    export APP_STORE_CONNECT_KEY_ID="FW...CV3"
    export APP_STORE_CONNECT_ISSUER_ID="80...e54"
    export APP_STORE_CONNECT_KEY_FILEPATH="/tmp/build_certificate.p12"

    export FASTLANE_USER=sample@mail.com
    export FASTLANE_PASSWORD=<+secrets.getValue('fastlanepassword')>
    export BUILD_CERTIFICATE_BASE64=<+secrets.getValue('BUILD_CERTIFICATE_BASE64')>
    export BUILD_PROVISION_PROFILE_BASE64=<+secrets.getValue('BUILD_PROVISION_PROFILE_BASE64')>
    export P12_PASSWORD=<+secrets.getValue('certpassword')>
    export KEYCHAIN_PASSWORD=admin
    export FASTLANE_APPLE_APPLICATION_SPECIFIC_PASSWORD=<+secrets.getValue('fastlaneapppassword')>
    export FASTLANE_SESSION='-..._at: *1\n'
    export APP_STORE_CONNECT_KEY_BASE64=<+secrets.getValue('appstoreapikey')>

    sudo xcode-select -switch /Applications/Xcode_14.1.0.app
    cd hello-harness

    CERTIFICATE_PATH=/tmp/build_certificate.p12
    PP_PATH=/tmp/profile.mobileprovision
    KEYCHAIN_PATH=/tmp/app-signing.keychain-db
    KEY_FILE_PATH="/tmp/app_store_connect_key.p8"

    echo "$BUILD_CERTIFICATE_BASE64" >> ce
    base64 -i ce --decode > $CERTIFICATE_PATH

    echo "$BUILD_PROVISION_PROFILE_BASE64" >> prof
    base64 -i prof --decode > $PP_PATH

    echo "$APP_STORE_CONNECT_KEY_BASE64" >> key_base64
    base64 -i key_base64 --decode > $KEY_FILE_PATH
    export APP_STORE_CONNECT_KEY_FILEPATH="$KEY_FILE_PATH"

    security create-keychain -p "$KEYCHAIN_PASSWORD" $KEYCHAIN_PATH
    security set-keychain-settings -lut 21600 $KEYCHAIN_PATH
    security unlock-keychain -p "$KEYCHAIN_PASSWORD" $KEYCHAIN_PATH

    security import $CERTIFICATE_PATH -P "$P12_PASSWORD" -A -t cert -f pkcs12 -k $KEYCHAIN_PATH
    security list-keychain -d user -s $KEYCHAIN_PATH
    mkdir -p ~/Library/MobileDevice/Provisioning\ Profiles
    cp $PP_PATH ~/Library/MobileDevice/Provisioning\ Profiles

    gem install bundler
    bundle install

    bundle exec fastlane beta
    echo $ABC
   envVariables:
    ABC: samples
- step:
  type: Run
  name: Run_2
  identifier: Run_2
  spec:
   shell: Sh
   command: echo $ABC
```
export APP_ID="osx.hello-harness"
export APP_STORE_CONNECT_KEY_ID="FW...CV3"
export APP_STORE_CONNECT_ISSUER_ID="801...e54"
export APP_STORE_CONNECT_KEY_FILEPATH="/tmp/build_certificate.p12"

export FASTLANE_USER=sample@mail.com
export FASTLANE_PASSWORD=<+secrets.getValue('fastlanepassword')>
export BUILD_CERTIFICATE_BASE64=<+secrets.getValue('BUILD_CERTIFICATE_BASE64')>
export BUILD_PROVISION_PROFILE_BASE64=<+secrets.getValue('BUILD_PROVISION_PROFILE_BASE64')>
export P12_PASSWORD=<+secrets.getValue('certpassword')>
export KEYCHAIN_PASSWORD=admin
export FASTLANE_APPLE_APPLICATION_SPECIFIC_PASSWORD=<+secrets.getValue('fastlaneapppassword')>
export FASTLANE_SESSION='-...*1\n'
export APP_STORE_CONNECT_KEY_BASE64=<+secrets.getValue('appstoreapikey')>

```bash
pipeline:
 name: macostest
 identifier: macostest
 projectIdentifier: default
 orgIdentifier: default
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
       - /Users/anka/Library/Developer/Xcode/DerivedData
     sharedPaths:
      - /Users/anka/Library/Developer/Xcode/DerivedData
     platform:
      os: MacOS
      arch: Arm64
     runtime:
      type: Cloud
      spec: {}
     execution:
      steps:
       - step:
         type: Run
         identifier: dependencies
         name: dependencies
         spec:
          shell: Sh
          command: xcodebuild -resolvePackageDependencies
       - step:
         type: Run
         name: Run xcode
         identifier: Run_xcode
         spec:
          shell: Sh
          command: |-
           xcodebuild
           xcodebuild test -scheme SampleApp
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```
```bash
pipeline:
 name: macos-test-vm
 identifier: macostestvm
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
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
          region: us-east-1 ## Use your S3 bucket's region.
          bucket: YOUR_S3_BUCKET
          key: cache-{{ checksum "cache.ipa" }}
          archiveFormat: Tar
       - step:
         type: Run
         identifier: dependencies
         name: dependencies
         spec:
          shell: Sh
          command: xcodebuild -resolvePackageDependencies
       - step:
         type: Run
         name: Run xcode
         identifier: Run_xcode
         spec:
          shell: Sh
          command: |-
           xcodebuild
           xcodebuild test -scheme SampleApp
       - step:
         type: Run
         identifier: create_cache
         name: create cache
         spec:
          shell: Sh
          command: |-
           xcodebuild archive
           xcodebuild -exportArchive
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: YOUR_AWS_CONNECTOR_ID
          region: us-east-1 ## Use your S3 bucket's region.
          bucket: YOUR_S3_BUCKET
          key: cache-{{ checksum "cache.ipa" }}
          sourcePaths:
           - /Users/anka/Library/Developer/Xcode/DerivedData
          archiveFormat: Tar
     infrastructure:
      type: VM
      spec:
       type: Pool
       spec:
        poolName: YOUR_VM_POOL_NAME
        os: MacOS
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    repoName: YOUR_REPO_NAME
    build: <+input>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can build and test [iOS](https://developer.apple.com/ios/) and [macOS](https://developer.apple.com/macos/) applications using a macOS platform on [Harness Cloud](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md), a [self-managed macOS VM](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/define-macos-build-infra-with-anka-registry.md), or a [local runner](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md) build infrastructure.

Harness recommends running macOS/iOS builds on Harness Cloud.

The examples in this guide use [Xcode](https://developer.apple.com/xcode/). You can also use [Fastlane](https://docs.fastlane.tools/) to build and test your iOS and macOS apps.

This guide assumes you have [created a Harness CI pipeline](../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).

### Specify architectureDirect link to heading(specify-architecture)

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

Use [Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to install dependencies in the build environment.

[Homebrew](https://brew.sh/) and [Xcode](https://developer.apple.com/xcode/) are already installed on Harness Cloud macOS machines. Go to the for preinstalled tools and libraries.

You can [add package dependencies](https://developer.apple.com/documentation/xcode/adding-package-dependencies-to-your-app) in your Xcode project and then run Xcode commands in **Run** steps to interact with your project's dependencies.

Due to the long install time, make sure [Xcode](https://developer.apple.com/xcode/) is pre-installed on your build infrastructure machines. If [Homebrew](https://brew.sh/) is not already installed, use **Run** steps to install it and any other dependencies.

### Cache dependenciesDirect link to heading(cache-dependencies)

Add caching to your stage.

Use [Cache Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md) by adding `caching` to your `stage.spec`:

You can use built-in steps to:
- [Save and Restore Cache from S3](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
- [Save and Restore Cache from GCS](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)

Here is an example of a pipeline with **Save Cache to S3** and **Restore Cache from S3** steps. It also includes a **Run** step that creates the `.ipa` archive with `xcodebuild archive` and `xcodebuild --exportArchive`.

### Build and run testsDirect link to heading(build-and-run-tests)

Add [Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to [run tests in Harness CI](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md).

If you want to [view test results in Harness](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md), make sure your test commands produce reports in JUnit XML format and that your steps include the `reports` specification. The following example uses [xcpretty](https://github.com/xcpretty/xcpretty) to produce reports in JUnit XML format.

You can use [test splitting \(parallelism\)](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) to improve test times.

### Specify versionDirect link to heading(specify-version)

Xcode is pre-installed on Harness Cloud machines. Go to for details about all available tools and versions.

Use `xcode-select` in a **Run** step to switch between pre-installed versions of Xcode.

If your build infrastructure machines have multiple versions of Xcode installed, you can use `xcode-select` in a **Run** step to switch versions.

### Deploy to the App StoreDirect link to heading(deploy-to-the-app-store)

The following examples use [Fastlane in a Continuous Integration setup](https://docs.fastlane.tools/best-practices/continuous-integration/) to deploy an app to the Apple App Store. The environment variables in these examples use [secrets](../../../../harness-platform/use-harness-platform/secrets.md) and [expressions](../../../../harness-platform/use-harness-platform/variables-and-expressions/harness-variables.md) to store and recall sensitive values, such as `FASTLANE_PASSWORD=<+secrets.getValue('fastlanepassword')>`.

Go to the Apple Developer documentation on [Distribution](https://developer.apple.com/documentation/xcode/distribution) for app distribution.

### Full pipeline examplesDirect link to heading(full-pipeline-examples)

The following pipeline examples install dependencies, cache dependencies, and build and test an Xcode project.

This pipeline uses [Harness Cloud build infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) and [Cache Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

If you copy this example, replace the placeholder values with appropriate values for your , repository name, and other applicable values. Depending on your project and organization, you may also need to replace `projectIdentifier` and `orgIdentifier`.

This pipeline uses a [self-managed VM build infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/define-macos-build-infra-with-anka-registry.md) and [Save and Restore Cache from S3 steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md).