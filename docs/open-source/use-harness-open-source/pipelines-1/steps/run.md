---
title: "run"
path: /open-source/use-harness-open-source/pipelines-1/steps/run.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
## EditorDirect link to heading(editor)
1. From the pipeline editor, select **Run** from the **Select a step** menu on the right
2. Enter a name for the step in the **Name** field
3. Add the necessary commands in the **Script** field
4. Optionally select a shell from the **Shell** drop-down menu
5. Expand the **Container** section and fill in the required fields, then select **Add**

The run step will be added in the pipeline editor.

Run step commands are executed inside the root directory of your git repository.

The root directory of your git repository, also called the workspace, is shared by all steps in your pipeline.

## ManualDirect link to heading(manual)

You can optionally add plugin steps directly to your pipeline file manually.

This pipeline runs `go build` and `go test` commands in the golang Docker image.

```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: run
    spec:
     container: golang
     script: |
      go build
      go test
```
| [Previous Plugin](../../../../open-source/use-harness-open-source/pipelines-1/steps/plugin.md) | [Next Triggers](../../../../open-source/use-harness-open-source/pipelines-1/triggers.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Run steps](../../../../open-source/use-harness-open-source/pipelines-1/reference/step-run.md) define a series of shell commands.

Run steps define a series of shell commands.