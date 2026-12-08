---
title: "docker-29-version-compatibility"
path: /harness-ai/knowledge-base-and-faqs/articles/docker-29-version-compatibility.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Docker Engine v29, Compatibility Notice for HarnessDirect link to heading(docker-engine-v29-compatibility-notice-for-harness)

Docker Engine **v29** introduces significant API changes that are **not backward-compatible** with older Docker clients or tooling. These changes can impact pipelines that:
- Run on pipeline stages using **VM Runner**
- Run on pipeline stages using Harness **Local Runner**
- Leverage **Docker-in-Docker \(DinD\)** workflows

This page summarizes the impact and required actions to ensure your pipelines continue to run successfully.

### What Changed in Docker Engine v29Direct link to heading(what-changed-in-docker-engine-v29)

Docker 29 introduces foundational API updates and removes support for older API versions. As a result:
- Older Docker clients \(for example, clients using **API v1.24 or lower**\) cannot communicate with a Docker 29 daemon.
- Several operations may fail with errors such as:
 - client is too old
 - Error response from daemon: unsupported API version
 - Error response from daemon: client version 1.xx is too old.
 - Minimum supported API version is 1.44. Please upgrade your client.

These errors typically occur when the Docker daemon upgrades but the Docker client or embedded tooling cannot negotiate the newer API version.

### Official DocumentationDirect link to heading(official-documentation)
- **Docker Engine v29 Release Notes**
[Docker Release Notes](https://docs.docker.com/engine/release-notes/29/)
- **Docker Blog: Engine v29 Overview**
[Docker Blog: Engine v29 Overview](https://docker.com/blog/docker-engine-version-29/)

### Impact on Harness VM RunnerDirect link to heading(impact-on-harness-vm-runner)

Docker 29 is **not compatible** with the **Moby client** bundled with the Harness VM Runner.
If a VM Runner environment upgrades to Docker 29, Docker-related steps may begin to fail.

#### Required ActionDirect link to heading(required-action)
- If you install Docker manually \(for example through user-data scripts\), **pin Docker CE to version 28.x or earlier**.
- Harness’s default VM Runner installation already pins Docker CE to **28.x** to avoid compatibility issues.
- Upgrade your VM Runner to the following version, which contains safe defaults:

`drone-runners/drone-runner-aws: v1.0.0-rc.221`

### Impact on Harness Local RunnerDirect link to heading(impact-on-harness-local-runner)

If your build VM automatically updates packages, it may pull Docker 29, which is **incompatible** with the Docker client bundled with the Local Runner.

#### Required ActionDirect link to heading(required-action-1)
- If your Docker version is **29.x or higher**, downgrade back to **28.x**.
- **Pin** the Docker package to prevent future auto-upgrades until a fully compatible version of the Local Runner is available.

Alternatively, follow these instructions if you do not wish to downgrade:

The instructions below are for Ubuntu Linux:

### Docker-in-Docker \(DinD\) Compatibility GuidelinesDirect link to heading(docker-in-docker-dind-compatibility-guidelines)

If your pipeline uses Docker-in-Docker, you must prevent your DinD container from upgrading to Docker 29.

#### Required ActionsDirect link to heading(required-actions)
1. **Pin your DinD image** to a supported version such as:

or any stable version in the 24.x series.
1. Ensure the Docker client and daemon versions match \(for example both using 24.x\).
2. Avoid unpinned tags, including:
docker:dind docker:latest

| [Previous Cross-namespace access for Harness Delegates](../../../harness-ai/knowledge-base-and-faqs/articles/cross-ns-delegate.md) | [Next How to extract Harness Feature Flags](../../../harness-ai/knowledge-base-and-faqs/articles/get-feature-flag-list-for-a-specific-account.md) |

Last updated 1 month ago

Was this helpful?
```
systemctl edit docker.service
Add this part above the line ### Lines below this comment will be discarded:
[Service]
Environment=DOCKER_MIN_API_VERSION=1.24
Save the file and exit
systemctl restart docker
```
```
docker:24-dind
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.