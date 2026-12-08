---
title: "kustomize-faqs"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kustomize/kustomize-faqs.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
#### What is Kustomize, and how does it relate to Harness Next-Gen?Direct link to heading(what-is-kustomize-and-how-does-it-relate-to-harness-next-gen)

Kustomize is a Kubernetes-native configuration management tool that simplifies the customization of Kubernetes manifests. In Harness Next-Gen, Kustomize is used to manage and customize Kubernetes manifests for deployments.

#### What are Kustomize overlays, and why are they useful?Direct link to heading(what-are-kustomize-overlays-and-why-are-they-useful)

Kustomize overlays are a way to customize and extend Kubernetes manifests without modifying the original base manifests. Overlays allow you to apply environment-specific configurations, such as namespace, labels, and resource limits, to the base manifests, making it easier to manage different environments \(e.g., dev, test, prod\) within a single repository.

#### Can I use variables and secrets with Kustomize overlays in Harness?Direct link to heading(can-i-use-variables-and-secrets-with-kustomize-overlays-in-harness)

Yes, you can use Harness variables and secrets in your Kustomize overlays to parameterize configurations and securely manage sensitive data.

#### What is the deployment process for Kustomize-based applications in Harness Next-Gen?Direct link to heading(what-is-the-deployment-process-for-kustomize-based-applications-in-harness-next-gen)

When you deploy a Kustomize-based application in Harness, Harness will automatically apply the specified overlay based on the target environment, ensuring that the Kustomized Kubernetes manifests are deployed correctly.

#### Can I preview and validate Kustomize manifests in Harness before deployment?Direct link to heading(can-i-preview-and-validate-kustomize-manifests-in-harness-before-deployment)

Yes, Harness provides a preview and validation feature for Kustomize manifests, allowing you to review and validate the customized manifests for correctness before initiating a deployment.

#### What are the benefits of using Kustomize manifest with Harness Next-Gen for Kubernetes deployments?Direct link to heading(what-are-the-benefits-of-using-kustomize-manifest-with-harness-next-gen-for-kubernetes-deployments)

Using Kustomize with Harness simplifies the management of Kubernetes manifests by providing a declarative and version-controlled approach to customizations. It ensures consistency across environments and simplifies the deployment process.

#### What Kustomize binary versions Harness Support?Direct link to heading(what-kustomize-binary-versions-harness-support)

Harness includes Kustomize binary versions 3.5.4 and 4.0.0. By default, Harness uses 3.5.4. To use 4.0.0, you must enable the feature flag NEW\_KUSTOMIZE\_BINARY in your account

#### What are the constraints regarding Kustomize build commands within Harness, specifically in terms of supported commands and their functionality?Direct link to heading(what-are-the-constraints-regarding-kustomize-build-commands-within-harness-specifically-in-terms-of)

Harness supports the Kustomize `build` command only. The Kustomize `build` command builds a kustomization target from a directory or URL. Please read more on this in the following

#### Can I design a pipeline to deploy Helm charts hosted in a remote private Helm registry and using Kustomize to patch the Helm charts?Direct link to heading(can-i-design-a-pipeline-to-deploy-helm-charts-hosted-in-a-remote-private-helm-registry-and-using-kus)

Native Helm doesn't support Kustomize; however, you could use for this.

| [Previous Deploy to Kubernetes using Kustomize](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kustomize/use-kustomize-for-kubernetes-deployments.md) | [Next Azure](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article addresses some frequently asked questions about Kustomize deployments in Harness.