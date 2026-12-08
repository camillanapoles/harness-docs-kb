---
title: "using-images-from-multiple-acr"
path: /continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/articles/using-images-from-multiple-acr.md
depth: 4
in_degree: 2
out_degree: 9
images_b64: 0
---
### ProblemDirect link to heading(problem)

Harness supports [pushing and pulling images from ACR](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-acr.md). If you have multiple ACRs, you might need to pull images from different ACRs in the same pipeline.

### SolutionDirect link to heading(solution)

If you have multiple ACRs, the solution depends on the images you are pulling.

#### Pull Harness-required images from a private registryDirect link to heading(pull-harness-required-images-from-a-private-registry)

When you run a Harness CI pipeline, Harness pulls [required CI images](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/harness-ci.md) from the public registry where they are stored. If desired, you can . This involves replicating the images into your own private registry, and then modifying the built-in Harness Docker connector \(ID: `harnessImage`\) to pull from your private registry.

#### Pull your own images from multiple ACRsDirect link to heading(pull-your-own-images-from-multiple-acrs)

To pull your own images from multiple ACRs, you can create one or more [Microsoft Azure connectors](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-a-microsoft-azure-connector.md) or [Docker connectors](../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) for your ACRs.

If your ACRs are under the same app registration or Azure subscription, then you can use one connector. If you need to pull images from ACRs in multiple app registrations or subscriptions, you need to create a separate connector for each app/subscription. Go to for details.

To pull images, use your connectors in **Run** steps or other steps where you need to pull images. If you created multiple connectors, you need to create a separate step for each connector. To optimize your pipeline, you can use [parallelism and looping strategies](../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) to execute multiple steps at once or repeat over the same commands with different connectors. You can also execute matrix steps in parallel for more time savings.

#### Push images to multiple ACRsDirect link to heading(push-images-to-multiple-acrs)

To push your own images to multiple ACRs, you can create one or more Azure or Docker connectors for your ACRs.
- **Azure connector:** To use the [Build and Push to ACR step](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-acr.md), you must use a [Microsoft Azure cloud provider connector](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-a-microsoft-azure-connector.md).
- **Docker connector:** If your ACRs are Docker V2 compliant and you want to use the [Build and Push to Docker step](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md), you must use a [Docker connector](../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) with the **Provider type** as **Other**.

If your ACRs are under the same app registration or Azure subscription, then you can use one connector. If you need to push images to ACRs in multiple app registrations or subscriptions, you need to create a separate connector for each app/subscription. Go to for details.

### Related conceptsDirect link to heading(related-concepts)
- [Build and push to ACR](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-acr.md)
- [Build and push to a Docker registry](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md)

| [Previous Use codebase connector's Git credentials in a CI Run step](../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/articles/use-git-credentials-from-codebase-connector-in-ci-pipelines-run-step.md) | [Next Continuous Integration \(CI\) FAQs](../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The harness does not have its own built-in container image registry to store and host container images. Instead, Harness relies on external container image registries, such as Docker Hub, Amazon Elastic Container Registry \(ECR\), Google Container Registry \(GCR\), or Azure Container Registry \(ACR\), to pull images during the deployment process.

When deploying applications using Harness, you specify the image repository and tag for each service or microservice you want to deploy. Then Harness pulls the specified images from your container image registry \(e.g., Docker Hub, ECR, GCR, ACR\) and deploys them to your target environment. Go to [Build and push artifacts and images](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-upload-an-artifact.md) for a list of supported container registries.