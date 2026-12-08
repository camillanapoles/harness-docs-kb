---
title: "step-run"
path: /open-source/use-harness-open-source/pipelines-1/reference/step-run.md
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

Run step.

```
steps:
- type: run
 spec:
  script: go build
  container: golang
```
Run step with container details.

| [Previous Step: background](../../../../open-source/use-harness-open-source/pipelines-1/reference/step-background.md) | [Next Registries](../../../../open-source/use-harness-open-source/registries.md) |

Last updated 7 days ago

Was this helpful?
```
steps:
- type: run
 spec:
  script: go build
  container:
   image: golang
   pull: if-not-exists
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.