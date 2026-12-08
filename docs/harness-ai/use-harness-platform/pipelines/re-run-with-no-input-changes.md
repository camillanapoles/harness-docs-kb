---
title: "re-run-with-no-input-changes"
path: /harness-ai/use-harness-platform/pipelines/re-run-with-no-input-changes.md
depth: 3
in_degree: 3
out_degree: 6
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to for a pipeline.
- How to using different rerun options.
- How fixed inputs on rerun works with , , , and .
* * *

### Before you beginDirect link to heading(before-you-begin)
- **Harness project**: You need an existing project. Go to [Organizations and Projects](../../../harness-ai/use-harness-platform/organizations-and-projects.md) to create one.
- **Pipeline**: You need an existing pipeline. Go to [Create your first pipeline](https://app.gitbook.com/s/iHCl4N3pQkjhOYjQoOs7/harness-platform-resources/pipelines/harness-yaml-quickstart) to set one up.
- **Pipeline permissions**: You need **Pipeline: Create/Edit** permission to configure settings and **Pipeline: Execute** permission to rerun pipelines. Go to [RBAC in Harness](../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) to configure pipeline permissions.
* * *

### Enable fixed inputs on rerunDirect link to heading(enable-fixed-inputs-on-rerun)

Perform the following steps to enable fixed inputs on rerun for a pipeline:
1. In Harness, open your pipeline in Pipeline Studio.
2. In the Pipeline Studio Visual Editor, select **Advanced Options**.
3. In the **Re-run Settings** section, select **Yes** for **Is Input Data uneditable when rerunning?**.

4. Select **Save** to save the pipeline.

When you select **Yes**, Harness automatically adds the following field to your pipeline YAML:

YAML example

**SETTING EVALUATION**

The setting value is always determined based on the latest version of the pipeline YAML, not the YAML used during the original execution. If you modify the **Is Input Data uneditable when rerunning?** setting after the first execution, the change takes effect during the rerun, even if the original execution had a different configuration.
* * *

### Rerun pipeline with fixed inputsDirect link to heading(rerun-pipeline-with-fixed-inputs)

When you enable fixed inputs on rerun, the feature applies to all rerun types. When you rerun the pipeline, you see a banner message stating **Inputs to this Pipeline are not editable during reruns**, which indicates that you cannot change the inputs for the pipeline.

The following rerun options support fixed inputs:

#### Rerun entire pipelineDirect link to heading(rerun-entire-pipeline)

When you rerun the entire pipeline, all inputs remain fixed and cannot be modified.



#### Rerun from specific stageDirect link to heading(rerun-from-specific-stage)

When you rerun from a specific stage, all inputs remain fixed and cannot be modified.



#### Rerun from last failed stageDirect link to heading(rerun-from-last-failed-stage)

When you rerun from the last failed stage, all inputs remain fixed and cannot be modified.


* * *

### Pipeline templatesDirect link to heading(pipeline-templates)

When using pipeline templates, you can enable fixed inputs on rerun while creating the pipeline template. You cannot add this setting in a pipeline that uses a pipeline template. The setting must be configured in the template itself.
* * *

### Remote pipelinesDirect link to heading(remote-pipelines)

For remote pipelines, the behavior is the same as inline pipelines. Enable the **Is Input Data uneditable when rerunning?** setting in the **Re-run Settings** section to prevent input changes during rerun.
* * *

### Pipeline chainingDirect link to heading(pipeline-chaining)

Pipeline chaining behavior depends on the parent pipeline settings. If the **Is Input Data uneditable when rerunning?** option in the parent pipeline is set to **No**, the inputs in the child pipeline remain editable, even if the child pipeline has the **Is Input Data uneditable when rerunning?** option set to **Yes**.

The parent pipeline settings override the child pipeline rerun input editability, allowing inputs to be modified in the child pipeline during a rerun.
* * *

### API call behaviorDirect link to heading(api-call-behavior)

When fixed inputs on rerun is enabled, the [API call to rerun](https://apidocs.harness.io/pipeline-execution/rerun-stages-execution-of-pipeline) the pipeline ignores any inputs provided in the request.

During normal reruns, inputs are sent again in the API call. However, when fixed inputs on rerun is enabled, the API ignores any inputs provided in the request and uses the inputs from the original execution.
* * *

### Next stepsDirect link to heading(next-steps)
- [Run specific stages](../../../harness-ai/use-harness-platform/pipelines/run-specific-stage-in-pipeline.md): Select which stages to run during pipeline execution.
- [Runtime inputs](../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-inputs.md): Learn how runtime inputs work in pipelines.
- [Rerun with original definition and inputs](../../../harness-ai/use-harness-platform/pipelines/re-run-with-original-definition-and-inputs.md): Rerun pipelines with their original YAML definition.
* * *

| [Previous Move a pipeline between projects](../../../harness-ai/use-harness-platform/pipelines/move-a-pipeline-between-projects.md) | [Next Rerun pipeline with original definition and inputs](../../../harness-ai/use-harness-platform/pipelines/re-run-with-original-definition-and-inputs.md) |

Last updated 1 month ago

Was this helpful?
```
pipeline:
 name: My Pipeline
 identifier: My_Pipeline
 fixedInputsOnRerun: true # Prevent input changes during rerun
 stages:
  - stage:
    name: Build
    identifier: Build
    type: CI
    spec:
     # ... stage configuration ...
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can configure pipelines to prevent input changes during rerun. When you enable fixed inputs on rerun, the pipeline uses the same input values from the original execution and does not allow you to modify them.

Use this feature when you need consistency in rerun behavior or when input changes should be restricted after the initial execution.