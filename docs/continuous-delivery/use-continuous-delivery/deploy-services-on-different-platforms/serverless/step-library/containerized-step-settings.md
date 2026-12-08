---
title: "containerized-step-settings"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md
depth: 5
in_degree: 6
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to add the Docker Registry connector that the steps use.
- The settings that every containerized Serverless step includes.
* * *

## Harness Docker Registry connector for all stepsDirect link to heading(harness-docker-registry-connector-for-all-steps)

Most steps in the containerized step group need a Harness connector to a container registry and an image to run.

You can create the connector in any step and then select it in the other steps. You can also create it on its own and select it in every step. You select the image in each step.

For steps on adding a Docker Registry connector, go to [Docker Connector Settings Reference](../../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/ref-artifact-repositories/docker-registry-connector-settings-reference.md).
* * *

## Common settings for all stepsDirect link to heading(common-settings-for-all-steps)

Every containerized step includes these settings:
- **Image Pull Policy:** Select an option to set the pull policy for the image:
 - **Always:** Each time the kubelet launches a container, it queries the container image registry to resolve the name to an image digest. If the kubelet has an exact digest cached locally, it uses the cached image. Otherwise, it pulls the image with the resolved digest and uses that image to launch the container.
 - **If Not Present:** The kubelet pulls the image only if it is not already present locally.
 - **Never:** The kubelet assumes the image exists locally and does not try to pull it.
- **Privileged:** The standard `privileged` property for Kubernetes `securityContext`.
 - When you enable this setting, the container gets elevated privileges on the underlying host. The container can use all Linux kernel capabilities and devices, as if it ran outside the container. This removes the isolation that the container runtime provides and can pose security risks if you are not careful.
- **Environment Variables:** You can inject environment variables into a container and use them in the **Command** script. Enter a **Name** and **Value** for each variable.
 - Reference an environment variable in the **Command** script by its name. A Bash script uses `$var_name` or `${var_name}`. A Windows PowerShell script uses `$Env:varName`.
- **Pre Execution Command:** The Pre Execution command runs before your Serverless step. Use this field to install any dependencies the plugin needs before it runs. For example, you can install any package spec with npm.

**Latest images only**

The Pre Execution command runs only with the latest [Harness runtime support images](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-step-images.md).
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Serverless step library](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library.md) to configure each step.

| [Previous Step library](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library.md) | [Next Download Manifests](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/download-manifests.md) |

Last updated 20 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Every containerized Serverless step needs a container registry connector and an image. All of these steps also share a set of common settings, which this page describes.