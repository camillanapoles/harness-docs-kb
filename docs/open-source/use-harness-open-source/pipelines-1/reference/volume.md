---
title: "volume"
path: /open-source/use-harness-open-source/pipelines-1/reference/volume.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## PropertiesDirect link to heading(properties)
- **name** - *string*
The volume name
- **type** - *string*
The volume type
**enum values:**
 - `claim`
 - `config-map`
 - `temp`
 - `host`
- **spec** - *string*
The volume type specification.

## ExamplesDirect link to heading(examples)

```
volumes:
- type: volume
 spec: temp
 spec: {}
```
```
volumes:
- type: volume
 spec: host
 spec:
  path: /path/on/host/machine
```
| [Previous Container](../../../../open-source/use-harness-open-source/pipelines-1/reference/container.md) | [Next Pipeline Options](../../../../open-source/use-harness-open-source/pipelines-1/reference/pipeline-options.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.