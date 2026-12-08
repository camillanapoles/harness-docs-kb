---
title: "ci-localstack-background-step"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/ci-localstack-background-step.md
depth: 5
in_degree: 4
out_degree: 8
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure a Background step to run a LocalStack Docker image
- How to add a health check to confirm LocalStack is ready before other steps run
- How to reference the LocalStack service from other steps using the Background step identifier

## Before you beginDirect link to heading(before-you-begin)
- A [Harness CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md)
- A [Harness text secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) containing a [LocalStack Auth Token](https://docs.localstack.cloud/getting-started/auth-token/)
- A Docker connector in Harness

## Configure the pipelineDirect link to heading(configure-the-pipeline)

### Add a Background stepDirect link to heading(add-a-background-step)
1. Create a [Harness text secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) containing a [LocalStack Auth Token](https://docs.localstack.cloud/getting-started/auth-token/). Make note of the secret's **ID**.
2. [Create a Harness CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md), add a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md), and select .
You can , because the pipeline created in this example does not need to pull any source code.
This example uses Harness Cloud build infrastructure, but you can use Background steps with any build infrastructure.
3. Add a [Background step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) configured as follows:
  - **Name:** Enter a name, such as `localstack`.
  - **Container Registry:** Select a Docker connector.
  - **Image:** Enter the name and tag of a LocalStack Docker image, such as `localstack/localstack:latest`. For information about LocalStack Community and LocalStack Pro Docker images, go to the [LocalStack documentation on Docker images](https://docs.localstack.cloud/references/docker-images/).
  - **Environment Variables:** Add a variable named `LOCALSTACK_API_KEY` and set the value to an expression referencing your LocalStack API key secret \(such as `<+secrets.getValue("my-localstack-api-key")>`\).
4. Select **Apply Changes** to save the Background step.

### Add a health checkDirect link to heading(add-a-health-check)

Harness recommends adding health checks for Background steps. This example runs a cURL command to poll the LocalStack service's `/health` endpoint until it returns a successful response. This ensures that LocalStack is ready to receive traffic before the pipeline continues.

In your pipeline's Build stage, after the Background step, add a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) configured as follows:
- **Name:** Enter a name, such as `localstack health`.
- **Container Registry:** Select a Docker connector.
- **Image:** Enter a curl image and tag, such as `curlimages/curl:7.83.1`.
- **Command:** Enter the following:

This cURL command can reach the LocalStack service at `localstack:4566` because both the Background step and Run step share the same Docker network in a Harness CI Build stage.

### Run the pipelineDirect link to heading(run-the-pipeline)

Save the pipeline, select **Run**, and then select **Run Pipeline**.

While the build runs, you can observe the logs. The LocalStack Background step should have logs like:

The health check Run step should complete successfully once the LocalStack service is healthy.

### YAML exampleDirect link to heading(yaml-example)

The following YAML defines the pipeline created in this topic. A complete Harness CI pipeline would have additional steps after the Run step that build code, run tests, push images, and so on. Some or all of these steps might interact with the LocalStack service running in the background.

## TroubleshootingDirect link to heading(troubleshooting)

LocalStack health check does not return a successful response

The LocalStack service may need more time to start. Increase the polling interval in the `until` command or add an initial `sleep` before the loop. Confirm that the Background step and health check Run step share the same network by verifying both steps are in the same Build stage.

Background step fails with an authentication error

Confirm that the `LOCALSTACK_API_KEY` environment variable references a valid Harness text secret containing your LocalStack Auth Token. Go to [Add and reference text secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for how to set this up.

## Next stepsDirect link to heading(next-steps)
- Go to [Background step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) to review all available configuration options
- Go to [Run health checks on background services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md) to run health checks on multiple services in parallel
- Go to [Dependency management strategies](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/dependency-mgmt-strategies.md) for an overview of dependency management options

| [Previous Background step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) | [Next Run a Sauce Connect Proxy service](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/ci-saucelabs-background-step.md) |

Last updated 1 month ago

Was this helpful?
```bash
until curl --fail --silent --max-time 1 http://localstack/health; do sleep 2; done
```
```
Running on https://0.0.0.0 (CTRL + C to quit)
Ready.
```
```bash
pipeline:
 name: my_pipeline
 identifier: my_pipeline
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: Build
    identifier: build
    description: ""
    type: CI
    spec:
     cloneCodebase: false ## Clone codebase is disabled for this example.
     runtime: ## This stage runs on a Linux platform on Harness Cloud build infrastructure.
      type: Cloud
      spec: {}
     platform:
      os: Linux
      arch: Amd64
     execution:
      steps:
       - step: ## Background step runs the LocalStack Docker image.
         type: Background
         name: localstack
         identifier: localstack
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: localstack/localstack:latest
          shell: Sh
          envVariables:
           LOCALSTACK_API_KEY: <+secrets.getValue("localstack-api-key")>
       - step: ## Run step checks that the LocalStack service is ready to receive traffic.
         type: Run
         name: localstack health
         identifier: localstack_health
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: curlimages/curl:7.83.1
          shell: Sh
          command: until curl --fail --silent --max-time 1 http://localstack/health; do sleep 2; done
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In Harness CI, you use [Background steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) to [manage services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/dependency-mgmt-strategies.md) that need to run for the entire lifetime of a Build stage. To demonstrate how you can use Background steps, this topic explains how to run a [LocalStack](https://localstack.cloud/) Docker image in a Background step. LocalStack is software that emulates cloud services \(such as AWS\) when developing locally or testing in continuous integration pipelines.