---
title: "public-docker-images"
path: /continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/public-docker-images.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will be able to understand:
- The tools included in all public images.
- The available base, language, and service images.
- Why specific image tags improve build predictability.

### Before you beginDirect link to heading(before-you-begin)

Before you use a pre-built image, prepare the following:
- **Pipeline step:** Identify the CI pipeline step where you will set `spec.image`.
- **Image type:** Select a base, language, or service image for your build.

### Available pre-built imagesDirect link to heading(available-pre-built-images)

Available images include a base image and several images for specific languages and services. The language and service images are derived from the base image.

Go to [Harness Community Docker Hub](https://hub.docker.com/u/harnesscommunity) to view the Docker images.

Go to the [Harness Community ci-images GitHub repository](https://github.com/harness-community/ci-images) to view the image source code.

#### Common toolsDirect link to heading(common-tools)

The following tools are installed on all public images:
- autoconf
- build-essential
- bzip2
- ca-certificates
- cmake
- curl
- Docker client
- Docker Compose
- Dockerize
- elixir
- git
- gnupg
- gzip
- jq
- libcurl4-openssl-dev
- libmariadb-dev
- libmariadb-dev-compact
- libpq-dev
- libssl-dev
- libsqlite3-dev
- locales
- make
- net-tools
- netcat
- openssh-client
- parallel
- pkg-config
- postgresql-client
- python3
- python3-pip
- shellcheck
- software-properties-common
- sudo
- tar
- tzdata
- unzip
- vim
- wget
- zip

#### CI base imageDirect link to heading(ci-base-image)

The Harness Community [CI base image](https://hub.docker.com/r/harnesscommunity/base) is a lightweight Ubuntu-based image. It installs the minimum utilities required for most Harness CI builds, including Ubuntu Linux 22.04, Git, Docker, Docker Compose, Dockerize, curl, and SSH.

To use the base image in a pipeline, reference it in a step's `spec.image`, for example:

#### Language-specific imagesDirect link to heading(language-specific-images)

The Harness Community language images are pre-built images for specific programming languages. Each tag contains a complete version of the specified language, an SDK \(if applicable\), and any binaries/tools required for Harness CI builds. For example, the Ruby image includes a complete Ruby version, the `gem` command, and Bundler, among other binaries/tools.

Harness Community provides these language images:
- [Android](https://hub.docker.com/r/harnesscommunity/android) \(2022.10\)
- [Ruby](https://hub.docker.com/r/harnesscommunity/ruby) \(3.1.2\)
- [Node.js](https://hub.docker.com/r/harnesscommunity/node) \(18.9, 18.6, 18.5, 18.4, 18.0, 17.19.1\)
- [OpenJDK \(Java\)](https://hub.docker.com/r/harnesscommunity/openjdk) \(18.0.2\)

**IMAGE VARIANTS**

Harness maintains several variants of some language images. This is indicated by a variant suffix, such as `-browser`, on the image tag.

Image variant support is in progress.

To use a language image in a pipeline, reference it in a step's `spec.image`, for example:

#### Service-specific imagesDirect link to heading(service-specific-images)

The Harness Community service images are pre-built images for services such as databases. In a CI pipeline, configure service images after language images.

Harness Community provides this service image:
- [Postgres](https://hub.docker.com/r/harnesscommunity/postgres)

To use a service image in a pipeline, reference it in a step's `spec.image`, for example:

### Pre-built image updatesDirect link to heading(pre-built-image-updates)

The Harness Community updates pre-built images for bug fixes and enhancements. Updates can affect image functionality in your pipelines. Go to the [Harness Community](https://community.harness.io/) to access image-update notifications.

### Use a specific image tagDirect link to heading(use-a-specific-image-tag)

The pre-built images use the latest Ubuntu LTS Docker image. They include base libraries for the specified language or service. Use the most specific image tag possible to prevent untested upstream changes from affecting your builds.

For example, instead of using `image: harnesscommunity/node:latest`, use a specific version number, like `node:18.6`.

After you test a newer version, update the image tag in your pipeline.

### Next stepsDirect link to heading(next-steps)
- [Harness CI images](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/harness-ci.md): Understand the essential images Harness uses to run CI pipelines.
- [View CPU and memory utilization metrics](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/view-resource-utilization-metrics.md): Monitor real-time CPU, memory, and disk usage during CI pipeline execution on Harness Cloud.

| [Previous Harness CI images](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/harness-ci.md) | [Next View CPU and memory utilization metrics](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/view-resource-utilization-metrics.md) |

Last updated 1 month ago

Was this helpful?
```bash
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: harnesscommunity/base:latest ## Reference the Docker Hub repo, image, and tag.
          shell: Sh
          command: sudo npm install -g npm ## This is an example command.
```
```
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: harnesscommunity/ruby:latest ## Reference the Docker Hub repo, image, and tag.
          shell: Sh
          command: bundle exec rake test ## This is an example command.
```
```
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: harnesscommunity/postgres:14.5 ## Reference the Docker Hub repo, image, and tag.
          shell: Sh
          command: bundle exec rake test ## This is an example command.
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The [Harness Community](https://github.com/harness-community/) maintains pre-built public Docker images for build environments. The images extend official Docker images and include tools for continuous integration \(CI\) pipelines.

Pre-built images provide these benefits:
- **Builds start faster**: Pre-built images are usually squashed. They have fewer, smaller layers and take less time to download when the host does not cache them.
- **Bundled with useful tools**: Pre-built images include the minimum utilities required to run most builds on Harness CI along with language- or service-specific tools, such as Bundler for Ruby.

**Image purpose**

Harness Community public images are optional images for specific build environments. They differ from [Harness CI images](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/harness-ci.md), which Harness uses to run CI pipelines.