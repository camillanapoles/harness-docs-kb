---
title: "step-plugin"
path: /open-source/use-harness-open-source/pipelines-1/reference/step-plugin.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## PropertiesDirect link to heading(properties)
- **name** - *string*
The plugin name to load.
- **inputs** - *object*
The plugin inputs.

## ExamplesDirect link to heading(examples)

```
steps:
- type: plugin
 spec:
  name: slack
  inputs:
   channel: engineering
   token: ${{ secrets.get("token") }}
```
| [Previous Stage: type ci](../../../../open-source/use-harness-open-source/pipelines-1/reference/stage-type-ci.md) | [Next Step: background](../../../../open-source/use-harness-open-source/pipelines-1/reference/step-background.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.