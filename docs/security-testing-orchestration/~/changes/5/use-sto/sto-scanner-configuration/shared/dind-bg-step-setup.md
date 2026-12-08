---
title: "dind-bg-step-setup"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/dind-bg-step-setup.md
depth: 7
in_degree: 1
out_degree: 0
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Set up a Docker-in-Docker background step
1. Go to the stage where you want to run the scan.
2. In **Overview**, add the shared path `/var/run`.
3. In **Execution**, do the following:
  1. Click **Add Step** and then choose **Background**.
  2. Configure the Background step as follows:
   1. Dependency Name = `dind`
   2. Container Registry = The Docker connector to download the DinD image. If you don't have one defined, go to [Docker connector settings reference](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9).
If your container registry uses a [self-signed certificate](https://en.wikipedia.org/wiki/Self-signed_certificate), the background step will not be able to access the registry by default. Refer to for instructions.
   1. Image = `docker:dind`
   2. Under **Entry Point**, add the following: `dockerd`
In most cases, using `dockerd` is a faster and more secure way to set up the background step. For more information, go to the **TLS** section in the [Docker quick reference](https://hub.docker.com/_/docker).
If the DinD service doesn't start with `dockerd`, clear the **Entry Point** field and then run the pipeline again. This starts the service with the default [entry point](https://docs.docker.com/engine/reference/run/#entrypoint-default-command-to-execute-at-runtime).
   3. Under **Optional Configuration**, select the **Privileged** checkbox.

Add a Background step to your pipeline and set it up as follows:- step: type: Background name: background-dind-service identifier: Background\_1 spec: connectorRef: CONTAINER\_IMAGE\_REGISTRY\_CONNECTOR image: docker:dind shell: Sh entrypoint: - dockerd privileged: true

Last updated 1 month ago

Was this helpful?