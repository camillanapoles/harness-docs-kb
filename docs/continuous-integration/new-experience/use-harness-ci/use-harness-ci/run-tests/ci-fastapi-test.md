---
title: "ci-fastapi-test"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ci-fastapi-test.md
depth: 5
in_degree: 2
out_degree: 14
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to fork a sample FastAPI repository and connect it to Harness CI
- How to build a CI pipeline that installs dependencies and runs pytest tests
- How to configure a Git event trigger to run tests automatically on push
- How to view test results on the Tests tab

## Before you beginDirect link to heading(before-you-begin)
- **Harness account**: An active Harness account with access to the CI module.
- **GitHub account**: A GitHub account to fork the [fastapi-harness-sample](https://github.com/harness-community/fastapi-harness-sample) repository.
- **Knowledge**: Familiarity with Python, FastAPI, Git, and GitHub.

### Prepare the codebaseDirect link to heading(prepare-the-codebase)
1. Fork the [fastapi-harness-sample repository](https://github.com/harness-community/fastapi-harness-sample) into your GitHub account.
The sample repo has a basic FastAPI project and unit tests. Notable files include:
  - `fastapi-todo-tests/requirements.txt`: Contains a list of project dependencies.
  - `fastapi-todo-tests/app/main.py`: The sample FastAPI project builds a "To Do" list. It has three API endpoints, one that creates tasks, one that deletes tasks, and one that gets the task list.
  - `fastapi-todo-tests/test_main.py`: Defines three test cases.
2. In Harness, or select an existing project, and then select the CI module.
3. Create a [GitHub connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/git-hub-connector-settings-reference.md) that can access your fork of the sample repo. GitHub connectors can connect to one repo or all repos in an account.

Optional exercise: Local set up

Optionally, you can build the project and test it locally before running tests in a Harness CI pipeline.
1. Make sure you have [Python/Python3](https://www.python.org/downloads/) and [Uvicorn](https://www.uvicorn.org/) installed on your local machine.
2. Clone the FastAPI sample repo to your local machine.
The sample repo should have the following structure:
3. Create a virtual environment named `test-env`.
  - Linux or macOS: `python3 -m venv test-env`
  - Windows: `python -m venv test-env`
4. Activate the virtual environment.
  - Linux or macOS: `source test-env/bin/activate`
  - Windows: `.\test-env\Scripts\activate`
5. Install dependencies.
6. Run tests defined in `test_main.py`.
7. Start the development server.
8. Navigate to `localhost:8000/docs` on your browser to access the local server test environment.

### Prepare the pipelineDirect link to heading(prepare-the-pipeline)
1. Create a [Harness CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).
2. Add a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md), and select the GitHub connector you created in .
3. You can use any [build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure.md). To follow along with this tutorial,use either Harness Cloud build infrastructure or a Kubernetes cluster build infrastructure.

### Install dependenciesDirect link to heading(install-dependencies)

Add a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to install dependencies for the FastAPI project.

### Run testsDirect link to heading(run-tests)

Add a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) that runs unit tests and outputs the results in JUnit XML format.

This tutorial runs basic unit tests, but you can run all types of tests \(such as integration tests, mutation tests, and so on\) in Harness CI. For more information, go to [Run tests in CI pipelines](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md).

To [view test reports in Harness](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md), test results must be in JUnit XML format, and the `reports` specification must be included in the step settings.

### Pipeline YAML examplesDirect link to heading(pipeline-yaml-examples)

Here are YAML examples of the pipeline created in this tutorial. One example uses Harness Cloud build infrastructure and the other uses a Kubernetes cluster build infrastructure. for this tutorial.

These pipelines include a Build stage with two Run steps. One step installs dependencies defined in `requirements.txt` and the other runs unit tests.

Pipeline with Harness Cloud build infrastructure

This example uses [Harness Cloud build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md).

Pipeline with Kubernetes cluster build infrastructure

This example uses a [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md).

### Add the triggerDirect link to heading(add-the-trigger)

You can run this pipeline manually, or you can add a trigger to automatically run these tests whenever the codebase changes. To do this, add a Git event trigger that listens for an event on a specific branch of your FastAPI repo fork.

For this tutorial, you will create a trigger that listens for pushes to the `main` branch.
1. In Harness, in the same pipeline, select **Triggers** in the Pipeline Studio header, and then select **Add New Trigger**.
2. Select **GitHub** under **Webhook**.
3. Enter a **Name**.
4. For **Connector**, select your GitHub connector, and enter the FastAPI repo name if necessary.
5. For **Event**, select **Push**.
6. Select **Continue**
7. On the **Conditions** tab, configure a **Branch Name** condition. Set the **Operator** to **Equals**, and set the **Matches Value** to `main`. The entire condition should read like `Branch Name = main`.
8. Select **Continue**, and select **Create Trigger**.

GitHub webhooks are usually automatically created in the target repo. If automatic registration fails, you must manually copy the webhook URL and add it to your repo webhooks.

### Test the triggerDirect link to heading(test-the-trigger)

To test the Git event trigger and run the pipeline, go to your FastAPI repo fork, make a change, and commit and push it to `main`. For this tutorial, you could commit directly to `main`, but in a real world development situation, you would want to create and merge a PR.

Upon pushing to `main` \(either directly or by merging a PR\), the trigger should start your pipeline within a few moments. While the build runs, you can view the logs and monitor build activity on the [Build details page](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md).

After the pytest step runs, you can find logs indicating that the `output-test.xml` file was generated, and you can [view the test results](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) on the Tests tab.

### Trigger YAML exampleDirect link to heading(trigger-yaml-example)

You can write triggers in a YAML editor, just as you can for pipelines. However, trigger YAML is stored separately from pipeline YAML. Here's a YAML example of this tutorial's trigger:

## TroubleshootingDirect link to heading(troubleshooting)

Pipeline not triggering on push

Go to [Triggers not firing](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) in the CI Knowledge Base for tips on diagnosing webhook and trigger issues.

Test reports missing from Tests tab

Go to in the CI Knowledge Base.

## Next stepsDirect link to heading(next-steps)
- Go to [Run tests in CI pipelines](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md) to learn about all test options in Harness CI.
- Go to [Format test reports](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) to learn about supported report formats.
- Go to [Test Intelligence overview](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) to run only relevant tests automatically.

| [Previous Split tests in Run steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) | [Next Flaky Tests \(Test Analysis Plugin\)](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/flaky-tests.md) |

Last updated 6 days ago

Was this helpful?
```
├── .harness
│  ├── Pipeline.yaml
├── app
│  ├── main.py
│  ├── schemas.py
│  ├── util.py
│  ├── __init__.py
├── LICENSE
├── README.md
├── requirements.txt
└── test_main.py
```
```bash
cd <project root>
pip install -r requirements.txt
```
```
pytest
```
```bash
uvicorn app.main:app --reload
```
```bash
- step:
  type: Run
  name: Install Dependencies
  identifier: Install_Dependencies
  spec:
   shell: Sh
   command: |-
    sudo apt-get update && sudo apt-get install -y python3-dev && sudo apt-get install default-libmysqlclient-dev
    pip install --cache-dir .pip_cache -r requirements.txt
   envVariables:
    PIP_CACHE_DIR: /root/.cache
```
```bash
- step:
  type: Run
  name: Install Dependencies
  identifier: Install_Dependencies
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: python:latest
   shell: Sh
   command: |-
    sudo apt-get update && sudo apt-get install -y python3-dev && sudo apt-get install default-libmysqlclient-dev
    pip install --cache-dir .pip_cache -r requirements.txt
```
```bash
- step:
  type: Run
  name: Pytest
  identifier: Pytest
  spec:
   shell: Sh
   command: |-
    pytest test_main.py --junit-xml=output-test.xml
   reports:
    type: JUnit
    spec:
     paths:
      - output-test.xml
```
```bash
- step:
  type: Run
  name: Pytest
  identifier: Pytest
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: python:latest
   shell: Sh
   command: |-
    pytest test_main.py --junit-xml=output-test.xml
   reports:
    type: JUnit
    spec:
     paths:
      - output-test.xml
```
```bash
pipeline:
 name: YOUR_PIPELINE_NAME
 identifier: YOUR_PIPELINE_ID
 projectIdentifier: YOUR_HARNESS_PROJECT_ID
 orgIdentifier: default
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_GITHUB_CONNECTOR_ID
    repoName: fastapi-harness-sample
    build: <+input>
 stages:
  - stage:
    name: test
    identifier: test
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
         type: Run
         name: Install Dependencies
         identifier: Install_Dependencies
         spec:
          shell: Sh
          command: |-
           sudo apt-get update && sudo apt-get install -y python3-dev && sudo apt-get install default-libmysqlclient-dev
           pip install --cache-dir .pip_cache -r requirements.txt
          envVariables:
           PIP_CACHE_DIR: /root/.cache
       - step:
         type: Run
         name: Pytest
         identifier: Pytest
         spec:
          shell: Sh
          command: |
           pytest test_main.py --junit-xml=output-test.xml
          reports:
           type: JUnit
           spec:
            paths:
             - output-test.xml
```
```bash
pipeline:
 name: YOUR_PIPELINE_NAME
 identifier: YOUR_PIPELINE_ID
 projectIdentifier: YOUR_HARNESS_PROJECT_ID
 orgIdentifier: default
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_GITHUB_CONNECTOR_ID
    repoName: fastapi-harness-sample
    build: <+input>
 stages:
  - stage:
    name: test
    identifier: test
    type: CI
    spec:
     cloneCodebase: true
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
       namespace: YOUR_KUBERNETES_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
     execution:
      steps:
       - step:
         type: Run
         name: Install Dependencies
         identifier: Install_Dependencies
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: python:latest
          shell: Sh
          command: |-
           sudo apt-get update && sudo apt-get install -y python3-dev && sudo apt-get install default-libmysqlclient-dev
           pip install --cache-dir .pip_cache -r requirements.txt
       - step:
         type: Run
         name: Pytest
         identifier: Pytest
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: python:latest
          shell: Sh
          command: |
           pytest test_main.py --junit-xml=output-test.xml
          reports:
           type: JUnit
           spec:
            paths:
             - output-test.xml
```
```
trigger:
 name: fastapi trigger
 identifier: fastapi_trigger
 enabled: true
 encryptedWebhookSecretIdentifier: ""
 description: ""
 tags: {}
 orgIdentifier: default
 stagesToExecute: []
 projectIdentifier: YOUR_HARNESS_PROJECT_ID
 pipelineIdentifier: YOUR_PIPELINE_ID
 source:
  type: Webhook
  spec:
   type: Github
   spec:
    type: Push
    spec:
     connectorRef: YOUR_GITHUB_CONNECTOR_ID
     autoAbortPreviousExecutions: false
     payloadConditions:
      - key: targetBranch
       operator: Equals
       value: main
     headerConditions: []
     repoName: fastapi-harness-sample
     actions: []
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[FastAPI](https://fastapi.tiangolo.com/) is a modern and highly performant web framework that you can use to build APIs in Python 3.7\+ using standard Python type hints. In this tutorial, you will use Harness CI to automatically run tests on your FastAPI project when changes are pushed to a specific branch of your code repository.