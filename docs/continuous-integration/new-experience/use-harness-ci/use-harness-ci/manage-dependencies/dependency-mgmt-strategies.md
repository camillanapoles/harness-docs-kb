---
title: "dependency-mgmt-strategies"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/dependency-mgmt-strategies.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to use Background steps to run single or multiple service instances
- How to combine Background steps with health checks for reliable pipeline execution
- Alternative approaches for managing dependencies in Harness CI

## Before you beginDirect link to heading(before-you-begin)
- A [Harness CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md)

You can run a single instance of a service or multiple instances. For examples of these configurations, go to:
- [Run a Sauce Connect Proxy service](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/ci-saucelabs-background-step.md)
- [Run a LocalStack service](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/ci-localstack-background-step.md)
- [Run multiple PostgreSQL instances](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/multiple-postgres.md)
- [Run Docker-in-Docker in a Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md)

Harness recommends [running health checks on background services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md) so that you can ensure the service is running before attempting to interact with it. This can prevent build failures when steps try to run commands on a service that is not yet running.

You can also manage dependencies through [caching and shared volumes](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md) or by installing dependencies in [Run steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

## TroubleshootingDirect link to heading(troubleshooting)

Service is not ready when later steps try to connect

Add a health check Run step after each Background step that polls the service until it is ready. Go to [Run health checks on background services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md) for examples.

## Next stepsDirect link to heading(next-steps)
- Go to [Background step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) to configure a Background step
- Go to [Run health checks on background services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md) to add health checks to your pipeline

| [Previous Manage Dependencies](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies.md) | [Next Background step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use [Background steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) to maintain long-running services over the duration of a stage.