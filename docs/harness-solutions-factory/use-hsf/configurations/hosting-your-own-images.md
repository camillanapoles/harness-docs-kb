---
title: "hosting-your-own-images"
path: /harness-solutions-factory/use-hsf/configurations/hosting-your-own-images.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
### Where the images liveDirect link to heading(where-the-images-live)

HSF's plugin images are published publicly on Docker Hub under the [`harnesssolutionfactory`](https://hub.docker.com/u/harnesssolutionfactory) organization. Each image also publishes semantic version tags \(for example `v1.7.7`\) alongside `latest`, and a matching Cosign signature tag for each version. Mirror by digest or version tag rather than `latest`, so an HSF upgrade does not silently change which image version you are running.

### Mirror the imagesDirect link to heading(mirror-the-images)
1. Pull each image \(and its signature tag, if your policy verifies signatures\) from Docker Hub.
2. Push it to your private registry, keeping the image name unchanged. Harness matches images by name; renaming an image during the mirror breaks the reference HSF pipelines expect.
3. Confirm whether your registry is a pull-through cache, which needs no further path changes, or a hosted/local repository, which does require the path changes described in the next section.

### Point HSF at your registryDirect link to heading(point-hsf-at-your-registry)

Update the `hsf_pipeline_connector_ref` variable in the **Harness Pilot Light** and **Solutions Factory** workspaces to reference your registry's connector, following the same steps as .

When using a private registry, you also need to provide the fully qualified image path, which is the registry hostname plus the image path, rather than just the image name. Go to the to review how the container registry and image fields are resolved.

| [Previous Configuring Stage Infrastructure](../../../harness-solutions-factory/use-hsf/configurations/configuring-stage-infra.md) | [Next Convert Your HSF Installation to Use Kubernetes](../../../harness-solutions-factory/use-hsf/configurations/converting-to-kubernetes.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If your organization requires all container images to come from an internal registry, you can mirror the images Harness Solutions Factory uses and point HSF at your mirror instead of Docker Hub. This requires running HSF on your own Kubernetes infrastructure. Go to [Convert your HSF installation to use Kubernetes](../../../harness-solutions-factory/use-hsf/configurations/converting-to-kubernetes.md) to set that up first.