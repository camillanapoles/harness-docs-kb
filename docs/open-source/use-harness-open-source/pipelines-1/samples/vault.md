---
title: "vault"
path: /open-source/use-harness-open-source/pipelines-1/samples/vault.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## ExampleDirect link to heading(example)

In the below example we demonstrate a pipeline that launches Vault as a background step. The vault server will be available at `vault:8200`, where the hostname matches the background step name.

```
kind: pipeline
spec:
 stages:
 - spec:
  type: ci
   steps:
   - name: vault
    type: background
    container: vault:1.0.0-beta2
    spec:
     envs:
      VAULT_DEV_ROOT_TOKEN_ID: dummy

   - name: test
    type: run
    container: vault:1.0.0-beta2
    spec:
     envs:
      VAULT_ADDR: http://vault
      VAULT_TOKEN: dummy
     script: |-
      sleep 5
      vault kv put secret/my-secret my-value=s3cr3t
      vault kv get secret/my-secret
```
| [Previous Task](../../../../open-source/use-harness-open-source/pipelines-1/samples/task.md) | [Next Conditions](../../../../open-source/use-harness-open-source/pipelines-1/conditions.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a Vault dependency.