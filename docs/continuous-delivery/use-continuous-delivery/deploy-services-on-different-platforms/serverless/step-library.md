---
title: "step-library"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library.md
depth: 4
in_degree: 5
out_degree: 9
images_b64: 0
---
## Containerized stepsDirect link to heading(containerized-steps)

A containerized deploy uses a step group with these steps. Each step uses an image and shares the [common settings](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md).

| [Download Manifests](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/download-manifests.md) | [Serverless Prepare Rollback](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-prepare-rollback.md) | [Serverless Package](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-package.md) | [Serverless Deploy](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-deploy.md) | [Serverless Rollback](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-rollback.md) | [Common settings for containerized steps](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md) |
* * *

## Non-containerized stepsDirect link to heading(non-containerized-steps)

A non-containerized deploy uses these two steps. Harness adds both steps for you.

| [Serverless Lambda Deploy](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-lambda-deploy.md) | [Serverless Lambda Rollback](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-lambda-rollback.md) |

| [Previous Serverless Framework image build](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-image-build.md) | [Next Common settings for containerized steps](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md) |

Last updated 20 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You add these steps to the **Execution** section of a Serverless Lambda stage. Each containerized step runs in an image that you pick. Each non-containerized step runs on a Harness Delegate with Serverless installed.