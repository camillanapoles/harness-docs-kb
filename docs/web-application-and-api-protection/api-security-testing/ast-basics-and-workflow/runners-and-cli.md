---
title: "runners-and-cli"
path: /web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli.md
depth: 3
in_degree: 7
out_degree: 4
images_b64: 0
---
## Traceable CLI versus runnerDirect link to heading(traceable-cli-versus-runner)

The following table compares Traceable CLI and runner on various parameters, along with their use case and recommendations:

Parameters

Traceable CLI

Traceable Runner

Integration

It is designed to integrate with CI systems, allowing jobs to be triggered and run on a CI runner. It is a quick way to run scans from local or remote hosts.

It is designed to integrate with job schedulers and CI/CD systems, allowing the CI pipeline to trigger the scan and delegate the actual running to the Traceable runner.

Execution

It executes synchronously, running tests immediately as they are invoked.

It executes asynchronously, consuming the job queue.

Configuration

It is usually a part of the script setup.

It requires a runner pool, which is typically set up using Helm charts or similar deployment tools.

Use Case

It is ideal for pre-commit hooks, pre-deploy checks, and other stages in the development pipeline where immediate feedback is required.

It is ideal for scheduling regular security scans, batch jobs, or handling multiple requests asynchronously.

Recommendation

It is recommended for use in small to medium-sized projects that require immediate results on simple security tests.

It is recommended for use in either of the following scenarios:
- When working with large projects requiring complex security testing, most attack coverage and tests run for longer durations.
- When you want to run periodic exhaustive tests as daily/weekly scheduled jobs.
* * *

## Network requirementsDirect link to heading(network-requirements)

The Traceable CLI and runners make outbound connections to the endpoints in the following table. You need to allow these connections through your firewall or proxy before you install the CLI or a runner.

Endpoint

Port

Protocol

Required

Purpose

`api.traceable.ai`

443

gRPC over TLS \(HTTP/2\)

Always

This endpoint is used for runner management, scan operations, and telemetry.

HTTPS \(HTTP/1.1\)

This endpoint is used for uploading and downloading API specifications and Postman collections.

`app.collab.tr4t.io`

HTTPS

This endpoint is used for the collaborator channel during active scans. The collaborator is a Traceable-controlled server that receives callbacks from the target application to detect vulnerabilities that do not produce observable HTTP responses.

`s3.amazonaws.com`

This endpoint is used for the CLI version check at startup.

`8.8.8.8`

53

TCP

This endpoint is used for the internet connectivity probe at startup, with no data exchanged.

`dl-cli.pstmn.io`

Postman integration only

This endpoint downloads the Postman CLI binary.

The domains that you allow depend on the cluster that hosts your Traceable account:
- Use the domain of your cluster, for example `app.us1.traceable.ai`, instead of `api.traceable.ai` so that the CLI or runner connects to the cluster that hosts your account.
- For the EU region, use `eu.collab.tr4t.io` together with `app.collab.tr4t.io` so that the collaborator channel works for scans that run in that region.
- For the APAC region, use `apac.collab.tr4t.io` together with `app.collab.tr4t.io` so that the collaborator channel works for scans that run in that region.

Go to [CLI Pre-checks and Installation](../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/cli-pre-checks-and-installation.md) to verify that a host can reach the Traceable platform.
* * *

## Runner installation methodsDirect link to heading(runner-installation-methods)

You can download and install a runner using either of the following methods:
- Through the Traceable platform
- As a service using the `install.sh` script
- Using Helm chart
- On AWS ECS using CloudFormation or Terraform

However, before installing a runner, you must ensure that you have the necessary software and hardware requirements. Go to [Software and Hardware Requirements](../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/software-and-hardware-requirements.md) for details. Once you have the necessary requirements, you can install the runner. For the steps to do this, go to [Installing a Runner](../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/installing-a-runner.md).

Traceable also allows you to set up custom certificates for runners according to your requirements. Go to for details.

| [Previous Understanding Scans and Traffic Types](../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/understanding-scans-and-traffic-types.md) | [Next Software and Hardware Requirements](../../../web-application-and-api-protection/api-security-testing/ast-basics-and-workflow/runners-and-cli/software-and-hardware-requirements.md) |

Last updated 19 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Updates \(October 2026 to December 2026\)
- *November 2026:* Updated the page to add the endpoints that the Traceable CLI and runners connect to, along with their ports, protocols, and purposes. For more information, see .

Runners are nothing but Traceable CLI installed on your server as a service. They form the execution backbone of application security testing by enabling scans to run within your infrastructure and communicate results back to the Traceable platform.