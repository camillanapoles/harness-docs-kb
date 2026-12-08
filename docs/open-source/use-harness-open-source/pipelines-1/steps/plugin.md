---
title: "plugin"
path: /open-source/use-harness-open-source/pipelines-1/steps/plugin.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
## EditorDirect link to heading(editor)
1. From the pipeline editor, select **Plugins** from the **Select a step** menu on the right
2. Scroll through the available plugins, or use the **Search** field, then select a plugin
3. Enter the necessary inputs in the fields provided, then select **Add**

The plugin step will be added in the pipeline editor.

## ManualDirect link to heading(manual)

You can optionally add plugin steps directly to your pipeline file manually.

This pipeline executes a `test` run step followed by a `notify` plugin step that uses the Slack plugin.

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
     container: node
     script: |-
      npm install
      npm test

   - name: notify
    type: plugin
    spec:
     name: slack
     inputs:
      webhook: ${{ secrets.get("slack_webhook") }}
```
| [Previous Background](../../../../open-source/use-harness-open-source/pipelines-1/steps/background.md) | [Next Run](../../../../open-source/use-harness-open-source/pipelines-1/steps/run.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Plugin steps](../../../../open-source/use-harness-open-source/pipelines-1/reference/step-plugin.md) perform pre-defined tasks as steps in your pipeline.

Plugin steps perform pre-defined tasks as steps in your pipeline.

Plugins can build and publish artifacts, send notifications, and more.