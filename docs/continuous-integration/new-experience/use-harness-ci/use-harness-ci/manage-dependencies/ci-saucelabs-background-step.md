---
title: "ci-saucelabs-background-step"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/ci-saucelabs-background-step.md
depth: 5
in_degree: 3
out_degree: 10
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure a Background step to run a Sauce Connect Proxy Docker image
- How to add a health check to confirm Sauce Connect is ready before other steps run
- How to reference the Sauce Connect service from other steps using port bindings

## Before you beginDirect link to heading(before-you-begin)
- A [Harness CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md)
- A [Harness text secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) containing a [Sauce Labs Access Key](https://docs.saucelabs.com/secure-connections/sauce-connect/setup-configuration/environment-variables/#user-credentials-environment-variables)
- A Docker connector in Harness

## Configure the pipelineDirect link to heading(configure-the-pipeline)

### Add a Background stepDirect link to heading(add-a-background-step)
1. Create a [Harness text secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) containing a [Sauce Labs Access Key](https://docs.saucelabs.com/secure-connections/sauce-connect/setup-configuration/environment-variables/#user-credentials-environment-variables). Make note of the secret's **ID**.
2. [Create a Harness CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) and add a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
You can , because the pipeline created in this example does not need to pull any source code.
3. You can use Background steps with any build infrastructure. To follow along with this example, use either or a [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md).
4. Add a [Background step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) configured as follows:
  - **Name:** Enter a name, such as `sauce_connect`.
  - **Container Registry:** Select a Docker connector.
  - **Image:** Enter the name and tag of a Sauce Connect Docker image, such as `saucelabs/sauce-connect:latest`.
  - **Environment Variables:** Add two environment variables for your Sauce Labs credentials:
   - `SAUCE_USERNAME: YOUR_SAUCE_LABS_USERNAME`
   - `SAUCE_ACCESS_KEY: <+secrets.getValue('YOUR_SAUCE_ACCESS_KEY_SECRET_ID')>`
  - **Port Bindings:** If you chose Harness Cloud build infrastructure, add port bindings `"8032": "8032"`. For more information, go to .
5. Select **Apply Changes** to save the Background step.

### Add a health checkDirect link to heading(add-a-health-check)

Harness recommends adding health checks for Background steps. This example runs a cURL command to poll the `readiness` of the Sauce Connect service until it returns a successful response. This ensures that Sauce Connect is ready to receive traffic before the pipeline continues.

In your pipeline's Build stage, after the Background step, add a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) configured as follows:
- **Name**: Enter a name, such as `wait for SC`.
- **Container Registry** and **Image**: With a Kubernetes cluster build infrastructure, select a Docker connector and enter the image `curlimages/curl:7.83.1`. With Harness Cloud, these are not required because Harness Cloud runners already have the required cURL binary.
- **Shell**: Select **Bash**
- **Command:** Enter the following:

### Run the pipelineDirect link to heading(run-the-pipeline)

Save the pipeline, select **Run**, and then select **Run Pipeline**.

While the build runs, you can observe the logs. When Sauce Connect is ready, the health check step prints `SC ready`.

### YAML exampleDirect link to heading(yaml-example)

The following YAML defines the Build stage created in this topic. A complete Harness CI pipeline would have additional steps after the Run step that build code, run tests, push images, and so on. Some or all of these steps might interact with the Sauce Labs Proxy service running in the background.

## TroubleshootingDirect link to heading(troubleshooting)

Sauce Connect health check does not return a successful response

Sauce Connect may need more time to establish a secure tunnel connection. Increase the polling interval in the `until` command. If the issue persists, verify that your `SAUCE_USERNAME` and `SAUCE_ACCESS_KEY` values are correct and that the secret reference expression matches your secret's ID.

Port binding error on Harness Cloud build infrastructure

Harness Cloud requires explicit port bindings for Background steps. Confirm that the port binding `"8032": "8032"` is set on the Background step. Port bindings are not required for Kubernetes cluster build infrastructure. Go to for more details.

## Next stepsDirect link to heading(next-steps)
- Go to [Background step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) to review all available configuration options
- Go to [Run health checks on background services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md) to run health checks on multiple services in parallel
- Go to [Dependency management strategies](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/dependency-mgmt-strategies.md) for an overview of dependency management options

| [Previous Run a LocalStack service](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/ci-localstack-background-step.md) | [Next Run multiple PostgreSQL instances in Background steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/multiple-postgres.md) |

Last updated 1 month ago

Was this helpful?
```bash
until [ "$(curl -s -o /dev/null -w ''%{http_code}'' localhost:8032/readiness)" == "200" ]
do
 sleep 2
done
echo "SC ready"
```
```bash
stages:
 - stage:
   name: build
   identifier: build
   description: ""
   type: CI
   spec:
    cloneCodebase: false ## Clone codebase is disabled for this example.
    platform: ## This stage uses Harness Cloud build infrastructure.
     os: Linux
     arch: Amd64
    runtime:
     type: Cloud
     spec: {}
    execution:
     steps:
      - step: ## Background step runs the Sauce Connect Docker image.
        type: Background
        name: Sauce Connect
        identifier: Sauce_Connect
        spec:
         connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
         image: saucelabs/sauce-connect
         shell: Sh
         envVariables:
          SAUCE_USERNAME: YOUR_SAUCE_LABS_USERNAME
          SAUCE_ACCESS_KEY: <+secrets.getValue('Sauce_Access_Key')>
         portBindings:
          "8032": "8032"
      - step: ## Run step checks that Sauce Connect is healthy before allowing other steps to run.
        type: Run
        name: Wait for SC
        identifier: Wait_for_SC
        spec:
         shell: Bash
         command: |-
          until [ "$(curl -s -o /dev/null -w ''%{http_code}'' localhost:8032/readiness)" == "200" ]
          do
           sleep 2
          done
          echo "SC ready"
```
```bash
stages:
 - stage:
   name: build
   identifier: build
   description: ""
   type: CI
   spec:
    cloneCodebase: false ## Clone codebase is disabled for this example.
    infrastructure: ## This pipeline uses a Kubernetes cluster build infrastructure
     type: KubernetesDirect
     spec:
      connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR
      namespace: YOUR_KUBERNETES_NAMESPACE
      automountServiceAccountToken: true
      nodeSelector: {}
      os: Linux
    execution:
     steps:
      - step: ## Background step runs the Sauce Connect Docker image.
        type: Background
        name: Sauce Connect
        identifier: Sauce_Connect
        spec:
         connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
         image: saucelabs/sauce-connect
         shell: Sh
         envVariables:
          SAUCE_USERNAME: YOUR_SAUCE_LABS_USERNAME
          SAUCE_ACCESS_KEY: <+secrets.getValue('Sauce_Access_Key')>
      - step: ## Run step checks that Sauce Connect is healthy before allowing other steps to run.
        type: Run
        name: Wait for SC
        identifier: Wait_for_SC
        spec:
         connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
         image: curlimages/curl:7.83.1
         shell: Sh
         command: |-
          until [ "$(curl -s -o /dev/null -w ''%{http_code}'' localhost:8032/readiness)" == "200" ]
          do
           sleep 2
          done
          echo "SC ready"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In Harness CI, you use [Background steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) to [manage services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/dependency-mgmt-strategies.md) that need to run for the entire lifetime of a Build stage. To demonstrate how you can use Background steps, this topic explains how to run [Sauce Connect Proxy](https://docs.saucelabs.com/secure-connections/sauce-connect/) in a Background step. [Sauce Labs](https://saucelabs.com/) is a web and mobile application automated testing platform. Sauce Connect Proxy can run as a Background step in your Harness CI pipeline, and act as a proxy server between a Sauce Labs infrastructure and your CI pipeline.