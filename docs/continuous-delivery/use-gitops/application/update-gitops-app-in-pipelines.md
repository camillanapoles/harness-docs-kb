---
title: "update-gitops-app-in-pipelines"
path: /continuous-delivery/use-gitops/application/update-gitops-app-in-pipelines.md
depth: 3
in_degree: 2
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a pipeline.
- How to at design time or runtime.
- How to for Kubernetes, Helm, and Kustomize applications.
- How to with runtime inputs.
- How to after the step runs.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **GitOps Application:** Create a GitOps Application for the source type you want to update. Go to to create one.
- **Pipeline stage:** Use a deployment stage with GitOps enabled.
- **App type:** Know whether the GitOps Application uses Kubernetes, Helm, or Kustomize source settings. The app type you select at design time must match the application supplied at runtime.
* * *

## Add the Update GitOps App stepDirect link to heading(add-the-update-gitops-app-step)
1. In your pipeline, open the GitOps-enabled deployment stage.
2. In the stage execution, select 'Add Step'.
3. Select 'Update GitOps App'.
4. Enter a step name and timeout.
5. In 'Application', select the GitOps Application that you want to update, or select the runtime input icon to supply the application from an input set or when the pipeline runs.

After you add the step, Harness exposes editable fields for the GitOps Application source settings.
* * *

## Configure the application selectionDirect link to heading(configure-the-application-selection)

The 'Application' field controls how Harness determines the app type and which fields appear under the step.

### Select the application at design timeDirect link to heading(select-the-application-at-design-time)

When you select a GitOps Application directly in the step, Harness parses the application, detects its app type, and displays the fields for that type. Harness also shows the app type control with the detected type selected and locked.

Use this option when the same pipeline always updates the same GitOps Application.

### Supply the application at runtimeDirect link to heading(supply-the-application-at-runtime)

When you mark 'Application' as a runtime input, Harness cannot parse the application while you design the pipeline or template. Select the app type in the step so Harness can show the correct fields before the pipeline runs.

The available app types are:
- **Kubernetes:** Use this for GitOps Applications that use Kubernetes manifests.
- **Helm:** Use this for GitOps Applications that use Helm charts.
- **Kustomize:** Use this for GitOps Applications that use Kustomize.

**MATCH THE RUNTIME APP TYPE**

The app type you select at design time must match the GitOps Application supplied at runtime. If the runtime application uses a different type, the step fails and the step logs show the mismatch.

Runtime application selection works well for templates when every project or environment supplies a different application, but those applications use the same source type.
* * *

## Configure fields by app typeDirect link to heading(configure-fields-by-app-type)

Select the app type that matches the GitOps Application you plan to update. Each type exposes different fields.

Use Kubernetes when the GitOps Application source points to raw Kubernetes manifests.
- **Target Revision:** Enter the branch, tag, or commit SHA that Harness uses for the application source.
- **Revision type:** Select the revision type, such as 'Branch', 'Tag', or 'Commit'.

Use Helm when the GitOps Application source points to a Helm chart.
- **Target Revision:** Enter the branch, tag, chart version, or commit SHA that Harness uses for the application source.
- **Revision type:** Select the revision type, such as 'Branch', 'Tag', or 'Commit'.
- **Value Files:** Select or enter the Helm values files that the application uses.
- **Parameters:** Add Helm parameter name and value pairs.
- **File Parameters:** Add Helm file parameter names and value paths.

Use Kustomize when the GitOps Application source uses a Kustomize overlay.
- **Target Revision:** Enter the branch, tag, or commit SHA that Harness uses for the application source.
- **Revision type:** Select the revision type, such as 'Branch', 'Tag', or 'Commit'.
- **Images:** Add image overrides in Kustomize format, such as `nginx:1.27.0`.
- **Replicas:** Add replica overrides when you need to change workload replica counts.
* * *

## Use the step in a templateDirect link to heading(use-the-step-in-a-template)

For templates, mark 'Application' as a runtime input, then select the app type in the step configuration. Harness then exposes the app-specific fields in the template at design time, and the fields remain available in input sets.

Use this pattern when each pipeline run or project supplies its own GitOps Application:
1. Mark 'Application' as a runtime input.
2. Select the app type, such as 'Helm'.
3. Configure the fields for that app type, or mark individual values as runtime inputs.
4. Save the template.
5. In the input set, supply an application that uses the same app type.
6. Supply values for any runtime inputs under the app type fields.

The input set stores the values you provide under the app type fields. For example, if you select 'Helm', values under 'Parameters' and 'File Parameters' are available before the runtime application value resolves.
* * *

## Example YAMLDirect link to heading(example-yaml)

These examples show common `UpdateGitOpsApp` step configurations.

### Helm application with runtime application inputDirect link to heading(helm-application-with-runtime-application-input)

### Kustomize application with image overrideDirect link to heading(kustomize-application-with-image-override)
* * *

## Sync the updated applicationDirect link to heading(sync-the-updated-application)

The Update GitOps App step changes the GitOps Application source settings. Add a GitOps Sync step after it when you want Harness to sync those changes to the target cluster in the same pipeline.

Go to [Sync GitOps applications](../../../continuous-delivery/use-gitops/application/sync-gitops-applications.md) to configure the GitOps Sync step.
* * *

## Next stepsDirect link to heading(next-steps)
- [Sync GitOps applications](../../../continuous-delivery/use-gitops/application/sync-gitops-applications.md): Sync the application after the Update GitOps App step changes its source settings.
- [Manage GitOps applications](../../../continuous-delivery/use-gitops/application/manage-gitops-applications.md): Review the application dashboard and other application operations.

| [Previous Manage GitOps application access with labels](../../../continuous-delivery/use-gitops/application/manage-permissions.md) | [Next OPA policy support for GitOps applications](../../../continuous-delivery/use-gitops/application/opa-policy-support.md) |

Last updated 1 month ago

Was this helpful?
```
- step:
  type: UpdateGitOpsApp
  name: Update GitOps App
  identifier: Update_GitOps_App
  spec:
   applicationName: <+input>
   agentId: <+input>
   targetRevision: <+input>
   helm:
    valueFiles:
     - values.yaml
    parameters:
     - name: image.tag
      value: <+input>
    fileParameters: []
  timeout: 10m
```
```
- step:
  type: UpdateGitOpsApp
  name: Update Rollout Image
  identifier: Update_Rollout_Image
  spec:
   applicationName: app-rollout-example
   agentId: qaargoagent
   targetRevision: main
   kustomize:
    images:
     - argoproj/rollouts-demo:blue
    replicas: []
  timeout: 10m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Update GitOps App step lets a Harness pipeline change the source settings for a GitOps Application before you sync it. Use this step when a pipeline or template must set the target revision, Helm values, Kustomize image values, or other app properties without a direct Git commit.

This step does not edit files in your Git repository. It updates the GitOps Application configuration that Harness uses, then a GitOps Sync step can sync the updated application to the target cluster.

You can select the GitOps Application at design time, or mark the Application field as a runtime input for templates and input sets. When you use a runtime input, select the app type at design time so Harness can expose the correct fields in the step configuration.