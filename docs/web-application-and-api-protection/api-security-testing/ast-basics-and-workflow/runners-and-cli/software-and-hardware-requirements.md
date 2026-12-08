---
title: "software-and-hardware-requirements"
path: /web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/software-and-hardware-requirements.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
## Hardware dependenciesDirect link to heading(hardware-dependencies)

Based on the number of tests within a scan or across scans, Traceable recommends that you have the following configuration:

| Number of Tests → | 1k Tests | 10k Tests | 100k Tests | 300k Tests | 1 Million Tests |
| ------------------ | -------- | --------- | ---------- | ---------- | --------------- |
| Deployment Model ↓ |     |      |      |      |         |
| **VM**       | 2 vCPU  | 2 vCPU  | 2 vCPU   | 4 vCPU   | -       |
| 2GB RAM      | 4GB RAM | 4GB RAM  | 8GB RAM  | -     |         |
| **Kubernetes**   | 1 vCPU  | 1 vCPU  | 1 vCPU   | 1 vCPU   | 2 vCPU     |
| 2GB RAM      | 2GB RAM | 4GB RAM  | 4GB RAM  | 8GB RAM  |         |

If you have any questions about the exact requirements, you can contact your Traceable Account Executive or send an email to *support@traceable.ai*.
* * *

## Software dependenciesDirect link to heading(software-dependencies)

You must have the following dependencies in your system to support runner installation and execution:

Method

Dependencies

**Binary Installation**
- Your system must have **glibc version 2.28** or later.
- For Postman collection-based scans, the runner must have access to the Postman domain to download the Newman CLI. Alternatively, you can provide your own Postman or Newman library.

**Docker**

Your system must be able to run Docker containers.
* * *

## Operating system dependenciesDirect link to heading(operating-system-dependencies)

Traceable publishes binaries for *x64 Linux* and *aarch64 Linux*. If you are running on a different platform, you can use the Traceable Docker image available on the [Docker Hub](https://hub.docker.com/r/traceableai/traceable-cli).
* * *

## RecommendationsDirect link to heading(recommendations)

For very large environments, Traceable recommends applying filters, creating multiple scans from the scan configuration page or CLI, or increasing the overall system or environment resources to prevent scan failures and abnormal behavior.

| [Previous Runners and CLI](../../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli.md) | [Next Installing a Runner](../../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/installing-a-runner.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traceable runners depend on a stable and well-provisioned environment to process scans efficiently. This page summarizes the system requirements you must ensure before installing or scaling runners within your application ecosystem. Once you have the necessary requirements, you can install the runner. Go to [Installing a Runner](../../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/installing-a-runner.md) for details.