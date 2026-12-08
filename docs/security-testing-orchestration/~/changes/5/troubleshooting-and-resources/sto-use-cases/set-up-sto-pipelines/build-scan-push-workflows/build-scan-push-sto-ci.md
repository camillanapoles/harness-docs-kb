---
title: "build-scan-push-sto-ci"
path: /security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/build-scan-push-workflows/build-scan-push-sto-ci.md
depth: 8
in_degree: 6
out_degree: 19
images_b64: 1
---
### Set up your codebaseDirect link to heading(set-up-your-codebase)

This workflow uses [Bandit](https://bandit.readthedocs.io/en/latest/) to scan the target repository [https://github.com/williamwissemann/dvpwa](https://github.com/williamwissemann/dvpwa) \(specified in the [Codebase](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) for this pipeline\).
1. Fork the following example repository into your GitHub account. This is a Python repo with known vulnerabilities: https://github.com/williamwissemann/dvpwa.
2. If you don't have a GitHub connector, do the following:
  1. In your Harness project, select **Project Setup** > **Connectors**.
  2. Select **New Connector**, then select **Code Repositories** > **GitHub**.
  3. Set the [GitHub connector settings](../../../../../../../../harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector/git-hub-connector-settings-reference.md) as appropriate.
   - Use **Account** for the .
   - This workflow uses Harness Cloud, so select **Connect through Harness Platform** when prompted for the connectivity mode.

### Set up your pipelineDirect link to heading(set-up-your-pipeline)

Do the following:
1. Select **Security Testing Orchestration** \(left menu, top\) > **Pipelines** > **Create a Pipeline**. Enter a name and click **Start**.
2. In the new pipeline, select **Add stage** > **Build**.
3. Set up your stage as follows:
  1. Enter a **Stage Name**.
  2. Select **Third-party Git provider** and then select your GitHub connector.
  3. For **Repository Name**, click the type selector \("tack" button on the right\) and then select **Runtime Expression**.
4. Expand **Overview** > **Advanced** and add the following stage variables.
You'll be specifying runtime inputs for some of these variables. This enables you to specify the code repo, branch, image label, and image tag, and other variables at runtime.
  - `GITHUB_USERNAME` — Select **Secret** as the type and enter your GitHub login name.
  - `GITHUB_REPO` — Select **String** for the type and **Runtime Input** for the value \(click the "tack button" to the right of the value field\).
  - `GITHUB_BRANCH` — Select **String** and **Runtime Input**.
  - `DOCKERHUB_USERNAME` — Select **String** as the type and enter your DockerHub login name.
  - `DOCKER_IMAGE_LABEL` — Select **String** and **Runtime Input**.
  - `DOCKER_IMAGE_TAG` — Select **String** and **Runtime Input**.
5. In the Pipeline Editor, go to **Infrastructure** and select **Cloud**, **Linux**, and **AMD64** for the infrastructure, OS, and architecture.
You can also use a Kubernetes or Docker build infrastructure, but these require additional work to set up. For more information, go to [Supported Infrastructures](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/infrastructure.md) documentation.

The following step is required for Kubernetes or Docker infrastructures only. If you're using Harness Cloud, go to .

#### Add a Docker-in-Docker background stepDirect link to heading(add-a-docker-in-docker-background-step)

The following use cases require a Docker-in-Docker background step in your pipeline:
- Container image scans on Kubernetes and Docker build infrastructures
 - Required for [Orchestration](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) and Dataload scan modes
- [Custom Scan steps](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) on Kubernetes and Docker build infrastructures
 - Required for all target types and Orchestration/DataLoad modes

The following use cases do not require a Docker-in-Docker background step:
- Harness Cloud AMD64 build infrastructures
- SAST/DAST/configuration scans that use a scanner-specific step and not a Custom Scan step.
- [Ingestion scans](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) where the data file has already been generated

Set up a Docker-in-Docker background step
1. Go to the stage where you want to run the scan.
2. In **Overview**, add the shared path `/var/run`.
3. In **Execution**, do the following:
  1. Click **Add Step** and then choose **Background**.
  2. Configure the Background step as follows:
   1. Dependency Name = `dind`
   2. Container Registry = The Docker connector to download the DinD image. If you don't have one defined, go to [Docker connector settings reference](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9).
   3. Image = `docker:dind`
   4. Under **Entry Point**, add the following: `dockerd`
In most cases, using `dockerd` is a faster and more secure way to set up the background step. For more information, go to the **TLS** section in the [Docker quick reference](https://hub.docker.com/_/docker).
If the DinD service doesn't start with `dockerd`, clear the **Entry Point** field and then run the pipeline again. This starts the service with the default [entry point](https://docs.docker.com/engine/reference/run/#entrypoint-default-command-to-execute-at-runtime).
   5. Under **Additional Configuration**, select the **Privileged** checkbox.

Add a Background step to your pipeline and set it up as follows:- step: type: Background name: background-dind-service identifier: Background\_1 spec: connectorRef: CONTAINER\_IMAGE\_REGISTRY\_CONNECTOR image: docker:dind shell: Sh entrypoint: - dockerd privileged: true

### Scan the codeDirect link to heading(scan-the-code)
1. In the Pipeline Studio, go to **Execution** and add a **Bandit** step to your pipeline.
2. Configure the step as follows:
  1. Scan Mode = **Orchestration**
  2. Target name — Click the value-type selector \(tack button to the right of the input field\) and select **Expression**. Then enter the following expression: `<+stage.variables.GITHUB_REPO>`
  3. Target variant — Select **Expression** for the value type and enter the following: `<+stage.variables.GITHUB_BRANCH>`
When scanning a code repo, you generally want to specify the repo name and branch for the target.

In most cases, you want to set the [Fail on Severity](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md) when you add a scan step to your pipeline. In this workflow, you're setting the first of two scan steps. In this case, you can keep **Fail on Severity** set to **None** and set it after you finish setting up and testing your pipeline.
- `type:` [`Bandit`](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/bandit-scanner-reference.md)
- `name:` A name for the step.
- `identifier:` A unique step ID.
- `spec :`
 - `mode :` [`orchestration`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) In orchestrated mode, the step runs the scan and ingests the results in one step.
 - `config: default`
  - `target :`
   - `name : <+stage.variables.GITHUB_REPO>`
   - `type : repository`
   - `variant : <+stage.variables.GITHUB_BRANCH>` You will specify the [target name and variant](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md) when you run the pipeline. When scanning a repository, you will generally use the repository name and branch for these fields.
  - `advanced :`
   - `log :`
    - `level : info`

In most cases, you want to set the [fail\_on\_severity](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md) when you add a scan step to your pipeline. In this workflow, you're setting the first of two scan steps. In this case, you can leave `fail_on_severity` at `none` and set it after your set up and test your pipeline.

Here's a YAML example:

#### Analyze the resultsDirect link to heading(analyze-the-results)

At this point, you might want to run a scan and view the detected issues.
1. Select **Save**, and then select **Run**.
2. In Run Pipeline, enter the repository and target settings you want to use. If you're using the [dvpwa repository](https://github.com/williamwissemann/dvpwa), enter the following:
  1. Under Codebase:
   - Repository name : **dvpwa**
   - Branch name : **master**
  2. Under Stage:
   - Target name : **dvpwa** \(= the repo name\)
   - Target variant : **master** \(= the branch name\)
3. Run the pipeline. When the execution finishes, select [**Vulnerabilities tab**](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md) to view the scan results.

### Build and push a test imageDirect link to heading(build-and-push-a-test-image)

Harness CI includes a set of [**Build and Push** steps](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts.md) that take a code repo with a Dockerfile, build a container image, and push it to an artifact repository.

You'll now add one of these steps to build and push to your Docker Hub account.
1. Add a **Build and Push to Docker Registry** step after the Bandit step.
2. Configure the step as follows:
  1. Name = **build\_push\_test\_image**
  2. Docker Connector — Select your Docker Hub connector.
  3. Docker Repository — Select **Expression** for the value type, then enter the following:
`<+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
  4. Tags— Select **Expression** for the value type, then enter the following:
`<+stage.variables.DOCKER_IMAGE_TAG>-scantest-DONOTUSE`

Add a **Build and Push to Docker Registry** step after the Bandit step and configure it as follows:
- `type:` [`BuildAndPushDockerRegistry`](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md)
- `name: build_push_test_image`
- `identifier:` A unique step ID.
- `spec :`
 - `connectorRef : YOUR_DOCKERHUB_CONNECTOR`
 - `repo : <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
 - `type : container`
 - `variant : <+stage.variables.DOCKER_IMAGE_TAG>-scantest-DONOTUSE`

Here's an example:

### Scan the test imageDirect link to heading(scan-the-test-image)

Add an **Aqua Trivy** step to your pipeline after the build step and configure it as follows:
1. Scan Mode = [**Orchestration**](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) In orchestrated mode, the step runs the scan and ingests the results in one step.
2. Target name — Click the "tack" button on the right side of the input field and select **Expression**. Then enter the following expression: `<+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
3. Target variant — Select **Expression** for the value type, then enter the following expression: `<+stage.variables.DOCKER_IMAGE_TAG>-scantest-DONOTUSE`
4. = **V2**
5. = `docker.io`
6. Container image name — Select **Expression** for the value type, then enter the following expression: `<+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
7. Container image tag — Select **Expression** for the value type, then enter the following expression: `<+stage.variables.DOCKER_IMAGE_TAG>`
8. = **Critical**
- `type:`
- `name:` A name for the step.
- `identifier:` A unique step ID.
- `spec :`
 - `mode :` [`orchestration`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) In orchestrated mode, the step runs the scan and ingests the results in one step.
 - `config: default`
 - `target :`
  - `name : <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
  - `type : container`
  - `variant : <+stage.variables.DOCKER_IMAGE_TAG>` When scanning an image, you generally use the image label and tag for the [target name and variant](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md) .
  - `advanced :`
   - `log :`
    - `level : info`
    - `: critical`
  - `privileged: true`
  - `image:`
   - `: docker_v2`
   - `name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
   - `access_token: <+secrets.getValue("YOUR_DOCKERHUB_ACCESS_TOKEN")`
   - `domain: docker.io`
   - `tag: <+stage.variables.DOCKER_IMAGE_TAG>-scantest-DONOTUSE`

#### Run the pipeline and verify your resultsDirect link to heading(run-the-pipeline-and-verify-your-results)

This is a good time to run your pipeline and verify that it can scan the image.
1. Click **Run** and set the GitHub and Docker variables.
If you forked the [dvpwa repository](https://github.com/williamwissemann/dvpwa) repo into your GitHub account and want to use that, set the fields like this:
  - `GITHUB_REPO` = **dvpwa**
  - `GITHUB_BRANCH`= **master**
  - `DOCKER_IMAGE_LABEL` = **dvpwa**
  - `DOCKER_IMAGE_TAG` = **1.**
With this setup, you'll build and push an image with a tag that looks like this: `1.x-scantest-DONOTUSE`
[Input sets](../../../../../../../../harness-platform/use-harness-platform/pipelines/input-sets.md) enable you to reuse a single pipeline for multiple scenarios. You can define each scenario in an input set and then select the relevant input set at runtime. To save these inputs, click **Save as New Input Set**.
2. Click **Run Pipeline** and view the results in [**Vulnerabilities tab**](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md).

### Build and push the prod imageDirect link to heading(build-and-push-the-prod-image)

Assuming that the Trivy scan detected no critical vulnerabilities, you can now build and push a prod version of your image to Docker Hub. This step is identical to the previous , except for the image tag: the test image tag is `1.x-scantest-DONOTUSE` and the prod image tag is `1.x`.
1. Add a **Build and Push to Docker Registry** step after the Semgrep ingest step.
2. Configure the step as follows:
  1. Name = **build\_push\_test\_image**
  2. Docker Connector — Select your Docker Hub connector.
  3. Container image name — Select **Expression** for the value type, then enter the following expression: `<+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
  4. Container image tag — Select **Expression** for the value type, then enter the following expression: `<+stage.variables.DOCKER_IMAGE_TAG><+pipeline.sequenceID>`
- `type:` [`BuildAndPushDockerRegistry`](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md)
- `name: build_push_test_image`
- `identifier:` A unique step ID.
- `spec :`
 - `connectorRef : YOUR_DOCKERHUB_CONNECTOR`
 - `repo : <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
 - `type : container`
 - `tags :`
  - `<+stage.variables.DOCKER_IMAGE_TAG><+pipeline.sequenceID>`

### YAML pipeline exampleDirect link to heading(yaml-pipeline-example)

Here's an example of the pipeline you created in this workflow. If you copy this example, replace the placeholder values with appropriate values for your project, organization, connectors, and access token.

| [Previous\(STO license\) Create a build-scan-push pipeline](../../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/build-scan-push-workflows/build-scan-push-sto-only.md) | [Next Scan and ingest from GitHub Actions and Drone Plugins](../../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/run-scans-using-github-actions.md) |

Last updated 1 month ago

Was this helpful?
```
steps:
 - step:
   type: Bandit
   name: bandit_scan_orchestrated
   identifier: bandit_scan_orchestrated
   spec:
    mode: orchestration
    config: default
    target:
     name: <+stage.variables.GITHUB_REPO>
     type: repository
     variant: <+stage.variables.GITHUB_BRANCH>
    advanced:
     log:
      level: info
```
```
- step:
  type: BuildAndPushDockerRegistry
  name: build_push_test_image
  identifier: build_push_test_image
  spec:
  connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
  repo: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
  tags:
   - <+stage.variables.DOCKER_IMAGE_TAG>-scantest-DONOTUSE
```
```
- step:
  type: AquaTrivy
  name: scan_test_image
  identifier: scan_test_image
  spec:
   mode: orchestration
   config: default
   target:
    name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
    type: container
    variant: <+stage.variables.DOCKER_IMAGE_TAG><+pipeline.sequenceId>
   advanced:
    log:
     level: info
   privileged: true
   image:
    type: docker_v2
    name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
    domain: docker.io
    access_token: <+secrets.getValue("YOUR_DOCKERHUB_ACCESS_TOKEN")
    tag: <+stage.variables.DOCKER_IMAGE_TAG><+pipeline.sequenceId>-scantest-DONOTUSE
   sbom:
    format: spdx-json
```
```
- step:
  type: BuildAndPushDockerRegistry
  name: build_push_test_image
  identifier: BuildAndPushDockerRegistry_1
  spec:
  connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
  repo: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
  tags:
   - <+sequenceID>
```
```
pipeline:
 name: sto-ci-workflow-test
 identifier: stociworkflowtest
 projectIdentifier: YOUR_HARNESS_PROJECT_ID
 orgIdentifier: YOUR_HARNESS_ORGANIZATION_ID
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODEBASE_CONNECTOR_ID
    repoName: <+input>
    build: <+input>
 stages:
  - stage:
    name: build_scan_push_with_ci
    identifier: build_scan_push_with_ci
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     execution:
      steps:
       - step:
         type: Bandit
         name: scan_python_code
         identifier: scan_python_code
         spec:
          mode: orchestration
          config: default
          target:
           name: <+stage.variables.GITHUB_REPO>
           type: repository
           variant: <+stage.variables.GITHUB_BRANCH>
          advanced:
           log:
            level: info
       - step:
         type: BuildAndPushDockerRegistry
         name: build_push_test_image
         identifier: build_push_test_image
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          repo: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
          tags:
           - <+stage.variables.DOCKER_IMAGE_TAG><+pipeline.sequenceId>-scantest-DONOTUSE
       - step:
         type: AquaTrivy
         name: scan_test_image
         identifier: scan_test_image
         spec:
          mode: orchestration
          config: default
          target:
           name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
           type: container
           variant: <+stage.variables.DOCKER_IMAGE_TAG><+pipeline.sequenceId>
          advanced:
           log:
            level: info
          privileged: true
          image:
           type: docker_v2
           name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
           domain: docker.io
           access_token: <+secrets.getValue("YOUR_IMAGE_REGISTRY_ACCESS_TOKEN")
           tag: <+stage.variables.DOCKER_IMAGE_TAG><+pipeline.sequenceId>-scantest-DONOTUSE
          sbom:
           format: spdx-json
       - step:
         type: BuildAndPushDockerRegistry
         name: build_push_prod_image
         identifier: build_push_prod_image
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          repo: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
          tags:
           - <+stage.variables.DOCKER_IMAGE_TAG><+pipeline.sequenceID>
    timeout: 30m
    variables:
     - name: GITHUB_REPO
      type: String
      description: ""
      required: true
      value: <+input>
     - name: GITHUB_BRANCH
      type: String
      description: ""
      required: false
      value: <+input>
     - name: DOCKERHUB_USERNAME
      type: String
      description: ""
      required: false
      value: myusername
     - name: _IMAGE_LABEL
      type: String
      description: ""
      required: false
      value: <+input>
     - name: DOCKER_IMAGE_TAG
      type: String
      description: ""
      required: false
      value: <+input>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes how to create an end-to-end pipeline that uses STO and CI steps to build an image and pushes it to Docker Hub *only* if the codebase and image contain no critical vulnerabilities. This pipeline uses two popular open-source tools:
- [Bandit](https://bandit.readthedocs.io/en/latest), for scanning Python code.
- [Aqua Trivy](https://www.aquasec.com/products/trivy/), for scanning container images.

You can copy/paste the into Harness and update it with your own infrastructure, connectors, and access tokens.

The following steps describe the workflow:
1. An STO Bandit step scans the codebase and ingests the scan results.
2. If the code has no critical vulnerabilities, a CI Build and Push step builds a test image and pushes it to Docker Hub.
3. An Aqua Trivy step scans the image and ingests the results.
4. If the image has no critical vulnerabilities, another Build and Push step pushes a prod image to Docker Hub.

![][img-1]

scan-build-scan-push pipeline

**PREREQUISITES**
- This workflow has the following prerequisites:
 - Harness STO and CI module licenses.
 - You must have a [Security Testing Developer or AppSec role](../../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/rbac.md) assigned.
 - A basic understanding of key STO concepts and good practices is recommended. Start with the [Get Started guide](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/scan-code-end-to-end-with-sto.md).
 - GitHub requirements:
  - A GitHub account and access token.
  - A [GitHub connector](../../../../../../../../harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector/git-hub-connector-settings-reference.md) that specifies your account \(`http://github.com/my-account`\) but not a specific repository \(`http://github.com/my-account/my-repository`\).
  - Your GitHub account should include a repository with Python code. The repo should also include a Dockerfile for creating an image.
This workflow uses the [dvpwa repository](https://github.com/williamwissemann/dvpwa) as an example. The simplest setup is to fork this repository into your GitHub account.
 - Docker requirements:
  - A Docker Hub account and access token.
  - A [Docker connector](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9) is required to push the image.
 - Your GitHub and Docker Hub access tokens must be stored as [Harness secrets](../../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,AAAAGGZ0eXBhdmlmAAAAAG1pZjFtaWFmAAAA0m1ldGEAAAAAAAAAIWhkbHIAAAAAAAAAAHBpY3QAAAAAAAAAAAAAAAAAAAAADnBpdG0AAAAAAAEAAAAeaWxvYwAAAABEAAABAAEAAAABAAAA8gAAQs4AAAAjaWluZgAAAAAAAQAAABVpbmZlAgAAAAABAABhdjAxAAAAAFZpcHJwAAAAOGlwY28AAAAUaXNwZQAAAAAAAANzAAAAogAAAAxhdjFDgT9AAAAAABBwaXhpAAAAAAMKCgoAAAAWaXBtYQAAAAAAAAABAAEDAYIDAABC1m1kYXQSAAoJP+X3KhLwENBtMr2FAWcFTjtJLRx/kB/ID+wH+AP8AQiAhgAABxxxwQQRUAC/EeIufJD5nw+7IBIS/mIxIitL4DX5JR+IK1CH1dS1I0awvC+gTLDEqH9E4mRKjQrYHN2DdlYiSwYIwUTwxuKj8E/pkeqW0pfb+6rfaDTw2BEmcWD8ZUn7Px0/WXQ9vzT9cXmASBF727dTI1rc143s9RYhA55b3MC/dizKNDlCAORxlMNakRoeGnAnVwKpwBQ/nqgh2jHPx61VFwdFdOpzBQ83lzR7OnwF6gsTcG7Q7PSUnUhcoq1Msiw7/Nr+eS32ue8z7b6STI7JUA98gQG84KNNlmW6CSafRxVpQEejwvbZT0wDxGPprGeOI1yh2HrhHNsB4lzFYrxWMJhkCxdMP2ET1nc/qN1aHu2WwadskJm6BmT+7dNTsptz9kdWJtTIifP3ceunAV2nZ8NY4esQFtLaYo6vDmzWotPrd6cvOGo/rQkPmxxPY7byXMu1fJvCvbqMCvEZR5b86PBNZ4ZXWAjpmWLsbs+NUjaiceCnGPl5llLZ6tI4wzBwe2rqF4M13IQ9TQC+q3ARWlGVvjF0Xx6trs99+nygApWLGB9wljTfIVLjtqR4xHCxZxdbumbjy3x9T6giN8SYIrvRb300lEr+uQoAy3aZ8F8CYFm5v52EXzAmqC4f/L5pGKDucFTb7KHNKoelVOZ6Xx+k/Sa56NTF/bmpN8bCuuTaO4PljLU7HIPw1gxJcBPFaPrGoSOdfTWTiv4fPbS00PV7WIQom9v+tnIQDj80LIwCG0WwIsHTRJBiEAmWsOrf2Sv/I/oRpxmmdmH/mpupQse2Qj4vhMCS5I/eOcWNzrQPG8qE+tT6AUKkJoMo0uCW2JmVswFbQSrRsw4ZBebtdsj2wkkdRz3gGKqE6Pv/hIU6FWoNb/WNdYMqTQchhheArrT/UjmSr9QNxqdEV6QOUInxyVHhb6giYnSjSaUpIanvE4QdbDwkgpZ/m2NDRNeDUHowO9mtGDHEF8OvaNCDqIGnPbGmxVUyal4/DXKWJ1kxdYPVv4gPn37PzTZGQ0AMmKCDP6RZ60QA0Oj5+5RijUcnRuhaSpSXPM03fqbO5IYKlE1y5GHF4el7kHJ9HnEFwEUl6Or2/7OqBCrqn7p3tYu+E+lVElWkj1D16CZI/MePFW1HWOxhk1Kb8lLl+TV8mz6gOAZpZKVHm03S1F/auGMjj62JjIdRNCA+CyvhFn0tpMKtZcDt5WTZZFoGRwlkYgdZX3eYHrdcKLjc9zYo4hoZC2v5+ctYy6Fo7EPmMGJ++BnV8WMMQ4MaTm3wAbSgUMmnArvqUMM8eQkGJUdYvIqM0166p0lRdCzkaAQmRwYAWEQYz2KsnXdJr63W0DgDog5oCKvMjq3DAovk2QeB0rcmlG5BtBSPnHgg4bPijR25IdIqvOmeT/uvzayZZ76jbn5p6/RWl4NHBgK29TJ+qS4A0tX9LPx3mJZrDDL+IyrWaPuWtxIqbdIU6qb9ltrVI40AidQHeg/nRAZmYY0QOwqV0LwFvDQ4R+fSgqonbxMTkn3kZl022AOLjX00LeBLIskyLuOu6AXQJzTWHyg1/+1/7ggo2ArncBksZmpFglfst6j7HL7RwOzQEVVuFJ+7MfIZgu2Fj9NlotuA88/KpSWSnsO2vqmLs06Vvt7VBhw/AM5L9nD9nhPOYVacHvYuY8Wdgl1+gnALmXq/awk0nhrTE/iPykpeeqvpuuQhrGALArGyx/sZUIi5lFdlGskBq0pDcwi+ewDb+Dm/+l8fco/GSN83U4IuagLYETEDBaqVZUnDktncZBiykjLfbK86sR04EBX0qBD+2Yq9NlAPttG5Obwvkl80FDXDSc0w0f3HmGrluUDZK2WT8jTHw+E9TZzdlFxSoC6phE+3DShc9xTH4uKD3kNqTpUKdPSjTC/V/4bGm8AKbPhfUfDejyR1A0eNypByStRpyRPBKL3+MxE75nUpBBjKqq+PdbSZIQihsm9D5J9k4WjVGCvq64CwjhaBrmMkbnc+SJeMQnA08z4dIDpSyF+qV4bGidiRKEasv62vVCLfOVi7jZ1yh7hQFbSs9A+/bPTbeJXIOYA+i59Z5F0tPNv2hRFfkamy7CckKKJyyuTBZTmq3e1xU1KMI+YWMa6BuC7Bs5P+YVLJ/8ZxvUMYMCr18fdjKNjhmJGLyBnrTeNen+JXbWObpzqFobsON0yUrEPo46zTMFiWCoySdgEINvt8jhujD1LNeEFz+1d7/vwBJohw+hl5o/oCC0UR3UuMq/o5FRRy6HWBmjLXYTm75XBbrlvJJpybEqSqL7XH7mwvRL6poqmtUsSU+fizJQ95oi3vNN15BKFCrcAAbHmy0V+QK+VtwP0AhHtIZ9NzyuQsd2flIbyStu4oEdWtvJkxeKt3296SSKfRr31bFTvnRhLgcxXiaQBfeotxVn3fd9X1MmzPDxb0sqC//TA8r/7wx2B03HTxP/xMQXV4K2gH8UaieL1K1jCVZ1b7VuyWCICvu8warN9SKjUiG8S4Y6cP4kuufllqJdu3EewsM+xxMgbbcmbkOwiVl4M1nwaU2rE0+1HnKwDLnAd9xahiwpGBmlzUeO11QbP2zhEAhDAmy1reYCZKiiWDozFc8zkCzHIB8NAC5KnFqoUpTx3JcRq9ix/mWwqZ3/+UbRdjHQbLPBQUapxv3GO2opmSkUF1mSTqP0nLMpMoRsqrgjtdtVP8/YZFGHlJtZ7f2kF0PlzR9Bs30jqngNUnazLPAuDWMytkwUpUNniHkF/m71x8AOOe29MCsmET77nHDShYyh4SZ6/rVu9Hcyv8gI+mVkfkYaARsYPa/Q+MWJIxAYkuEtiB++rsnMPsuDQpTtz//pMInSy2UW67Y2ngPpNlHh0e7krDFcoaxDa5OiL2FI0XZeJwEon+GbXXTCAE+G923uv/BAhPKB4hpKZ3ygw4zkEJH7RTmncotSDD6b1AYcc/QOXP5h/Ch7rEyM21VBRKiphE/uDt5L2spB9W7xG0MseenlRB9iMFXwc6Id/ixplwX8bhTh0wGv4kFB2ZOzDsH/D+aFkYC71AfbYQak4Z25H0EKZ7DuuFwHBN6AczJyieLZOaete90NTEYbANyVs9IJKoHd3GLpflfXc8bF1QN0XTdqheNjoecZQrAPkOmVDOncc9YrV+qggIVJtqJvBsdDvKaIi5X+LaZGSpO4LZpfBuLF4ilxdkT2NcReXgwJIZGFwcn6nV6GF28Q34FOzPKpue44q74rmfacAOfmE4yIE243h5dVWYJtLXYBkBQLFBZFM8Ack/DLt8dagfxaZ7M80GAfuRLz4APl0q80eGGckGUs6LPUB2lgHP5AkkQcdume5sRsm1nNHpHfk3pm5kfKwC8BRLpm/6iEN8Cut5wG1hkQhu4LNdS/gYSDKR0Cguv/zH9rOHySKIyrf6e8K1ma5RqbYhfdUmYVNSl81NZtFF4OiVEn0pbpcm+/ry3SC5/tJOY9+1VjzPRF+Z3PJKWnaJ1voxt4alHbnRbi3LjNTgNuohfaeSUV/R6668yZs3CBEV3p3uTN1BSiiq5VikR5F/bLLo6lvuNYbnj7LI6TthhohXP9y0NXjQsaLLOVPUpC5khsuPs3hbxzlqyo+qnEl7woPJBl6PWJGoqu/vuoO8cJvgf8gq5qRzF2D5lbs4IgHiNwXSkKy5ffDkJOOFeUZK0+OF/yVzjaM6qt6LAas8rhETYkS8xGwSb3+4VWR5PAIcqEKiJn2Y02/YHQtl8aac2KFW1jCANEaOg/mx34xo075DqfixXox158APl73vYsC0PSDMSsPhX8uauzrCnx7Qg/Ac/AwMsNdQKA9XyYYG8hLFHRelNE+3PlHBb+A0fsRClJFpykxHc/1iZsUKikFtyi5jDPvAKbUSCG/F4m+ok9tPchzMLfrLaJadlrK0IJy/Dre6q5PxjLgAAS93ktnrYVxPl0mlNX+GO96XbIa7dkolNYkWfNAX9Na3cXurfOj6ieav4e3PbY78L9IPTIN6sxyHc/CPgK6DjD2YQfUk/YVR/z4R+hGIpiAGEa9NL7I3HXLjPMf1v/4+Sf5FUQUtmqlHbBGhLRmRDQmdUJ5GHsN57ERihupTOdcLX9iW9Wd6h84PPTfp1gGukpRkcOIZegYKgdCj5YUz3gLuQIZVWHA0gMgosmF+adSntZOFo9ApaN0f0twj0QAiy+KiTSXWfFxbWte8Musq4Li8v5XiKcHfZExfefaREJbfdNbCe7kxowsglxZcExWCr+F2FmyRquEaHvv6nI0XCU+Z3/Rk5B555Sr218J5mWR01BWOhWCXBINLn0PJwaK3DEAK1Lud6LEsUnwMthZCnYXiqqleqaJM/08lTW0gef2S9Bn7z0R474MYWw3lm9hYoxtKxiTW9fpPvhLKA8Q8o9HL/hYHXLcL4XL2y+bodK+aX1nURum4m0IS1i4KrPwmoOymXLaeubXQ+zUiHofckwnzKEN6OPoKtFVY/mwa75TzTfrlkmvcEoudSXmj9wvQ8/Ji8hCZnCQiWGLZ4kwI4StC+OJsl6VaRZfow/Uikq89aBX6Iz2UxE2crwOZAFXHHYsU34a4TsuxTfXDOb4Hkf4WAsUxkQXn7MOleRJG1Z9CWPMou47CyCBfut+bqIrgrNlTBO27eUJO6YEUyF8A4cGctZn9tJhlBhUp5AkQqG1Lpx2VpJxFHNLnefHaG2T1gImR17gCFvG2oZ/vwqBrhQqsj/3SfBPBB8s8SP+IPRcXbVVh4vgwMdRVbewGZE6QBF97evpqceGXHda518MO2bgG58npSBbpWsmIOzTsSOg7w22aGSjfRWwGdUAT55qUWVmZ+WRvdECg8Tc7a6obCTnGZPvLLBhrpW0BgF8QVYply9qZA7p/RyzpP9zUSN7g7xxlShobb9HyfYoIgo5aZoQoQuRHFCjZmomEwQfmbus4YXsmC+trzBwndZ2kco0Lsitp2Qnd7GFr0SlhP6knEn3W5sqA20TQLxsrWBkD6cpWGZzze4Oqxy6ODBy8IKBSDdLa5Ui654wV3Azb52RAr5nrqDG32tssMr3T4sb8bjQcY5YZLBiKAW5F3+8mb4p6EJ6hj1s5CwxKdwMHZLMxfnWxnOTwmuBVxcuHKvYDpgOYY4B2hZpKrbzJe3j5fNMDVU147GgogAOdZnDijIN/0lPeog/dFfKVzTlcWRz87XuDTeoDPUdG92vjQC6QOAcekpENolArvjhcT7K0ulc2AB+TT8cWtJ9czbG4s/SO+BWHdYmU5PBOhIoEvyHbEM3mixtEvgEb80qYDXah0bJyS2g8dwDrG8q+v4iGS7XDI8peAjAD4ki8dJ09tFR7YuH0uvyDI2ntDrqHplbw3kDeeOg6/jvjYh3+BLAjA4hmeQRxajdWkmzdxL3Os4ze3PY/FSwYZpV8S4rxwaWn10B5Y1CvHAv97v72GXHR4WCJu5U2DtZ/9z/6fqXYnb0RffGepNeUcHdh29iPuwXVIi91ObwM6cA+gg7KFy63+9cHFRPH3MGjMDPc4b8CQwX0xYPlkf2S87eQNBvBCnMCsrjaSXwymvV+05aOJs7jnU3F5GuALsLv6jn8dX9Hdv++GPFd49IPVz2jMNTD9qQ0bLzcx8zQRjpZ/5sHLDvkLll4HWSmw1Z3IHqFfghNID062/Ns/9ytHLudfGeq+3CJxHGyGrMptnk7XAPuKa+r2vlW459gJSRwc59J1Ayymi/jdMNFUelqVL8eg7yOwVwCAnFjjN1Dq/yXD782GYZtkdsSBockG6zuyEtea744Ada4p1i9W+XLNQRE0MVHL7UyqrPUtFno8N9kqQB8CotoEFqEn/j51raZ0ZMfTEreIkzJN9xWE7zGpC+45tJ3QsdQ+EmhWwQxkFDpOfjpXGrDWFq4VXKfTfFHjqCk/7V83T49BFzCAfcp0X1Bv6PgAC/mCnkXk6vZakAiBvkK4kn85WY1jqOPJ9DMnbV/jqwGi3XmiGZRaZdCxlPOe1/PxdS4ehmxTm+eVJnMIoTkxDinyL0mb+drg15fhu2yYDmy9zpGCHd1+OEemPrJArWOiPDWw3iIuWo5gXa4xr6AphbiLlTLUi3OqLMijAlpW4pJXI213PYSKWmwMf/nGkHvr2myY6RqCTEGrrqm4ZjYb3l4K5elfuHXTLoPX6Uvt/dVvtBp4bAiSaD3ofFNE7tTl0dtFiRi7DEXFVOg8hPQbb/ihDxXk7IT2FFUTytRrZVAD9ppLnGl8T0q3EQ42egVgcSKR7NwgMPnXD/mNw6GsNt6NaXmexrcxLi0t6a8LZJPd6nD+H/yYfbBphXTrz/QuRhaS3M+7JwxstKKqgqOXuh/84X3w4oWKisgCGP5XbLPoNOKvMEZ9l4A8PHcZuGbEPierOAp+DJni8rV6Ur6eg99yCns1Fd87qxBq9oKu5jEYXBNGLODSY+aEy8rhsW0vsJLmSfGn4v4VAtTr81fDvlh+iP0ekKNvzQzRJPzT9z4p1lQJjh+Da/t4NnbzDoJX0Vkimq6fHYLncNZiOBa1nvCFkiTvatLZ0vG0TrSrpOx4uCDcsJ8WRUxgVtj2HVsHGMCNQ+S04Txo32rSdtmFsyu7LKn2bWM32ejb9xEFDyvksvF4HHzPrv8ZNQQPoeTTQqi2tLIMMe4So1w6bP2sXP35QEEsBFdP6gGnw+2w9YbmDXf7s+DigBDXNCRzd8OfFoxHlFk4y0h89vv+5DPT9xT5hPKgsABUVhwM64BRxG/9QvgBVuHXvH4Fmw2Hro7zq0QRUbEVIik27E1jmWRhNX2ol+HHMvZoCdnK0wr+IPYjpceL4SFQkJdmcZ9yv+T6VLAU3j92+fOVOIoedlNQUWfldAf6TuZ2VN19NFjZz3YzyKa/7eN+O0xF99ieY2Sbg2Bp1T2WhGSU4ANM3y5VRm7u59UC7eRhBPG9NtiIvOGw5skbLvoqixW7dOC9XyJD9nH/drjkcrLFvX193jN39fnbibFmOLbo2NOv+Plv8CAaPvG4ExpIXD8N9mgJ96bzuPwYEjEwyJS0jjMCTdEkOSkGs+ByrUdU5un9QCeBtVdvUpwcMoUxpYX3UMQpDigmkjoFV9rA/nOZvElFr67Q9u+TA/A5gvepQq3lR6B5zwo4I0g6efL/a0nHN95w350zE09QJ3AZ0R5Xd4VUAme+7VzUzO2y8jwDvt/cXQYCMMljOODyOHu9XASvMVIQJ4X/VRArghjNccdnOkBu2szJGbwb5rUd0rSt06eaISwO5ebSBDLnYPL8LxkqH7D5keClUXA+Y5osCkkGFZtgGaN8LSELBi/tR736pQhGle98hvWRD44kf0EoLyLGBeOdWaCXrl+NBRs7WgnwKy9qcFQIDv3PzIGSj+Woo2YjczO6npC5ZT222iwwu46XAU4e9UVLc9RgR3dFfS8FU9F4tn8j87/NvTGfONwGU3dr2jXoJcXgjjUceLbxMK5HV7cmtIMmjWISmWWBRsIVPUIOH7u1u+yOVdHCeqqX3KvlI9girWrDu/D8Vl8lAasOiRKckFKGpN9+umEHFQHFEJIXIJghbnN4Z4v5lVIyWyJzD13quyFPGVw0g8oWTJLPo3c6iJ3zaH69oAY5ful8bmQeYLJUvIRY9khntHEa2//sTfOozU4t+xvVOSLE7lBgVPTmepdUBezVWTXUmj7pv0edn4wKIXa4EYLfY/miOujdm/nXq9x8CphBeTWe/Cx1efVKgTKRP2ItTxq1IErPImDoQr2Dg8hAtCxoe7HjTYCknev3ATDZy42LY9WdlJ/4rby9AycxMzIkr/dClja3RA2yiR7tsyxBNb/BSWDLJpYZAySNjTOQBKpYwioIsqRPcpo+rK8bPsKGfLO8XnFX/B4Hiew4ZlbZR7ynjEa1/C1h4Ze5qM9Nss7o/nzPJ+QVrGaB2OtuFWLgklAk2salvVRKxCycloJQuSbR14+1lTIin2jZjy4+iNbJ8T73qXhwCIR/XQDiqX157UauvQU8wUgAv6nVNZPooqUfX9kduFZK6OqGzygnOzVTo6V7F6GQ9HThoCUzlsIaa1rCd4KJ91OcYWQsIn1rzlJTzJyZ86XS192Z759HPjhAkxRMkOWem/5VWvE/Rwy5aSXfXANNY3eVbZQr70XXf5bY+SyPSUM8QWVud56vo20tHZyPwZ7/x3GOiZHzyl6jSol/3Zy9MfXv1shPFxqmoxLXq74FEeh2yKk8IHR+UQASYZTuXGc2LSPZ/EUZ87uxvdbEM3xudEqbLbpaNHI3RhELm2G9MkyBihckimgIit6vlcPxEHjxRe5UHCoCwoCuK/Co2V5z6kjIkemvukr4zJ8BQndsj6nlc9zQ30MwhoVKUf3g/U3XMP/LkQZX8SWpAJBt5P9QtsTFOsBFfGiROH6RgNzGczoWjfSogktu9aHZ0dF+EOGNFeToNw1qhPDAiROj5/tHP5M+Uvr3SMyfIVD0mJO5HGeWDvE/4S/uCITy6Lhb/mJlF2Oqf79u0z5WdDbnBxVx175ig+eUyz8TGYQzBkFhKmbFEgrlRil7ZIZXTWJNDwk1/ZTc04VukN855J3ChMjWQWvva2xwR/NDOmY1tPze5a3nsv3jnPcJMk4MvU2GQk2SWmrh+Y+r8Lue9yHVwStB7I0PaIZNgfCn+62O8N0xCpVh+Ux4tM0S445WSyrh1oLn3rQVDEKgtPb8ZDdf28SgmrIvcCcPqtKFF0mHYN0mtQ3tHbYnePss22nDQ+A/nXymi7zPgbOAe79iiBQCjm6/Jz1+N1UFm+StRxuNXyZluNRNIe8mYvD4svCiMUGox2xe8G5bEcFwKYUPZ2DXyxXVdsfmqQxpH7QiCFA1cEYTBM1ZXo4UIy9kIGC/0KQ1nQSzGKeeys0VUuFiKC7160ZKyPlQjNPiBT33riEznUHPmhhwpVUT2kY9dEQaDUrIaIJndBGBny891iNJXqZDmG5XxB0B/1UkQwEh3RZq+KBqy9vBfYfNRxRaxMqsdiGzb6SgdeIqLMgQ2xZDgY50bOF06zOzgUFd0q4bq3cbV1OXKf23tjXa5nIPItcnUX/L0dJoyMlT4Sgkj8DdkFuOq276LgdHCIivBR4NDnop4M+inpIKlCCxV6nAW6gqlcgy6AetjLhsv5rMbaTT7jjM6QzavxR6HUEpGe0nmohqNoVRTFAXiqN/SXTCoHmSJ08XadROfxYCRn1jQCOUH8RptiwIqBT7mhKhVfODIK8t7sSZLbJ/HRHtG1lHVzJnJRCUZJNHxkTOasYCOChz0MF74ZqSfFccVyJT6HzigYW2igN1gPqv+RR5VEtnuI6DNdayiMMlz5OA0N/cZFCHs6BIkQJOgWh0OeGmPG4OxYfcC3MeGeP8ZJ+ICsnAMWLshKc7+xrOg1MjvvMMVnfaElZ9z9nf0S6fkoU9Gg8s4OFK1X8i9vXfm6uzlu8I0rQegoR4BXg/NOkIkuarG28RU9WUu3veDsoum6cXn0lNy6S4PHSK0o8qKURtN/pMFlEw6mecu+Fh5C4rmrnW2UWqQmyVj7pLqtRAi4CxIcUrxfhFhRU6eOFVlDXdJO44T6j2xfqvvLvxQomA2KTve/adhC3f1XhdIB9gq0S3S3/0tBQ+CVdklcFRP5E8H6x+AXA5Bwq4mgNNAECElueTLeORJabz7IliIUQ+QuB48a9ueTqwfkrp/uHfhChFUSEA9BsU5PbJnRJ2UC8f585aPOWLrdl7+BR/fqLQDLmBY+lOgkKPx2jpNh4woDSmneLRzSDT0Zjvx+xC2kV4EaHI2oOYUvNqIqdvehv9j8Wt+wTTzmOpi7b4l4ge6xnWtb5PWrdq/HtdJ3zvml6kli6qmN4sRxhGLjw+W/YnpVjXYgyhps70WANDN65Ecs3X7A3Fc6cQQG1aujRGo5n6GUV5xmQ+jaPFlBBnMiS/WqtrKHhy948LwnbeKyBJdWP0OI1v43aKgtuGecU1u6g5WCzkzZ3ew0W0NWrf2Y2jeJoCTjJ9KsPGkMVFpQKDjwcjdpVG6e+LAm+MtedwcwWI5zzfq6L2EAiZ61f3SD9bMMD+YGS73szBBAvaf2HUm7W3oFkVoWV+hoLuVMd3vEzqAtPYpReBo/VyNyfwH6vRwOLDN/rUKLPtakBAk9Vsr8GJv4VvkMtFd3b1jdQeF+lr1AkoEOhAwFwJnuskI9bMU71McXoV7FQCDpCsVTAxM/gXdOsmOCjvBelmhj3sNZoe/LKAW7fr5YIHhflwJMrnKgtOEq/sLfS9X325vTtNjN5idb98bnV3ykRjpJpE99q8g6/Ibaw7BmFnOL3Q8TJy9scJQzi5hITW5DFaOU3SaxExCm6vrF6vBMX0L0sGidmbSmAlIU2mInt9xDnm7S5VpzqJNEjTXBVaPkv5Z9ZNrBoX70vu1nGPXNOq7uHUsa8qgm4jf/l+3n8LsFmtk7f2e6Z7Lwn99AeEIXDZSZAojeqz3UxiBY3RQmnuo2duCcwYjkRIkcERIM5rAP6fBxnXOqRteOhhmUAtTkXsU6Gx2UILG21JOJO1yrP3HW7Ot6G3S86mbLBsFESIIcgTpO3hIzWplkqkfpPlYwrZzqwSSa6k0UIFe+nVzuo947qwPY0U0S6+DlEbTlzfx9IcMDkTOdEjp++X1RZEbvLG3n3+0Wj6aGTihGLOYnKr2t4QXeG0aZGFx4kzx953lTDdZ4aPOoH7zV3Z0+qq5/ejoAYCZuCGQiWjkYWa7R8zYPiqK6tQEJhaqbkrJcEDUHQKNcAYSFGCCtEvTEgqKoqdqDp7ATinv/WOZ7OXpWRlkwZt1PvO2htfsBOgRNtS/xHMDgXhgOepk1mlyQpWFg/uJ1TH9T6YFnRo4J10cL4/KOayuz54tlAVeP2WFZsnq4de7izrHpYO/3f+lHieD6bnRJcOgnNwfqxSyY56rxuNCvk8sYSMoGg5VLkVztvhkEYFN9hUlp4+AagLzV1TbgabiWE1yAo+kV1Cjw1lE67llKEKvMrsbYPTfBgJq+PJZ/VyQatuJLdaNbbp2jBIE5BRoT5EKZoJI6tSbFCkIqZMcqyh0dcgoT4nDxG4eWnLn9e6oqSddAVcW/uMNzONM9vQ+OibjSeZLnEdpWBvEtVl6u/qY4xWPjlRrj92oK35fMoKm3z9Ag0uOAVUQ5YEM4a6UwNvwUkSq6JO5BgbHO5Jc+XgPnod1RlVKuEDIQh8rMb8SHr4OenF4xWt8N8whl8aWvIfXHJC3DPc9ybjLHqPeh8XmXznWvenIinpFNpP+YcpNDJ+zHVkCix5EcFOUNW55VcRyWFD6iwa44GwqAqCcAI7vE6jUylMqDYhE4M960hdDd8iE/HLMEOt6neBw2oPwp5AVuz+B5FIpOZQp8JLjlr1cH/84ytiVGxdEf3ldoubvKjHoFF1+Xjy4WyKhkZi6cpNkOH0eTCfX6OgwRtv1NuR0yy2Z+3VrCZPL2p9iime+eG2fLyz0ba7x0Qg5DlHAjE1OGNJMI6AgF8s45OS6UAL77I5r8aHjRYFdaYNxOoFeGYQNswD1jd0TYE316PM6+GSNLdkdAHLJkMeTnI50BwIkmRYis5SWRltgjcV08jdpr7P3OxmulF3oFEZHG62Qax8nS+bQe6/feWYXUcISoW3jND+wvherdidI6lXBqnjzMhxAVnsNQXbyngOP/5IdjSPzgD7ubmKVruYjh4aNPEXdhCDbcfF8rk9VmVWP4f0Yc3J4lE+fsEp+Bjktk4KH+rr05vU55qLs7iChgSeFfdAVwFNV4SE0vpFdibWZ748bxVltr6Hq58MBz6XrBrUeV+2LIK+5eUU/ZmyCdhyFeopvDoPazYxcnwVcIJn6+DXGPkSdm4e4xJO2L0SYOowrERipa10e/cQ49qd4jgOBgKm/akbzb6tI9oCDeOPCAbvyahl3En15bpUtTiBGauzYw6kxv6Lk1LHyorpZdn+Dl0oRWWo2FU6C5k6cGs4Rqr7MMve6qCIkn4vR7vrfkDL/Bm46wJhqJTAjDOqKn22Hcw17nx8Tmk/ag5XCOG5rxg2VK+bvbAWn1ITiEBg0zyR89ADT32PyY0EiU5hSD2MpDtpjdPU78gmWjDfRopb1BwgIkOSCIJnzNczdAI1a5vQZ3NnNltE/g8AKB28SkWzAuYAAJhKq5QtZl2970fsZoNPOqW5U86bvGgo+ZMr20DIOBdAPp3I72GF0eXyZyKC4TbU3G04m9a4MgOLTxBNztwpXw/5YnBO73k7Xf2m2L/hIZfypTvRJeKT6D+2OPTmOnuy+/Vcn2BKMVM+CQO7BceDW/8jzizhqXw7zivhxBIgO37eUyjXgnPSGvVgn541x8Ie+ac2KWVkd47fdLx23yTfWPbGzitvzezK4WdHn1Di29KbN5tkimRCtdhKgIvu7tDs44sMDdlgE3+zTanXcJAbyrjkOd1XFaYlsdFhYHHrc66mJVazOrAGC9HR/qC1SqFpst1tTDHGMv2OEIVvS4Eu3M0dERkLHAl3VN5PE8JX4gCN/p9FXsNxhGO/+BDjtEDtLaDthJnJOQ2OG+mAlvY+G4kIk12QQXrCLqbr6Xr9zvRSu5xmIl1UjD8GNcIqkiBUI0EIRN3DANOVXAq94rC35nfjrdu37garF5E/wf4vFwmfEesObV/1FM13Zkwf4fKbqvh/1aTdn5AwEMsZxrQNluUC9YJp2W5rq2dYxXNGsnT6apH56Jh5bvwhgnrzDX9za/jEKS9ukFxHTbhzwjK2dYEbsw2IPveBlAqg9LbdXedvBPuHgesy5YwRLmgD5fZFKt7LBOCRteAI5RwynJXTIihvPi4WwXHqJqpoERBtA3x77OtYyfVsJAqzPpBnd1THJelUhmoKuVL01pZwD6oy4gmINXD9fzB7ASSErCNcGqIUAKrRbLOn3epqIHtVBgwz5qdyS1bFsnuiWzmYoPl7NTkkOwWNNSL0TFitADBeFLnopVFgewq8rSQtWc5o7PaaNkaei/4wOpXVcfITw2kJ8pZlw0DT3tOZeLArOjjqedIPKX2PH362M8qjUs/LQbGdnux4RCmTfILc9msDDz5m+wkw0iTpf51gO/4BkrzwA+Xy/ZvVUL5Hp+38vSQ+hApkK/vHbuWqB2vSUZUJ4wRF6q0rnxglZnpT6RrE/imhT+PFSx2YvnWJ0SgELO2XSW/EOQ+mLshu9ukgEESoLtlLGNG2UJqPYBlwH/dj811p5SkZDzNqe60KkXmfqFmUzVwxeawfrevcDh0/1/av0jhFmKI/H6ZApNnbMwixESNk7IzrhcwlIFHxKJf/ZgG4jFd690c7vPCVBx/9f+axSrMiPSoF5QWRdLI2xekEIwEeyU7nca7O+1YHK2r5QUz8RNJ8BVvsbA3exqng+XIk6eJWtnBjd8b794aOgMcTcFvtMCcPC+R6FMl8KJ4JOLUnS3HIyphDLad3WB/7m0TpCE2CpAR7rnF1et5LEaBew7R39d8n1aPhGC7k7xe9zW0LIFdL+70BkZr+OdO+VU5h0hwck4M51g8iOECi4h/L9qNzqDBcYg42i2cPIdkmQKxItt1u0Tk8ZNV/veq9LyG1L1cYlcg1jFktLekiAbKzIYrc8jWZA0zQk00CukK+q6P3yAV7gPvMvi7LK2+3lqADUFMe/ZX2Uo4CzH35Of7lAv6YynzEVxOmiQNOKDxt9Md9F1MvgbhzjMc15E1HbP2hRtsWBXLmnffY4imTaf8lOJMTR7+tHYVaBfGlMUy28fANmOrQtDVBONpUIy6Ur3ZnuW9+R5J6DN/e0D3TPTeulc2yh1WgLjSnvu+oLvWmYDoiTnY7O1F+LYkcB39hfS5DOC6E+IuLqQ//xk3Ndw4+GP/c4lZVQyWnRKYc1bhCP0afOhN+RqMkhpOYrDuWn6m5AmP0f8X3ZtrucH6YOlaYLd0wBTNvM+NGg4CZppHTh8XQRt/ANCzHSmx6BRqxRwSTI7UIH23Hn8Ljes0ef0FK8yyUmZ7+bcHPMurp8YDjVgFHmuPLODLPbbacWtUHrtOGB+w2H8YEv6m0MtsnRd9znKDXNeD9+23WulK+D+tD59CNZbTBv/FFIG0uztQZSeeeJNseFzzO11j2MbznUDMOBRs0PYXXXLFbgGhUns26ugiKU2ovlKU86J/mfnmNHwbNxx1/f7N9AhlJ0caZr2zBXCML0+zQNckaRNWgSTOeP8BuHoRdLBfLrEYYVCVqqEWNqDhFDFobzQII+ErwKx23G4MySlK7+XiOH0xk5i/7jbK7/1MAEpb2tiprXfnHrUAvj1mg565s5Z/4AuwkF2lWLblcSjmcRyvnYkHUHYbGf21NADXY2VBtz9Mu0HfA2zpa4UEmkwNCaY7jydPcleFUHCYbiS8m5CTuZLoGhN9fjDIQEp28U9InJJw1W0nRoLo5kT2e1f1k2as2+iFioEXELFQ2GcT26vWiA2HTNs+UXL3rfV2EoEcvH6VdOGQqKxsVyGTzhWYotG4Q2RjqwMuKplLOZ3RYavYUnnoYcT08bZU/NO42lA/MaZIZyLvVims6vANtHIf0p6RD/vNxXcM7uBV/55ojwcxbBCJjPjaVVhpOvhQ/TbqSBXiYNCL8CSnqbidH7dfqtBgx5/giFvH2Z5+z203oY0dW3y/e++FMj0Px03JdOGyWlYLZBrF5mqIoYMKjbVcAtHMHjBrJOtm5wRgScdUWJbVjW5AFT0RVaGpLajZ+SdRvdViQSrielwHKYEIB81+bP857lp41Vp0VfHir8WDV+MlsG7ee9ngIFrZ/dZkovx+zvGHcfDrnyk327OGh4BCQV4eJFUl/VryoN8i6qDg5E2LNcjjvjHB1iFkLqz18DUbZfZnMSzRb1jwLfaVd4yfJyGric+aiQT/TJ4H1T7NuzelT1SRULqEByh26Hnx5JNAIuDaxS5UCQqQtgpMXK9DllbOBqLip1aKVyQUZYDD65rI0rK/EJJGb7YkRGfD6pYrWZxMrY2mYk/mi/CSyTuK0vfg25jA/vz4WEAhxKmk+81JaTLVD4926SGcrYg7AiZ5p3sMez5dNlGxBVwH6WabCrnpMC8ZaJo2ALvNZshwG9E0beNMsMdAzL2y6c0TFHkeoIS/2SelK9kdgSpNjsNDORIm2n2u2KBfxhqiNz1pNGwDKmy2/cszuMhsTwchOaVnstFdRX+Pa4LlS6aOd+zOQLRxJQtLK8WVhcU6fx9YAlW53E7JUURKkNOmnb0L5olKaEa5htwGRyQHJKntB17Azls9GfWC5ofjalFSQYSE0LYN4gKYaL5rjpixsP8F1qjQq8AJjpIKBLbn65qpHnL/YEWp71X1qMVwoSVTv3l72ek6xDsqMp4WqAiDb9g7J4EFFteXzOlvrLcjYglTjwrwLsk1+CigiGw++t5/F66FIlBl10oVs5sgtrmzbX/SGpCQLOvulpsha7i7bnMB29G07W0m9jNPKnvFyXCaSnZGzuaxAv2Ya7Pz6pQcfREznpExNZTbAka6XoTu94n2mMNRLa4OKSdx3CNCOw50kUDdZTvUNSmCuqpQkJ8tLbMmC6VPsHRk7vJiMW5/5IQIrROCIJwMpAKHbwtcn+Z5XVOE3tRAVM0j5IsPRKgmM/SR+6PDaxVb7dyPYkIhIcz462KDjyjchxS8Knvd6ovIxkAtPa3S7Ixkm7QENBL3LTNYbmmSVjIw7sr3wKkvsXOi4xMo0C8RLjkbRQrPYWop82Lg2X5mkI9B1rMl491J86AM+07dJ4C3/7wDeOk2jrTDi0L/i+oj86DSxWtaawHY7sg82R5vvJkMjmkj7iwT0adxC9HNvsRz544oqHwMHuDkgnrmL7aCWw55rdn6pQ5+xI0+K6X7gQkHNBRUIaamvUJ9aqwBL8/bOtB5KoxLHooPwnM5ISAgLfg4FOWw7rO5mvlqNxEQh8VVGN76EwfjzWpTOimfMNBRS8+UvoJotMb0K9zYZMOZL7AvC+BvLEZJsWIe0YXnkyfsdct5GIVAbIWqw1mUO3RDw5YfGFQjM+QSJiUhtWES8+k0SOKkKIPa/Mk4MNjw6eVpBRJmabIDDSzCfwwkuOpkdtJoH1Q8ylrUXHtfrK3Uc+SrTEqbPvKXyhZOpCEF9HspW5Yxc+SNXsaw2pQ16jyQ0+5HKkzxWJvuUV2CtPa89s1PiKbJ71tUZlE5BG2djqua47H3Dn/oyshlPeVbWVG8eQF6U8Fgu9YckZX8rn4eeBC2+zibvhu6xBDmB09YwEw27f4bRaGv4NApiNAyGgmivZ1uGxqzXD2CVyomV5kMqTyK5B1QMOpIRN1ptvkJ7pm4hBdWz+m0iHU4dH41nddUe4I9WWMC39wr7XCdcopAu8xcu1PdKNeA9996JzTcxR6jxYvR658q84DMvArPNbQIGU2V4lC3PDVBsEJkuqrsHgmjFI5ISp6/9o/DbV5X3MxRet5IvWerbznJ9uq05wqMEtaRfizTDiIQ+wqhp7/s/Cosi0MxdFNLy/ZhSZImQPIGTwRHME6EYKxDafsyQd6ABkvex732fzxyU18lsxEct0hsflqFKl88GXAiAzfchre7Xft+u9pPjOuoIX/0JSdKqKl7IEEgBGwQ7dfJQ+Yq000Z5pDmtCTiV3pZBcqW8ksXiqNs0Gu9M4IMy+R0cNAfxv0qOBOG7PpSIJS3ylTUxQKSuEbKxY87WQ3UmqqThJxU9aUZaxwKotDAp30gbWB6Ghasrvz3bkADUM0/5DQW3nTkzDO6y+nrEdVezDb+EYM7mY2IXxMpWZriM/n0t3EOSBDw0SjzPkbnY0XyC5y7KqAZY9XNIs0Ebeov/wYdeHgKMWy83hlyT9Wf3sPvACqqgIGCbYlDw2VvrHpz42mK2KrvHNt5fD1oLxqYSGtknoMEUENfL/d5wDwuilDY32qTfwo+RwNO5owAsLl7OqPDLpr3ioLiJH4aJHR3j0aLJnKsNR/mIPr5QFWUFd1ELrjWmdiD5VJ96tUfOiRj4OAo9+xF1VkhAagvzz4nueURG9/PDitAvmcQTjGBQ3rybw/Powt3j9w+iIAWnsbBKomDH8n4MXWbIMEheup0747Vwp53elvpdBRCwiT8+d3TsqKwQMj3NIcrhNQlwy96MdQrcGufReKV8GjfGctH1ubybhFMgXoFz3q9GneQpcx34RWwaKcCZDT+uu1z4qFAVwaP/TqpaoL+fF8WACceWjPjjmIKzNKY4v0QnqBWofkdZiehqqBs5pua/yLxN+enbYRBs+wlzwp2MP4iJo8cHY81fjHRdF+fPK74y+kROFVSs6J6XSqf/txTuJBCFBMRyaPNZIzsR08PFTwy2gkUeDpmudofXOw/2SUFZR+QmCdm+Flw74j6zmpAdR3LRA1utHSCbq+OQGbEzPA2s0/3Ye8l+XVQFuTXXETe//EKOojsxDgYwdvss8SY7w1y+86Z1dc0s0TbSfnYdQ6fqQfit7UbjpMyDYyjQ7Vjt+G3XVcStTpuijCtiA3Gua2agupOkT1YO4vCZ1Yhr2fBOwMcZyR+8LDJZOiqisYNNvZAjPt4o05bagDaHl7wqKgtwgvGAeGUlV872m8HdmpjOT1Mg3PGK/MNwM0csG5MvYXHplpBrrtBYPKiUvFppL6QdM8KKax3B3T89Iv9rj6sn/kS3YFbh7PjxiDofFzXYY5J81fVEDJma8mzxpyuZqIq/MIz5o8N7+YX0zKdhO4hC/Y3PIgSc26CU9yeqTWp42C143l8+WM7vo78AcGpSp+Bvoe9cALq22W4/NY3EwMMfoio3aew4hqbPdpMqC62Y2zwJtjrh57kg17tLwvSpbokNh1I8YDeoteGNnYSX/QbLCCS35lhx1QtDDVYp2d5zRtpI6slL8PB8L4LYDuWxKs+JXBfONxImCCy/IoLGQVp4MErj+a6SKsVstMR9ANmt+PIfS6fKu5KVhpZk+t27ytVG8obQRNJQFyp6CBAtgfpAnN8MSTpAChTX6oKIyAl6H7dYN1E4YPuvF1V6nDwEmvtw7P9cpavo+8Vgtk9xA6XdgWPY1XcWienfdM06bonmDilwMV8l/KPX1bJH72sVW7ZsZpST+z3nAOezx1YCd6Q57qUZe43UvM3jXmk6DtgLaV3hbI5F1yXAfj0+LAX+cn63mLKQaLYBSjC4KK7C3ZngFcMFxz53qAorpKEqR88vq0KuA9Q2lveOmAG0BegHdKSiIDTi1Azdm84nG6t23xiXlSYVyQRAtDABe8vzg9MVLkMIYoaj7kDcLRMKy4DhEp7XtQLWyHliYAdnPP3meUGVKuX4y/DFBEIhmSnWe7cRPs91+R+2lpuPsRahhHG1bMWCz8fYO6eTZDLOASgWMAo7oTBUICD4f+Pujq3DdRuYL0Hby3lEigVqE30/jSFK5weGmkHW7MLh6QFuWWETAvfu6o2fZydnj5L94lLkpgi+QEW3GPaFg+iqoTIrUzMM9Ry/h1u71kI8XUCsHLYFdWqmMRvBWdGGQg9V3XFT3huvjFBuEm8zF+oD4wIL1ayJNYhkJ6/IruUYONFuA5YKsExRnyFfxyfPULPVNIvNaIFWf8g8oxNer+olx2BxduXDCpsiU/vI2LCweSwQvUFUTG1bwW9SfMG++TJ1sXOKr6apvz5ohB+4ecyvqHxspmVDUrG7aopyC5R5R0JuNA3ZtQrYd8H2mO/LMwttDnps77hMQhxFkEPLVF+jn16unGAV/+8ZuBvZbAAqH+r6EYwACa7lnYXag3fURcijbLdgt8f2MhWwVZUo6eZ9s5jOgsTXcH2CafOjWtAWId62dAVSLvIH8KlkHNJN0pahcz8fZT63SgqPC7Kag316AQ61ePpcgl5TSsYGwMZvJS/lk6W8KaT9rOF+Ys3emAL3xlwxNug5PsjA0w51g29/42eDLFkF62k/JiK4QPkFrElFhaG/pFcCVb67GuCVgLpDX2wZFp/O08uNcO51F2aJKwFYemu+Xkkn1hlDm1leIrliLpLYvUowaTCQFApay6MGbEqNImF1f6qJPmPT1gCCd+V1iOTojclHOFZe+9KPlD/uI9AII8990Z2ghzYppw7m3OZZdAS2kbh3R/VqlnJhrJj5iVWMf4Yu0IuOKFFfMX0+ttfuopk3+glzUuO1uN2fEoDGAzKM+ZQeGybGOzk9UXi6CQjUkVt+EDsa8osr9Z29bykfwd5PUyOudCgBN/0y6ufJjYEwmDojWwxKXP0SjRJ+QMTkxj4bYp88fg9cNWG393GsjeCK5TnmKRT9sLywKumVPhy/YcBvQnYxiwmVgLeTv9jqGrTDLgq3HJpvm4+y4OxR+nRyZaizsmr2wlFtjRNtbh4I8pqQQQqThogthJ1giYvjAl7CRB3fJuQzugXvs1BAtTuGY8HNOez2NqSoMyIWb9N6Jqn0KVftQb/SNN4yOR6clhEX2ZDxigl/R9HY0tnLwnDe/17kLPhbjXNFWwYHzp/+YQ3Cd9PG2xxdsd2gNi//FC3y1zLVvV8E9+SAg+rRLROyXpDGEalzibhc8Qt1HUev9uACACAts/RZiJRZTiTkXqSto5COLgsY8v5M5FvxLknD4adOwfk1z3VsWASHSyMi0+LvwnuFmtwhcyyNqkI1Sxan5vA5L6pLcQEAeN20ZJLWhS4TCdUV9BY70hq/KW8shNwjhs9h+KhepoFR8klLwWn80/I9MMjgUMDwqj6CE82ZUZ3zUSI3uQQTwtQhvUjTHOXX5FGx/+ZhCg3Lzbdyi+cvNhPxN4bIK1MIRy8Wjc35ei30eAhDer3oDlt5tdAeaWxaYzQxWC4gAYXZZqmh8AJkTc/gayYv75Tc/k86gTxggZ///j+szC/vzSQd2oDu32q43C0jv8E7YuY50qEimCFtqBfwFK6VrAuYb+w0K3kQLG70mXEde/COXfNBG4cwYJGaEjv7m1S4GrreVyOfdVE+MtCL6uoFpjTNSSWgdQB46o3WjI2DyYbSvCNM/HIDrDl04i/OGwkuIeurOF3CcgCf5QDf8wZ8bzERHXo+IIMd9zQ/gDvq9YrHAzZ5AGlGaQThX93QnRuNjiDGAuE49ljn0FJdgZCYgR/sjCLjn6qVf526dWu+X6D5/Cyq3SWFyCx3mGRAhinmkonD4rQBM9lmnVQRB7xVGdygw6AtPx5UO2WqOUUH3OTHu86vTby2HAfabDFFMg6jHyJsALxpxojaqNvGK2hkfg+kYkO3vIbAX0TyGQWiNtxOcs4RGyffawbuCu9zPgvqE2wh5lfg9S46YAwejJdNBa/qU5GTnJ55qWkV2cQEl+55EFCpy6X5U8tO+Vn9jnBaZLJy19CVdt91LuII/wqxBLfZAORCJJW7kzhjILuFG+9gtWsIPZvhvIG88dB1/HfGxDv8CWBGBxDM8gji1G6tJNqK+Cgb15WJhXZVvLmbUSS/m2AQEt/gZ7FEBlboUPlTXAPopoesuF94so4YW//+bpCqCoJHj/ry1Sfd/ndHccAeJQibLTO/prbKxcudRuzAoGwZiR4JR/4TdXU4NsHDdfiOn9DbEBKqKvuKtAMnILfxIg0zBXAIrapL0EXyXTeSgHXNiywnvfhcZOLqYD//4XMGwaA4i58XOrkXhNsrJZKFReGmoLRXIAn8PPGnKyVz5/z5lJJs0U6cIpWHLsog9SXGnmLztbe7M444Y/8tzYagBqjLdqyefakBwaiAD5trrhtw5fSSnwzNYxrDdDTzNakoh3O5HXdR3ygHSKWPnSVtBSxG8wD6ValUEgfiY3lzdk3EeBkHET62s+QI4/JjfbKvwALqRawlcJ5tNIehXFst4yiTkDK5/JBSSC5Ra/uWLth4wr2m9JbuJxlnUvvfXgCVDtC1gd+MQePMOMy9+tNx3EZJHSUtbkuME6vMQ+8L64Pwx4p7RSKqfyyrPgFlVFIh3+dxsehET/6fkngVH/VzFxbUcq3xZasH7qGrl0UEIyooxEayYjDztdioDZg2UDPMAP5H1aMte+6yMZMehGp4a5B6qgQNMOt2iM0SEQwxj3ugKEJD9yx3ORNYacv/kX7wsqKe9u28tmdPQj9ObNyA9slLEdtLfYizKmn3NsPyDvUfzXGrKmwxcri2xhDU/xq0MtGYWNJ/BNKkSf+mZWkXRvfgsFgSFy6yZymQ/0hgK0qJeAS+fUDZfr8/IqORGcSjwW1SkRNkKljpxLGrYQcwjduXC9s0UA+xEOhXJ5mOyR3tOYtN95z9etHYsOi7Bpgjgep9d/Zqd9HFGt2xpU3cMhucUxTbIzEsp1xX3HwZqMetBuXRBGFlG51kh7Rt3zw+xxV+Qo0d2qa0fmFrZF2NPFkid+/RTAgX8S8HpMCo8u8nzyVEOXf3NPp6+JfLX5aMGG+DPI4OQAwSAqJ5S9ZXrZ5Stt3pxrI02Exrqs4S/RGtZVgs+uIHzQiXuLObwx1SWLROlGNIOiUgcsHEoI7DqzchdfLzd0SHcFfr9Z3UhrPtA+aVa32FzbDH8wHPvOMhduPb2Pq/Wnk/fXmcNdHoNfUGN/5p1zxdd7UYi1MNZxq1lZDKNqu7w5G184/oSkgFVN63f53N3jMKRvovk8yQ1kvwVtUg9RWV3pNHBaWurf+ygohNRrG1X52n+AUwSJKMQWk2b76ywZa7Z9usRA26rYkRxs/hUye/Nvy7XJ6QOgtqqYhsIWu0eH4KfAVd7ZtmoUEi3i25bEXPMx6r4agnnLv9oCmdq/ff4C9ehV/ArLh07boqnOVYeUdYuuZ+9pR5b+tnYLAsMaHEc/ykLluniCG+Uw1EtXXDD/gr6AtRtP3LnFAwOTwbeZaSssU6lipKHY24xbtW7Iyq/286Bf2G1AlcPW1KKS/ZrCrL77aagz58aw66ilGmRUxQel82TV/lkeC8g1OcfNR+5HHBwWqImckQ1vIJRPd0DSmDr5mSNWocCTFgB07MvzMMEwbfwIIUM9Swvhg7mqgZBCq2zr61z/lGjiIDTitNs9E6RE02X4T79Q+l8o7/liRaXT2N0m0hNUbFmHhr41CCA1rSw6QTsRmibj0xgxZ9YSfipLQ7itPC16E8/exOPInKTa0PfFyz1kBeDD5jby17xWOkxudUMXuheyNv/bpESKBIKC8u5GYyfiYMY2gKiDnGVdAmeWXqWAO7RcF2y3eC3pvAx39jqHWMJ7Pe5MNfompAuxBWkDH3uZtQ9KaOnOztCSNEStfE0pxI3A0ma23LVG+y9oCFL0R5nwZt8U9VG4hOulc9XJEwL1cWHfNFcfz/riz3yBUr0S+59t4XzGOQtH+FbLjHCVlcQoLULTGn8K1oO0ezEHvlSP4d0FIScMvj6glFWODxPhnAyi/0CKmdcxaXXd/X5/1ZjH5BL/1nZKfoPMIlSIUTQsiRP+KoVPlA0xxy7ErpV3qa8LZXypRtCFplVPTXCr3NlCRB5KWCIvgtoa0+MrOipU/wVRFyy/OJ4aORfE2O57MtCf1K/2sZZAVLBEojrzlx0WC78qArJFU4BeOmDC1iiZSvgLIo2Enxw8L/Qqv6EXEPP9SVWXmoPMrMyX4nWlouwEqy3YnCP3oaPf1o7CrQL8+WOW01l2cFrSLgVwNkm6MEAUHXWzQVlStbwTYUXgJ6bvof1b2Ujks7Jy1O6q0pWpRzgWVb+z5zruX4whHcivJlAKKV20y2DsKPl4TD+DBkWhtip5uMYBRb7sLtbKtYyVD/xKB5apvRXDbR4RQH4lgojZ3SIVSUv4ereRt2ngu/RVZIiCRaYwAystYeBezdsp0XnzuMRGFPn2jq88MddoEdMlryaoPjN1V5kBrHOVUtwpim3Ns2A==
