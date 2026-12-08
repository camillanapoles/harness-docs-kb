---
title: "perl"
path: /open-source/use-harness-open-source/pipelines-1/samples/perl.md
depth: 4
in_degree: 2
out_degree: 1
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that installs the project dependnecies using `cpanm`, and then executes the project unit tests. These commands are executed inside a Docker container, downloaded at runtime from DockerHub.

```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: run
    spec:
     container: perl
     script: |-
      cpanm --quiet --installdeps --notest .
      perl Build.PL
      ./Build test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official perl [images](https://hub.docker.com/r/_/perl/), or your can bring your own.

| [Previous Opentofu](../../../../open-source/use-harness-open-source/pipelines-1/samples/opentofu.md) | [Next Php](../../../../open-source/use-harness-open-source/pipelines-1/samples/php.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Perl projects.