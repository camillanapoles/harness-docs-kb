---
title: "ruby"
path: /open-source/use-harness-open-source/pipelines-1/samples/ruby.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `bundle install` and `rake` commands. These commands are executed inside the ruby Docker container, downloaded at runtime from DockerHub.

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
     container: ruby
     script: |-
      bundle install --jobs=3 --retry=3
      rake
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official ruby [images](https://hub.docker.com/r/_/ruby/), or your can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Ruby.

| [Previous Rethinkdb](../../../../open-source/use-harness-open-source/pipelines-1/samples/rethinkdb.md) | [Next Rust](../../../../open-source/use-harness-open-source/pipelines-1/samples/rust.md) |

Last updated 2 months ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 2.4
    type: run
    spec:
     container: ruby:2.4
     script: |-
      bundle install --jobs=3 --retry=3
      rake

   - name: test 2.3
    type: run
    spec:
     container: ruby:2.3
     script: |-
      bundle install --jobs=3 --retry=3
      rake
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Ruby projects.