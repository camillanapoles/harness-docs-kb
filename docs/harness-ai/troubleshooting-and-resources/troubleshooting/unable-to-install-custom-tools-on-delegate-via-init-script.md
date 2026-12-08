---
title: "unable-to-install-custom-tools-on-delegate-via-init-script"
path: /harness-ai/troubleshooting-and-resources/troubleshooting/unable-to-install-custom-tools-on-delegate-via-init-script.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### ProblemDirect link to heading(problem)

When attempting to install custom binaries on a delegate via an init script or by manually executing commands in a pod, you may encounter the following error message:

```
ERROR:
error: Failed to create: /var/cache/yum/metadata
```
### SolutionDirect link to heading(solution)

This error typically occurs when the delegate pod is running with a non-root user, which lacks the necessary permissions to read and write to the `/var/cache/yum/metadata` directory.

To resolve the issue of installing custom binaries on the delegate pod, consider the following approaches:
1. **Run the Delegate Pod with Root User:**
One straightforward solution is to run the delegate pod with a root user. By doing so, the pod will have sufficient permissions to access the `/var/cache/yum/metadata` directory and install the required binaries successfully
2. **Create a Custom Delegate Image:**
If running the delegate pod with a root user is not feasible due to security reasons or organizational policies, you could create a custom delegate image by using the delegate image as base image. The additional configurations and installations can be configured to execute as the root user in the Dockerfile and you can switch to the desired user once the required tools are installed.

| [Previous Delegate installation error in GKE](../../../harness-ai/troubleshooting-and-resources/troubleshooting/delegate-installation-gke-error.md) | [Next Articles](../../../harness-ai/knowledge-base-and-faqs/articles.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This section resolves the error you encounter when you try to install custom binaries on a delegate via an init script or by manually executing commands.