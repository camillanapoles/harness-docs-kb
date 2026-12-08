---
title: "container"
path: /open-source/use-harness-open-source/pipelines-1/reference/container.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## PropertiesDirect link to heading(properties)
- **image** - *string*
The container image
- **credentials** - *Credentials*
The registry authentication credentials
- **pull** - *string*
The container pull options
**enum values:**
 - `sh`
 - `bash`
 - `powershell`
 - `pwsh`
- **entrypoint** - *string*
Override the container entrypoint
- **args** - *\[\]string*
The container args
- **dns** - *string, \[\]string*
The custom dns servers
- **dns\_search** - *string, \[\]string*
The custom dns search domains
- **extra\_hosts** - *string, \[\]string*
The hostname mappings.
- **network** - *string*
The container is attached to the named docker network.
- **network\_mode** - *string*
The container network mode. `bridge`, `host`, `none`
- **privileged** - *boolean*
The container is run with escalated privileges.
- **user** - *string*
Override the container user.

| [Previous Expression Variables](../../../../open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md) | [Next Volume](../../../../open-source/use-harness-open-source/pipelines-1/reference/volume.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Container configures step execution inside a container.