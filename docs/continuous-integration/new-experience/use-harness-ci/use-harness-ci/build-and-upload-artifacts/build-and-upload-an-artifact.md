---
title: "build-and-upload-an-artifact"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-upload-an-artifact.md
depth: 5
in_degree: 10
out_degree: 25
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to build and push images to container registries
- How to upload artifacts to cloud storage providers
- How to download artifacts into a pipeline workspace

## Before you beginDirect link to heading(before-you-begin)
- **Harness account**: You need a Harness account with CI module access.

You can use Harness CI to build image, push image, and upload artifacts, such as Docker images or test results. build your codebase and then push the resulting artifact to a container registry or cloud storage repo. upload any artifact.

### Build and pushDirect link to heading(build-and-push)

Build and Push steps build your codebase and then push the artifact to a repo. You can:
- [Build and push to Docker Hub or a Docker registry](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md)
- [Build and push to Azure Container Registry \(ACR\)](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-acr.md)
- [Build and push to Amazon Elastic Container Registry \(ECR\)](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ecr-step-settings.md)
- [Build and push to Google Artifact Registry \(GAR\)](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-gar.md)
- [Build and push to GitHub Container Registry \(GHCR\)](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ghcr.md)
- [Build and push to a JFrog Artifactory Docker registry](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-jfrog.md)

For other non-Docker upload locations, you can use a script in a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to build and upload the artifact.

You can also:
- [Build images without pushing](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md)
- [Build multi-architecture images](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md)
- [Use Docker Buildx Bake for advanced multi-registry builds](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/docker-buildx-bake.md)

Video: Add a Build and Push step

The following video demonstrates how to add a **Build and Push** step to a Harness CI pipeline.

### Kubernetes cluster build infrastructures require root accessDirect link to heading(kubernetes-cluster-build-infrastructures-require-root-access)

With Kubernetes cluster build infrastructures, Build and Push steps use [Chainguard's maintained Kaniko fork](https://github.com/chainguard-forks/kaniko/blob/main/README.md). Other build infrastructures use [drone-docker](https://github.com/drone-plugins/drone-docker/blob/master/README.md). Kaniko can run as non-root in many cases. Root access is only required when your Dockerfile performs privileged operations \(e.g., installing system packages, modifying root-owned directories\).

If your build runs as non-root \(`runAsNonRoot: true`\), and you want to run the Build and Push step as root, you can set **Run as User** to `0` on the Build and Push step to use the root user for that individual step only.

If your security policy does not allow running as root, go to [Build and push with non-root users](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md).

### Pull imagesDirect link to heading(pull-images)

You can pull and run images in your pipelines by declaring them in your steps' Image setting. For example, you could pull and run an image in a [Background step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) or [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

### Upload artifactsDirect link to heading(upload-artifacts)

Upload Artifacts steps upload artifacts. These steps do not include build commands. You can:
- [Upload artifacts to JFrog Artifactory non-Docker registries](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md)
- [Upload artifacts to GCS](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-gcs-step-settings.md)
- [Upload artifacts to S3](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3.md)
- [Upload artifacts to Sonatype Nexus](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-sonatype-nexus.md)
- [Upload Helm charts to container registries](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-helm-chart.md)
- [Send artifacts by email](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/drone-email-plugin.md)
- Run any upload script in a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) or [use plugins](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/explore-ci-plugins.md).

**ARTIFACTS TAB**

Regardless of how you upload artifacts, you can [publish any artifact URL to the Artifacts tab](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md).

### Download artifactsDirect link to heading(download-artifacts)

You can use Run steps and Plugin steps to download artifacts into your pipeline workspace.

For example:
- [Use the Download plugin](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/run-a-drone-plugin-in-ci.md)
- [Run any script in a Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md)
- [Manage dependencies](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies.md)
- [Caching and data sharing](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data.md)

## TroubleshootingDirect link to heading(troubleshooting)

What drives the Build and Push steps? What is kaniko?

Go to the .

Can I run Build and Push steps as root if my build infrastructure runs as non-root?

Go to the .

Build and Push to ECR step fails with error building image, failed to execute command, exec format error

Go to the .

## Next stepsDirect link to heading(next-steps)
- Go to [Build and push to Docker Hub](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) to build and push images to Docker Hub.
- Go to [Upload Artifacts to S3](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3.md) to upload artifacts to Amazon S3.
- Go to [Publish artifacts to the Artifacts tab](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md) to publish artifact URLs for easy access.

| [Previous Build Intelligence Overview](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-intelligence.md) | [Next Build and push](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.