---
title: "service"
path: /continuous-delivery/new-experience/deployment-entities/service.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## Service definitionDirect link to heading(service-definition)

Each service has a service definition that specifies the artifact, manifest files, and variables for a given deployment type, such as Kubernetes or Helm. When you add a service to a pipeline stage, you can override any of these values for that specific deployment.

**Pre-built artifacts**

Harness Deployments focuses on deploying pre-built artifacts. If you need to build artifacts first, use Harness Builds steps.

## Service hooksDirect link to heading(service-hooks)

A service hook runs a custom script immediately before or after a specific point in the deployment lifecycle. Use a hook to inject logic that Harness's built-in steps can't express on their own — for example, writing an extra file into the manifest directory before it's rendered, or running a custom validation after the steady state check confirms your workloads are ready.

Harness supports two hook types:
- **Pre Hook** runs before the selected action.
- **Post Hook** runs after the selected action.

You can attach a hook to one or more of these actions: **Fetch Files**, **Template Manifest**, and **Steady State Check**. Each action exposes different context variables to your script — for example, `$MANIFEST_FILES_DIRECTORY` for Fetch Files and Template Manifest, or workload-list variables such as `$MANAGED_WORKLOADS` for Steady State Check. The exact set of variables depends on your deployment type; see the linked pages below for the full list. You can add multiple hooks, and if more than one hook is declared for the same action and hook type, Harness runs them in the order they're declared. If a hook script exits with a non-zero status, the step fails and triggers your failure strategy.

Service hooks are configured under **Advanced** on the service, and are available for both Kubernetes and Native Helm services:
- Go to to configure service hooks for Kubernetes.
- Go to to configure service hooks for Native Helm.
* * *

## Create a serviceDirect link to heading(create-a-service)

In the Harness application, expand **Deployments** in the left navigation and select **Services** to open the list of services for the project.

The services list shows every service in the project, along with its deployment type and when it was created or last modified. Use the search box or **Add filter** to narrow the list, sort by **Last modified**, and use **Columns** to choose which columns appear in the table.

To create a service, select **\+ Create service** and complete the following steps.
1. Choose a **Deployment Target**, such as Kubernetes or Helm. Harness uses this to set the service's deployment type.
2. Enter a **Name** for the service, or select the name Harness suggests.
3. Choose a **Storage** option for the service definition. **Inline** stores the manifest and configuration directly on the service.
4. Optionally, select **More options** to add **Metadata**, such as a description and tags.
5. Select **Create**.

Harness creates the service and opens its detail page.

## View and manage a serviceDirect link to heading(view-and-manage-a-service)

A service's detail page has two tabs. **Configuration** shows the service name, service ID, deployment type, and when the service was created and last modified, along with its manifests, artifact sources, and variables. **References** shows which pipelines use the service.

To change a service's configuration, select **⋮** \(show more actions\) on the service's detail page, then select **Edit**. The edit panel lets you update the manifest, add an additional override file, and set the artifact source and sidecar for the deployment type. Under **Advanced**, you can add config files and variables, and under **Metadata**, you can update the description and tags. Select **Apply changes** to save.

You can also select **Clone** or **Delete** from the same **⋮** menu to copy or remove the service.

## Service-level failure handlingDirect link to heading(service-level-failure-handling)

You can set a failure strategy directly on a service so that Harness reacts to a failure while resolving the service, before any infrastructure or execution steps run.

Go to [Failure strategy](../../../continuous-delivery/new-experience/deployment-entities/service/failure-strategy.md) to configure `on-failure` rules at the service level.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Failure strategy](../../../continuous-delivery/new-experience/deployment-entities/service/failure-strategy.md) to configure what happens when service resolution fails.
- Go to [Deployments overview](../../../continuous-delivery/new-experience/new-to-deployments/overview.md) to review how services fit into the overall pipeline model.

| [Previous ECS Scale step](../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-scale.md) | [Next Failure strategy](../../../continuous-delivery/new-experience/deployment-entities/service/failure-strategy.md) |

Last updated 11 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Harness service represents what you deploy. It holds the artifact reference, the manifests or specifications, configuration files, and service-level variables that describe your application.

Services exist independently of pipelines. You define a service once and reuse it across multiple stages, pipelines, and environments without duplicating configuration.