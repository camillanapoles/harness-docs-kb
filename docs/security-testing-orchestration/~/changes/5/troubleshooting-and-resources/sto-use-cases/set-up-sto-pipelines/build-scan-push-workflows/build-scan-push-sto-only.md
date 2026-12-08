---
title: "wait until the dind service is available"
path: /security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/build-scan-push-workflows/build-scan-push-sto-only.md
depth: 8
in_degree: 5
out_degree: 20
images_b64: 2
---
# wait until the dind service is available
while ! docker ps ;do
echo "Docker not available yet"
done
echo "Docker service is ready"
docker ps

# cd to the repo and build/tag the local image
cd /shared/scan_results/<+stage.variables.GITHUB_REPO>
docker login \

--username="<+stage.variables.DOCKERHUB_USERNAME>" \

--password="<+stage.variables.DOCKERHUB_PAT>" \
docker build -t <+stage.variables.DOCKER_IMAGE_LABEL> . \
docker tag \

<+stage.variables.DOCKER_IMAGE_LABEL> \

<+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>:<+stage.variables.DOCKER_IMAGE_TAG>
```
```bash
# install git
apk add git
git --version

# clone repo, cd to local clone, check out branch
cd /shared/scan_results
git clone https://github.com/<+stage.variables.GITHUB_USERNAME>/<+stage.variables.GITHUB_REPO>
cd /shared/scan_results/<+stage.variables.GITHUB_REPO>
git checkout <+stage.variables.GITHUB_BRANCH>

```
- step:
  type: Run
  name: build_local_image
  identifier: build_local_image
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: docker
   shell: Sh
   command: |-
    # wait until the docker service is available
    while ! docker ps ;do
     echo "Docker not available yet"
    done
    echo "Docker service is ready"

    # build and tag the local image
    cd /shared/scan_results/<+stage.variables.GITHUB_REPO>
    docker login --username="<+stage.variables.DOCKERHUB_USERNAME>" --password="<+stage.variables.DOCKERHUB_PAT>"
    docker build -t <+stage.variables.DOCKER_IMAGE_LABEL> .
    docker tag <+stage.variables.DOCKER_IMAGE_LABEL> <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>:<+stage.variables.DOCKER_IMAGE_TAG>

    docker image ls
   privileged: true
```
```
- step:
  type: AquaTrivy
  name: run_trivy_scan
  identifier: AquaTrivy_1
  spec:
   mode: orchestration
   config: default
   target:
    name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
    type: container
    variant: <+stage.variables.DOCKER_IMAGE_TAG>
   advanced:
    log:
    level: info
    fail_on_severity: critical
   privileged: true
   image:
    type: local_image
    name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
    tag: <+stage.variables.DOCKER_IMAGE_TAG>
```
```bash
# if the image passed the scan,
# push it to the image registry
docker login --username="<+stage.variables.DOCKERHUB_USERNAME>" --password="<+stage.variables.DOCKERHUB_PAT>"
docker push <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>:<+stage.variables.DOCKER_IMAGE_TAG>
```
```bash
- step:
  type: Run
  name: push_image
  identifier: push_image
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: docker
   shell: Sh
   command: |-
    # if the image passed the scan,
    # push it to the image registry
    docker login --username="<+stage.variables.DOCKERHUB_USERNAME>" --password="<+stage.variables.DOCKERHUB_PAT>"
    docker push <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>:<+stage.variables.DOCKER_IMAGE_TAG>
```
```bash
pipeline:
 projectIdentifier: YOUR_HARNESS_PROJECT_ID
 orgIdentifier: YOUR_HARNESS_ORGANIZATION_ID
 tags: {}
 stages:
  - stage:
    name: scan_codebase
    identifier: scan_codebase
    type: SecurityTests
    spec:
     cloneCodebase: false
     execution:
      steps:
       - step:
         type: Run
         name: run-semgrep-scan
         identifier: Run_1
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: returntocorp/semgrep
          shell: Sh
          command: |-
           # install git, clone the code repo, and cd to the local clone
           apk add git
           git --version
           cd /shared/scan_results
           git clone https://github.com/<+stage.variables.GITHUB_USERNAME>/<+stage.variables.GITHUB_REPO>
           cd /shared/scan_results/<+stage.variables.GITHUB_REPO>

           git checkout <+stage.variables.GITHUB_BRANCH>
           semgrep --sarif --config auto -o /shared/scan_results/semgrep.sarif
           # cat /shared/scan_results/semgrep.sarif
          envVariables:
           SEMGREP_APP_TOKEN: <+secrets.getValue("semgrepkey")>
          resources:
           limits:
            memory: 4096M
       - step:
         type: Semgrep
         name: ingest-semgrep-sarif
         identifier: Semgrep_1
         spec:
          mode: ingestion
          config: default
          target:
           name: <+stage.variables.GITHUB_REPO>
           type: repository
           variant: <+stage.variables.GITHUB_BRANCH>
          advanced:
           log:
            level: info
           fail_on_severity: critical
          ingestion:
           file: /shared/scan_results/semgrep.sarif
       - step:
         type: Run
         name: build_local_image
         identifier: build_local_image
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: docker
          shell: Sh
          command: |-
           # wait until the dind service is available
           while ! docker ps ;do
            echo "Docker not available yet"
           done
           echo "Docker service is ready"
           docker ps

           # build and tag the local image
           cd /shared/scan_results/<+stage.variables.GITHUB_REPO>

           docker login --username="<+stage.variables.DOCKERHUB_USERNAME>" --password="<+stage.variables.DOCKERHUB_PAT>"
           docker build -t <+stage.variables.DOCKER_IMAGE_LABEL> .
           docker tag <+stage.variables.DOCKER_IMAGE_LABEL> <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>:<+stage.variables.DOCKER_IMAGE_TAG>

           docker image ls
          privileged: false
       - step:
         type: AquaTrivy
         name: run_trivy_scan
         identifier: AquaTrivy_1
         spec:
          mode: orchestration
          config: default
          target:
           name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
           type: container
           variant: <+stage.variables.DOCKER_IMAGE_TAG>
          advanced:
           log:
            level: info
           fail_on_severity: critical
          privileged: true
          image:
           type: local_image
           name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>
           tag: <+stage.variables.DOCKER_IMAGE_TAG>
          sbom:
           format: spdx-json
       - step:
         type: Run
         name: push_image
         identifier: push_image
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: docker
          shell: Sh
          command: |-
           # if the image passed the scan,
           # push it to the image registry
           docker login --username="<+stage.variables.DOCKERHUB_USERNAME>" --password="<+stage.variables.DOCKERHUB_PAT>"
           docker push <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>:<+stage.variables.DOCKER_IMAGE_TAG>
          privileged: true
     sharedPaths:
      - /var/run
      - /shared/scan_results
     caching:
      enabled: false
      paths: []
     slsa_provenance:
      enabled: false
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
    variables:
     - name: GITHUB_USERNAME
      type: String
      description: ""
      value: mygithubusername
     - name: GITHUB_PAT
      type: Secret
      description: ""
      value: mygithubpatstosecret
     - name: GITHUB_REPO
      type: String
      description: ""
      value: <+input>
     - name: GITHUB_BRANCH
      type: String
      description: ""
      required: false
      value: <+input>
     - name: DOCKERHUB_USERNAME
      type: String
      description: ""
      value: mydockerhubusername
     - name: DOCKERHUB_PAT
      type: Secret
      description: ""
      value: mydockerhubpat
     - name: DOCKER_IMAGE_LABEL
      type: String
      description: ""
      value: <+input>
     - name: DOCKER_IMAGE_TAG
      type: String
      description: ""
      required: false
      value: <+input>
    description: ""
    timeout: 10m
 notificationRules: []
 identifier: v5_sbsp_workflow
 name: v5_sbsp_workflow
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes how to create an end-to-end pipeline that builds an image and pushes it to Docker Hub *only* if the codebase and image contain no critical vulnerabilities. This pipeline uses two free tools:
- [Semgrep](https://semgrep.dev/), a popular [SAST](https://www.gartner.com/en/information-technology/glossary/static-application-security-testing-sast) tool for detecting vulnerabilities in application code. Semgrep can scan a [wide variety of languages](https://semgrep.dev/docs/supported-languages/) and includes a [free version](https://semgrep.dev/pricing/) for individuals who want to scan files locally.
- [Aqua Trivy](https://www.aquasec.com/products/trivy/), a popular open-source tool for scanning container images.

Once you complete this workflow, you'll have a complete end-to-end pipeline that you can easily adapt to a wide variety of use cases. You can also copy/paste the into Harness and update it with your own infrastructure, connectors, and access tokens.

The following steps describe the workflow:
1. A Run step scans the codebase using Semgrep and saves the results to a [SARIF](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/ingest-sarif-data.md) file.
2. A Semgrep step ingests the scan results \([ingestion-only workflow](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md)\).
3. If the code has no critical vulnerabilities, another Run steps builds the image.
4. An Aqua Trivy step scans the image and ingests the results \([orchestration workflow](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md)\).
5. If the image has no critical vulnerabilities, another Run step pushes the image to Docker Hub.

![][img-1]

scan-build-scan-push pipeline

**PREREQUISITES**
- This workflow has the following prerequisites:
 - A Harness account and STO module license.
 - You must have a [Security Testing Developer or AppSec role](../../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/rbac.md) assigned.
 - A basic understanding of key STO concepts and good practices is recommended. This workflow builds on the [SAST code scans using Semgrep](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep/sast-scan-semgrep.md) and [Container image scans with Aqua Trivy](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/trivy/container-scan-aqua-trivy.md) workflows.
 - A Semgrep account login and access token. For specific instructions, go to [Getting started from the CLI](https://github.com/semgrep/semgrep#option-2-getting-started-from-the-cli) in the README on GitHub.
 - GitHub requirements — This workflow assumes you have the following:
  - A GitHub account and access token.
  - A [GitHub connector](../../../../../../../../harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector/git-hub-connector-settings-reference.md) that specifies your account \(`http://github.com/my-account`\) but not a specific repository \(`http://github.com/my-account/my-repository`\).
  - Your GitHub account should include a repository with code in a [language supported by Semgrep](https://semgrep.dev/docs/supported-languages/) such as Python or NodeJS. The repo should also include a Dockerfile for creating an image.
This workflow uses the [dvpwa repository](https://github.com/williamwissemann/dvpwa) as an example. The simplest setup is to fork this repository into your GitHub account.
 - Docker requirements — The last step in this pipeline pushes the built image to your image registry. To do this step, you must have the following:
  - A Docker Hub account and access token.
  - A [Docker connector](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9) is required to push the image.
 - Your Semgrep, GitHub, and Docker Hub access tokens must be stored as [Harness secrets](../../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

### Set up your pipelineDirect link to heading(set-up-your-pipeline)

Do the following:
1. Select **Security Testing Orchestration** \(left menu, top\) > **Pipelines** > **Create a Pipeline**. Enter a name and click **Start**.
2. In the new pipeline, select **Add stage** > **Security**.
3. Set up your stage as follows:
  1. Enter a **Stage Name**.
  2. Disable **Clone Codebase**. You will add a Run step to clone the codebase later.
4. In the Pipeline Editor, go to **Overview** and add the following shared path:
  - `/shared/customer-artifacts` You'll use this shared folder to store the code repo so that all steps can access it.
5. Go to **Overview** and add the following **Shared Path**: `/shared/scan_results`
6. Expand **Overview** > **Advanced** and add the following stage variables.
You'll be specifying runtime inputs for some of these variables. This enables you to specify the code repo, branch, image label, and image tag, and other variables at runtime.
  - `GITHUB_USERNAME` — Select **Secret** as the type and enter your GitHub login name.
  - `GITHUB_PAT` — Select **Secret** as the type and then select the Harness secret for your GitHub access token.
  - `GITHUB_REPO` — Select **String** for the type and **Runtime Input** for the value \(click the "tack button" to the right of the value field\).
  - `GITHUB_BRANCH` — Select **String** and **Runtime Input**.
  - `DOCKERHUB_USERNAME` — Select **String** as the type and enter your DockerHub login name.
  - `DOCKERHUB_PAT` — Select **Secret** as the type and then select the Harness secret for your Docker Hub access token.
  - `DOCKER_IMAGE_LABEL` — Select **String** and **Runtime Input**.
  - `DOCKER_IMAGE_TAG` — Select **String** and **Runtime Input**.
7. In the Pipeline Editor, go to **Infrastructure** and select **Cloud**, **Linux**, and **AMD64** for the infrastructure, OS, and architecture.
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

### Add the codebase scan stepDirect link to heading(add-the-codebase-scan-step)

Now you will add a step that runs a scan using the local Semgrep container image maintained by Harness.
1. Go to **Execution** and add a **Run** step.
2. Configure the step as follows:
  1. Name = **run\_semgrep\_scan**
  2. Command =
  3. Open **Optional Configuration** and set the following options:
   1. Container Registry — When prompted, select **Account** and then [`Harness Docker Connector`](../../../../../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/connect-to-harness-container-image-registry-using-docker-connector.md). The step uses this connector to download the scanner image.
   2. Image = **returntocorp/semgrep**
   3. Add the following environment variable:
     - Key : `SEMGREP_APP_TOKEN`
     - Value : Click the type selector \(right\), set the value type to **Expression**, and enter the value `<+secrets.getValue("YOUR_SEMGREP_TOKEN_SECRET")>`.
![][img-2]
set the value type

Add a `Run` step to your `SecurityTests` stage and configure it as follows:
- `type:` [`Run`](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md)
- `name:` A name for the step.
- `identifier:` A unique step ID.
- `spec :`
 - `connectorRef : account.HarnessImage`
This is a connector to the [Harness image registry](../../../../../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/connect-to-harness-container-image-registry-using-docker-connector.md). The step uses this connector to download the scanner image.
 - `image : returntocorp/semgrep`
 - `shell : Sh`
 - `command : |-`
 - `envVariables:`
  - `SEMGREP_APP_TOKEN: <+secrets.getValue("YOUR_SEMGREP_TOKEN_SECRET")>`

Here's an example:

### Add the Semgrep ingest stepDirect link to heading(add-the-semgrep-ingest-step)

Now that you've added a step to run the scan, it's a simple matter to ingest it into your pipeline. Harness provides a set of customized steps for popular scanners such as Semgrep.

It's generally good practice to set the [fail\_on\_severity](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/fail-pipelines-by-severity.md) for every scan step. Leave this setting at **None** for now so you can run and test the entire-end-to-end workflow.
1. In **Execution**, add a **Semgrep** step after your **Run** step.
2. Configure the step as follows:
  1. Name = `ingest_semgrep_data`
  2. Type = **Repository**
  3. Under Target:
   1. Name = Select **Runtime Input** as the value type.
   2. Variant = Select **Runtime Input** as the value type.
  4. Ingestion File = `/shared/scan_results/semgrep.sarif`

Add a step after the `Run` step and configure it as follows:
- `type:` [`Semgrep`](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep/semgrep-scanner-reference.md)
 - `name:` A name for the step.
 - `identifier:` A unique step ID.
 - `spec :`
  - `mode :` [`ingestion`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md)
  - `config: default`
   - `target :`
    - `name : <+stage.variables.GITHUB_REPO>`
    - `type : repository`
    - `variant : <+stage.variables.GITHUB_BRANCH>` When scanning a repository, you will generally use the repository name and branch for the [target name and variant](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md).
   - `advanced :`
    - `log :`
     - `level : info`
     - [`fail_on_severity`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/fail-pipelines-by-severity.md) `: none`
   - `ingestion :`
    - `file : /shared/scan_results/semgrep.sarif`

Here's a YAML example:

#### Run the pipeline and verify your resultsDirect link to heading(run-the-pipeline-and-verify-your-results)

This is a good time to run your pipeline and verify that it can scan the repo and ingest the results correctly.
1. Click **Run** and set the `GITHUB_REPO` and `GITHUB_BRANCH` variables. \(You don't need to set the image variables.\)
If you forked the [dvpwa repository](https://github.com/williamwissemann/dvpwa) repo into your GitHub account and want to use that, set the fields like this:
  - `GITHUB_REPO` = **dvpwa**
  - `GITHUB_BRANCH`= **master**
2. Click **Run Pipeline** and wait for the execution to finish. You can then view your scan results in [**Vulnerabilities tab**](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md).

### Add the image build stepDirect link to heading(add-the-image-build-step)

Assuming that the Semgrep scanner detected no critical vulnerabilities, the next step is to build a local image using the `Dockerfile` in your codebase.
1. Add a **Run** step after the Semgrep ingest step.
2. Configure the step as follows:
  1. Name = **build\_local\_image**
  2. Command =
  3. Open **Optional Configuration** and set the following options:
   1. Container Registry — When prompted, select **Account** and then your Docker Hub connector.
   2. Image = **docker**

Add a `Run` step and configure it as follows:
- `type:` [`Run`](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md)
- `name:` A name for the step.
- `identifier:` A unique step ID.
- `spec :`
 - `connectorRef : YOUR_DOCKERHUB_CONNECTOR`
 - `image : returntocorp/semgrep`
 - `shell : Sh`
 - `command : |-`
 - `envVariables:`
  - `SEMGREP_APP_TOKEN: <+secrets.getValue("YOUR_SEMGREP_TOKEN_SECRET")>`

### Add the Aqua-Trivy scan/ingest stepDirect link to heading(add-the-aqua-trivy-scaningest-step)

Add an **Aqua Trivy** step to your pipeline after the build step and configure it as follows:
1. Scan Mode = [**Orchestration**](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) In orchestrated mode, the step runs the scan and ingests the results in one step.
2. Target name — Click the "tack" button on the right side of the input field and select **Expression**. Then enter the following expression: `<+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
3. Target variant — Select **Expression** for the value type, then enter the following expression: `<+stage.variables.DOCKER_IMAGE_TAG>`
4. = **Local Image**
5. Container image name — Select **Expression** for the value type, then enter the following expression: `<+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
6. Container image tag — Select **Expression** for the value type, then enter the following expression: `<+stage.variables.DOCKER_IMAGE_TAG>`
7. = **None**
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
   - `: local_image`
   - `name: <+stage.variables.DOCKERHUB_USERNAME>/<+stage.variables.DOCKER_IMAGE_LABEL>`
   - `tag: <+stage.variables.DOCKER_IMAGE_TAG>`

#### Run the pipeline and verify your resultsDirect link to heading(run-the-pipeline-and-verify-your-results-1)
1. Click **Run** and set the GitHub and Docker variables. \(You don't need to set the image variables.\)
If you forked the [dvpwa repository](https://github.com/williamwissemann/dvpwa) repo into your GitHub account and want to use that, set the fields like this:
  - `GITHUB_REPO` = **dvpwa**
  - `GITHUB_BRANCH`= **master**
  - `DOCKER_IMAGE_LABEL` = **dvpwa**
  - `DOCKER_IMAGE_TAG`= **master-scantest-DONOTUSE**
[Input sets](../../../../../../../../harness-platform/use-harness-platform/pipelines/input-sets.md) enable you to reuse a single pipeline for multiple scenarios. You can define each scenario in an input set and then select the relevant input setat runtime. To save these inputs, click **Save as New Input Set**.
2. Click **Run Pipeline** and wait for the execution to finish. You can then view your scan results, for both the repo and the image, in [**Vulnerabilities tab**](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md).

### Add the image push stepDirect link to heading(add-the-image-push-step)

Assuming that the Aqua Trivy scanner detected no critical vulnerabilities, you can now push your new image to Docker Hub.
1. Add a **Run** step after the Aqua Trivy scan/ingest step.
2. Configure the step as follows:
  1. Name = **push\_image**
  2. Command =
  3. Open **Optional Configuration** and set the following options:
   1. Container Registry — Select your Docker Hub connector.
   2. Image = **docker**

Add a `Run` step after the Bandit scan step and configure it as follows:
- `type:` [`Run`](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md)
- `name:` A name for the step.
- `identifier:` A unique step ID.
- `spec :`
 - `connectorRef : MY_DOCKERHUB_CONNECTOR`
 - `image : docker`
 - `shell : Sh`
 - `command : |-`

### YAML pipeline exampleDirect link to heading(yaml-pipeline-example)

Here's an example of the pipeline you created in this workflow. If you copy this example, replace the placeholder values with appropriate values for your project, organization, and connectors.

| [Previous Build/scan/push pipelines for container images](../../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/build-scan-push-workflows/build-scan-push-workflows.md) | [Next\(STO/CI licenses\) Create a build-scan-push pipeline](../../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/build-scan-push-workflows/build-scan-push-sto-ci.md) |

Last updated 1 month ago

Was this helpful?
```bash
- step:
  type: Run
  name: run-semgrep-scan
  identifier: Run_1
  spec:
   connectorRef: account.harnessImage
   image: returntocorp/semgrep
   shell: Sh
   command: |-
    # install git
    apk add git
    git --version

    # clone repo into shared folder, cd to local clone, check out branch
    cd /shared/scan_results
    git clone https://github.com/<+stage.variables.GITHUB_USERNAME>/<+stage.variables.GITHUB_REPO>
    cd /shared/scan_results/<+stage.variables.GITHUB_REPO>
    git checkout <+stage.variables.GITHUB_BRANCH>

    # run semgrep scan, save results to SARIF file
    semgrep --sarif --config auto -o /shared/scan_results/semgrep.sarif

    # cat /shared/scan_results/semgrep.sarif
   envVariables:
    SEMGREP_APP_TOKEN: <+secrets.getValue("semgrepkey")>
```
```
- step:
  type: Semgrep
  name: ingest_semgrep_data
  identifier: ingest_semgrep_data
  spec:
   mode: ingestion
   config: default
   target:
    name: <+stage.variables.GITHUB_REPO>
    type: repository
    variant: <+stage.variables.GITHUB_BRANCH>
   advanced:
    log:
     level: debug
    fail_on_severity: critical
   ingestion:
    file: /shared/scan_results/semgrep.sarif
```
```

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
