---
title: "matrix"
path: /open-source/use-harness-open-source/pipelines-1/matrix.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## Single-dimensionDirect link to heading(single-dimension)

This pipeline runs two test steps with different versions of the `node` Docker image .

```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: script
    strategy:
     type: matrix
     spec:
      axis:
       node_version: [ "12", "14" ]
    spec:
     image: node:${{ matrix.node_version }}
     run: |-
      npm install
      npm test
```
## Multi-dimensionDirect link to heading(multi-dimension)

This pipeline runs four test steps with different versions of the `python` Docker image and `pytorch` package.

| [Previous Expressions](../../../open-source/use-harness-open-source/pipelines-1/expressions.md) | [Next Parallelism](../../../open-source/use-harness-open-source/pipelines-1/parallelism.md) |

Last updated 2 months ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: script
    strategy:
     type: matrix
     spec:
      axis:
       python_version: [ "3.10", "3.11" ]
       pytorch_version: [ "1.13.1", "2.0.0" ]
    spec:
     image: python:${{ matrix.python_version }}
     run: |-
      pip3 install torch==${{ matrix.pytorch_version }}+cpu --index-url https://download.pytorch.org/whl/cpu
      pytest
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A matrix strategy can be used to test multiple versions of tools in a single pipeline step definition.