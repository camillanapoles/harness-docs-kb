---
title: "step-background"
path: /open-source/use-harness-open-source/pipelines-1/reference/step-background.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
## PropertiesDirect link to heading(properties)
- **script** - *string*
The script to run.
- **shell** - *string*
The shell in which the script is run
**enum values:**
 - `sh`
 - `bash`
 - `powershell`
 - `pwsh`
- **envs** - *map\[string\]string*
The environment variables.
- **container** - *Container, string*
The container in which the script is run
- **mount** - *Mount*
The volumes mounted into the container

## ExamplesDirect link to heading(examples)

Background step.

```
steps:
- name: redis
 type: background
 spec:
  container: redis
```
Background step with container details.

| [Previous Step: plugin](../../../../open-source/use-harness-open-source/pipelines-1/reference/step-plugin.md) | [Next Step: run](../../../../open-source/use-harness-open-source/pipelines-1/reference/step-run.md) |

Last updated 7 days ago

Was this helpful?
```
steps:
- name: redis
 type: background
 spec:
  container:
   image: redis
   workdir: /opt/redis
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.