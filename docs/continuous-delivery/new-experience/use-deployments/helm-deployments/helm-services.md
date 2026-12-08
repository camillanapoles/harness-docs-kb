---
title: "helm-services"
path: /continuous-delivery/new-experience/use-deployments/helm-deployments/helm-services.md
depth: 4
in_degree: 13
out_degree: 5
images_b64: 0
---
### Create a Helm serviceDirect link to heading(create-a-helm-service)
1. Go to **Deployments**, expand the drop-down, and select **Services** under **Resources**.
2. Select **Create Service**.
3. In the **Create service** panel, select **Native Helm** from the **Deployment Target** drop-down.
4. Harness auto-generates a name and ID. You can change both.
5. Under **Storage**, choose **Inline** \(Harness stores the service configuration\) or a Git repository.
6. Configure manifests, additional override files, artifact sources, and sidecars as described in the sections below.
7. Expand **Advanced** to add config files, variables, and service hooks.
8. Select **Create**.
* * *

### Add a manifestDirect link to heading(add-a-manifest)

Select **\+ Add** under **Manifest**. Native Helm services support one manifest type: **Helm Chart**.

#### Helm ChartDirect link to heading(helm-chart)

Use this type for a Helm chart stored in a Harness Code repository, Git provider, HTTP Helm repository, S3 bucket, or GCS bucket. The available fields vary by source.

**Common fields \(all sources\)**

Field

Description

**ID**

A unique identifier for this manifest within the service.

**Helm Version**

Select **V3**.

**Harness Code, GitHub, Git, GitLab, Bitbucket, Azure Repos**

**Source**

Select the Git provider. Requires a Harness connector for that provider.

**Repository**

The repository that contains your chart.

**Fetch**

Select **Branch** to track a branch head, or **Commit** to pin to a specific SHA.

**Branch / Commit**

The branch name or commit SHA.

**Chart Path**

The path to the chart folder from the root of the repository. Harness expects a `Chart.yaml` at this path.

**Amazon S3**

**Connector**

A Harness AWS connector with `s3:GetObject` and `s3:ListBucket` permissions.

**Region**

The AWS region where the bucket is located.

**Bucket Name**

The name of the S3 bucket.

**Folder Path**

The path to the chart folder or `.tgz` file within the bucket.

**Google Cloud Storage**

A Harness GCP connector with **Storage Object Viewer** role on the bucket.

The name of the GCS bucket.

**HTTP Helm**

A Harness Helm connector pointing to your Helm repository.

**Chart Name**

The name of the chart in the repository.

**Chart Version**

The chart version to deploy. Supports a fixed value, runtime input, or an expression.

Expand **Advanced** under the manifest form to add values override files. Harness merges these at render time; later files take priority over earlier ones.
* * *

### Add an additional override fileDirect link to heading(add-an-additional-override-file)

Override files let you layer values on top of your base chart at deploy time without modifying the chart itself. Useful for environment-specific configuration.

Select **\+ Add** under **Additional override file**. Set **Type** to **Values YAML**, choose a source, and fill in the source-specific fields \(same set as the manifest form\). When an override file is present, its values take priority over matching keys in the chart's default `values.yaml`.

You can add multiple override files. Harness merges them in the order listed; later files take priority over earlier ones.
* * *

### Add an artifact sourceDirect link to heading(add-an-artifact-source)

Artifact sources define the container image that Harness injects into your chart at deploy time. Reference the primary artifact image in your `values.yaml`:
- CEL: `${{artifacts.primary.image}}`
- JEXL: `<+artifacts.primary.image>`

If you hardcode the image directly in your chart templates, Harness ignores any artifact sources defined in the service.

Select **\+ Add** under **Artifact source**, choose a type, then configure the connector and image details.

A Harness Docker Registry connector.

**Image Path**

The full image path, for example `library/nginx` or `myorg/myapp`. Wildcards are not supported.

**Tag**

The image tag. Supports a fixed value, runtime input, or a Harness expression.

**Digest**

Optional. Pin the image to a specific digest or SHA value.

A Harness AWS connector with ECR read permissions.

The AWS region where the ECR repository is located.

The repository name, for example `my-app`.

The image tag.

The AWS IAM user or role requires the `AmazonEC2ContainerRegistryReadOnly` policy.

A Harness Nexus connector.

The name of the Nexus repository.

**Repository Format**

Select **Docker**.

**Artifact Path**

The path to the artifact within the repository.

The Nexus user requires the `nx-repository-view-*_*_*` privilege and **Repository Browser** access.

A Harness Artifactory connector.

**Repository URL**

The URL from the `docker login` command in Artifactory's **Set Me Up** settings.

The repository name \(the first segment of the full artifact path\).

A Harness Azure connector with the **Reader** role at the subscription or resource group level.

**Subscription Id**

The Azure subscription ID.

**Registry**

The ACR registry name.

The repository within the registry.

**ACR IMAGE LIMITS**

Harness supports up to 500 images from an ACR repository. If you connect via the generic Docker connector, the limit is 100.

A Harness GCP connector.

**Repository Type**

The format of the artifact, for example **docker**.

**Project**

The GCP project ID.

The region where the repository is located.

**Repository Name**

The name of the Artifact Registry repository.

**Package**

The artifact name.

**Version**

The version or tag. Supports **Value** or **Regex** matching.

The GCP service account or delegate requires the **Artifact Registry Reader** role.

A Harness GitHub connector with API access enabled and a personal access token \(PAT\) with `read:packages` scope.

**Package Type**

Select **container**.

**Package Name**

The name of the GitHub package.

The package version.

**SUPPORTED PACKAGE TYPES**

Only the `container` \(Docker\) package type is currently supported for GitHub Packages.

For artifact repositories that Harness does not natively support, provide a script that queries your repository's API and outputs a JSON array. Harness reads the result from the `$HARNESS_ARTIFACT_RESULT_PATH` variable and maps a key to the build version.
* * *

### Add a sidecarDirect link to heading(add-a-sidecar)

Sidecar definitions specify images for containers that run alongside your main application container. Select **\+ Add** under **Sidecar** and configure an artifact source using the same registry types listed above.

The sidecar form requires an **ID** that uniquely identifies it within the service. Reference the sidecar image in your `values.yaml`:
- CEL: `${{artifacts.sidecars.<sidecar-id>.image}}`
- JEXL: `<+artifacts.sidecars.<sidecar-id>.image>`
* * *

### Advanced service optionsDirect link to heading(advanced-service-options)

Expand **Advanced** on the service to access options that apply across the entire service:
- **Config Files:** Attach configuration files such as properties files, certificates, or scripts. Supported sources: Harness Code, GitHub, Git, Bitbucket, and GitLab. Harness makes these available to the delegate at deploy time.
- **Variables:** Define service-level variables to use in values files and pipeline expressions. Variables support fixed values, runtime inputs, and expressions. Reference them as:
 - CEL: `${{serviceVariables.<name>}}`
 - JEXL: `<+serviceVariables.<name>>`
- **Service Hooks:** Run scripts at specific points in the service lifecycle. Go to for details.
* * *

### Configure service hooksDirect link to heading(configure-service-hooks)

A service hook runs a custom script immediately before or after a specific point in the deployment lifecycle. Use a hook to inject logic Harness's built-in steps can't express on their own — for example, writing an extra file into the chart directory before it's rendered, or running a custom validation after the steady state check confirms your workloads are ready.

Under **Advanced** > **Service Hooks**, select **\+ Add** and configure:

**Store Type**

Always **Inline**. Service hooks support only a script written directly in the service; a Git or other remote-stored script is not supported.

**Hook Type**

**Pre Hook** runs before the selected action. **Post Hook** runs after it.

A unique identifier for the hook.

**Actions**

One or more lifecycle points to attach the hook to: **Fetch Files**, **Template Manifest**, **Steady State Check**. Select multiple actions to run the same script at each of them.

**Content**

The shell script to run.

Each action exposes different context variables to your script:

Action

Context variables

**Fetch Files**

`$MANIFEST_FILES_DIRECTORY`: path to the downloaded chart files.

**Template Manifest**

`$MANIFEST_FILES_DIRECTORY`: path to the rendered chart templates.

**Steady State Check**

`$PLUGIN_WORKLOADS_LIST`, `$MANAGED_WORKLOADS`: comma-separated lists of the workloads Harness is tracking.

You can add multiple hooks, and configure a pre-hook, a post-hook, or both for the same action. If you add more than one hook for the same action and hook type, Harness runs them in the order they're declared. If a hook script exits with a non-zero status, the step fails and triggers your failure strategy.

Service hooks run for **Rolling**, **Canary**, and **Blue-Green** Helm deployment strategies.

Service hook scripts run inside a lightweight, dedicated container, not on the delegate. That container does not bundle the `helm` binary, so a hook can't run commands like `helm dependency build` or `helm secrets decrypt` — even though these appear as examples for the older, non-unified service hooks. Use a hook only for logic that a plain shell can do \(write/read files, call an API, `curl`, basic text processing\).

#### How hooks appear during executionDirect link to heading(how-hooks-appear-during-execution)

For any action you've hooked, Harness adds dedicated steps to the execution log that wrap the action. For example, hooking the **Steady State Check** action adds **Pre Steady State Check** and **Post Steady State Check** steps immediately before and after the **Steady State Check** step itself.

Inside those wrapping steps, the log reports how many hook scripts ran:

If you configure a pre-hook but no post-hook for an action \(or vice versa\), the step for the missing side logs that nothing ran:

If you don't configure any hook for an action, Harness skips the wrapping steps entirely — no extra steps or hook actions appear for that action.
* * *

### Use an existing serviceDirect link to heading(use-an-existing-service)

When you configure a stage, select **Existing** in the **Choose service** panel. Only Native Helm services appear when the stage deployment type is Native Helm.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Helm infrastructure](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-infrastructure.md) to configure environments and infrastructure definitions.
- Go to [Basic deployment](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic.md) to run a single-phase Helm upgrade.
- Go to [Canary deployment](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic/canary.md) to set up a staged rollout with canary release.
- Go to [Blue-green deployment](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic/blue-green.md) to perform a stage/production swap and rollback.

| [Previous Helm](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments.md) | [Next Helm infrastructure](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-infrastructure.md) |

Last updated 6 days ago

Was this helpful?
```
[INFO] Running 2 PreHook script(s)
[INFO] Running pre hook 1/2
pre1
[INFO] Running pre hook 2/2
pre2
```
```
[INFO] No PostHook scripts found
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Harness service for Native Helm represents the application you want to deploy. It holds the Helm chart source, values files, artifact sources, and sidecar definitions that Harness uses to run the Helm release.

Services are independent of pipelines; configure one once and reuse it across stages and pipelines.