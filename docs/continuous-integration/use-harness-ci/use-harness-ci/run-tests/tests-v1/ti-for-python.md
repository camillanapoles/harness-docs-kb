---
title: "ti-for-python"
path: /continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-for-python.md
depth: 5
in_degree: 1
out_degree: 21
images_b64: 1
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to enable Test Intelligence for Python codebases
- How to configure the Run Tests step for Python
- How to trigger test selection for subsequent pipeline runs

## Before you beginDirect link to heading(before-you-begin)
- **Python 3**: The step's container image must have Python 3 installed and accessible. Harness Cloud build infrastructure includes Python 3 by default.
- **Code location**: The code must be cloned into the default workspace directory, `/harness/`. Test Intelligence does not function correctly if the code is placed elsewhere.

### Enable TI for PythonDirect link to heading(enable-ti-for-python)
- To use TI for Python, the image for the step must have Python 3 installed and accessible. TI supports Virtual Environments for Python \(`venv`\).

TI supports `venv` through the `PYTEST_PLUGINS` environment variable. Ensure this variable is not overridden.
- Test Intelligence requires that the code is cloned into the default workspace directory, `/harness/`. If the code is placed elsewhere, Test Intelligence will not function correctly.

You can enable TI for Python in three steps:
1. or use our new [**Test**](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v2.md)
2.
3.

### Add the Run Tests stepDirect link to heading(add-the-run-tests-step)

Add the **Run Tests** step to the [Build stage](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md) in a [CI pipeline](../../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).

In the Run Tests step, you must select **Run only selected tests** \(`runOnlySelectedTests: true`\). Go to for each setting.

Go to for additional YAML examples

### Trigger test selectionDirect link to heading(trigger-test-selection)

After adding the **Run Tests** step, trigger test selection. **You need to run your pipeline twice to trigger test selection.**

Trigger test selection with a webhook trigger \(Recommended\)
1. If your pipeline does not already have one, [add a webhook trigger](../../../../../harness-platform/use-harness-platform/triggers/triggering-pipelines.md) that listens for **Pull Request** or **Push** events in your [codebase](../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).
2. Activate the trigger by opening a PR or pushing changes to your codebase, and then wait while the build runs. You can monitor the build's progress on the [Build details page](../../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md).
If you created a PR, merge the PR after the build runs.
3. To trigger test selection, activate the trigger again \(by opening a PR or pushing changes to your codebase\).
The first run with TI *does not* apply test selection, because Harness must establish a baseline for comparison in future runs. After establishing a baseline, each time this pipeline runs, Harness can select relevant tests to run based on the content of the code changes.
4. Wait while the build runs, and then [review the test results and test selection](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md). If you created a PR, merge the PR after the build runs.

Trigger test selection with a manual build
1. Open a PR or push changes to your pipeline's [codebase](../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md), and then run your pipeline.
If you opened a PR, select **Git Pull Request** for **Build Type**, and enter the PR number.
If you pushed changes, select **Git Branch** for **Build Type**, and then enter the branch name.
![][img-1]
2. Wait while the build runs. You can monitor the build's progress on the [Build details page](../../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md).
If you created a PR, merge the PR after the build runs.
3. To trigger test selection, open a new PR \(or push changes\) to your codebase, and then run your pipeline again.
The first run with TI *does not* apply test selection, because Harness must establish a baseline for comparison in future runs. After establishing a baseline, each time this pipeline runs, Harness can select relevant tests to run based on the content of the code changes.
4. Wait while the build runs, and then [review the test results and test selection](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md). If you created a PR, merge the PR after the build runs.

**WHY DO I HAVE TO RUN THE PIPELINE TWICE?**

The first time you run a pipeline after adding the Run Test step, Harness creates a baseline for test selection in future builds. Test selection *is not* applied to this run because Harness has no baseline against which to compare changes and select tests. You will start seeing test selection and time savings on the second run after adding the Run Tests step.

### Add test splittingDirect link to heading(add-test-splitting)

Once you start saving time with test selection, you can further optimize test times by [enabling parallelism \(test splitting\) for TI](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-test-splitting.md).

You can also configure TI to .

### Pipeline YAML examplesDirect link to heading(pipeline-yaml-examples)

This example shows a pipeline that uses Harness Cloud build infrastructure and runs tests on Python with pytest and Test Intelligence.

This example shows a pipeline that uses a Kubernetes cluster build infrastructure and runs tests on Python with pytest and Test Intelligence.

### Run tests step settingsDirect link to heading(run-tests-step-settings)

The following information explains how to configure most settings for the **Run Tests** step. You might not need all settings for all scenarios; some settings are optional, and some settings are only available for specific languages, build tools, or build infrastructures.

**Container Registry and Image**

The build environment must have the necessary binaries for the **Run Tests** step to execute your test commands. Depending on the stage's build infrastructure, **Run Tests** steps can use binaries that exist in the build environment, or use **Container Registry** and **Image** to pull an image, such as a public or private Docker image, that contains the required binaries. You can also install tools at runtime in , provided the build machine or image can execute the necessary commands, such as `curl` commands to download files.

The stage's build infrastructure determines whether these fields are required or optional:
- [Kubernetes cluster build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md): **Container Registry** and **Image** are always required.
- [Local runner build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md): **Run Tests** steps can use binaries available on the host machine. The **Container Registry** and **Image** are required if the machine does not have the binaries you need.
- [Self-managed AWS/GCP/Azure VM build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure.md): **Run Tests** steps can use binaries that you have made available on your build VMs. The **Container Registry** and **Image** are required if the VM does not have the necessary binaries. These fields are located under **Additional Configuration** for stages that use self-managed VM build infrastructure.
- [Harness Cloud build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md): **Run Tests** steps can use binaries available on Harness Cloud machines, as described in the . The **Container Registry** and **Image** are required if the machine does not have the binaries you need. These fields are located under **Additional Configuration** for stages that use Harness Cloud build infrastructure.

**What are the expected values for Container Registry and Image**

For **Container Registry** settings, provide a Harness container registry connector, such as a [Docker connector](../../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md), that connects to a container registry, such as Docker Hub, where the **Image** is located.

For **Image**, provide the FQN \(fully-qualified name\) or artifact name and tag of the Docker image to use when this step runs commands, for example `us-docker.pkg.dev/gar-prod-setup/harness-public/harness/cache:latest` or `maven:3.8-jdk-11`. If you do not include a tag, Harness uses the `latest` tag. Depending on the connector and feature flags set, **an FQN may be required**.

You can use any Docker image from any Docker registry, including Docker images from private registries. Different container registries require different name formats, for example:
- **Docker Registry:** Input the name of the artifact you want to deploy, such as `library/tomcat`. Wildcards are not supported. FQN is required for images in private container registries.
- **ECR:** Input the FQN of the artifact you want to deploy. Images in repos must reference a path, for example: `40000005317.dkr.ecr.us-east-1.amazonaws.com/todolist:0.2`.
- **GAR:** Input the FQN of the artifact you want to deploy. Images in repos must reference a path starting with the project ID that the artifact is in, for example: `us-docker.pkg.dev/gar-prod-setup/harness-public/harness/cache:latest`.

Configuring a Container Registry and Image settings.

**REMOVE FQN REQUIREMENT**

Customers who want to utilize non-FQN references for non public Docker-registry connectors will need to contact Harness Support to add the feature flags, `CI_REMOVE_FQN_DEPENDENCY_FOR_PRIVATE_REGISTRY_CONNECTOR_DOCKER` and `CI_REMOVE_FQN_DEPENDENCY`.

**Pulling images from JFrog Artifactory Docker registries**

If you need to pull images from a JFrog Artifactory Docker registry, create a Docker connector that connects to your JFrog instance. **Do not use the Harness Artifactory connector** - The Artifactory connector only supports JFrog non-Docker registries.

To create a Docker connector for a JFrog Docker registry:
1. Go to **Connectors** in your Harness project, organization, or account resources, and select **New Connector**.
2. Select **Docker Registry** under **Artifact Repositories**.
3. Enter a **Name** for the connector. The **Description** and **Tags** are optional.
4. For **Provider Type**, Select **Other**.
5. In **Docker Registry URL**, enter your JFrog URL, such as `https://mycompany.jfrog.io`.
6. In the **Authentication** settings, you must use **Username and Password** authentication.
  - **Username:** Enter your JFrog username.
  - **Password:** Select or create a [Harness text secret](../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) containing the password corresponding with the **Username**.
7. Complete any other settings and save the connector. Go to the [Docker connector settings reference](../../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) for all Docker Registry connector settings.

Once completed, use the FQN location of the image unless you have set the

**JFROG URLS**

The JFrog URL format depends on your Artifactory configuration, and whether your Artifactory instance is local, virtual, remote, or behind a proxy. To get your JFrog URL, you can select your repo in your JFrog instance, select **Set Me Up**, and get the repository URL from the server name in the `docker-login` command.



Go to the JFrog documentation on [Repository Management](https://docs.jfrog.com/artifactory/docs/repository-management) and [Configuring Docker Repositories](https://www.jfrog.com/confluence/display/RTF/Docker+Registry#DockerRegistry-ConfiguringDockerRepositories) for details.

**Language**

Select **Python**.

**Build Tool**

Select the build automation tool: [Pytest](https://docs.pytest.org/en/latest/) or [Unittest](https://docs.python.org/3/library/unittest.md).

**Build Arguments**

This setting is optional for Python. You can provide additional runtime arguments for tests, such as `--junitxml=out_report.xml`.

If you include **Build Arguments** for Python:
- You do not need to repeat the build tool, such as `pytest` or `unittest`; this is declared in **Build Tool**.
- You do not need to include coverage flags \(`--cov` or `coverage`\).
- Python 3 is required. If you use another command, such as `python`, to invoke Python 3, you must add an alias, such as `python3 = "python"`.
- The Python 3 binary is required. Python 3 is preinstalled on Harness Cloud runners. For other build infrastructures, the binary must be preinstalled on the build machine, available in the specified , or manually installed at runtime in .

**Test Report Paths**

This setting is optional for Python. You can use this setting if you want your test reports to be stored somewhere other than the default location or have a different name than the default report name.

You can specify one or more paths to files that store [test results in JUnit XML format](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md). [Glob](https://en.wikipedia.org/wiki/Glob_(programming)) is supported.

You can add multiple paths. If you specify multiple paths, make sure the files contain unique tests to avoid duplicates.

**Test Splitting \(parallelism\)**

Used to [enable test splitting \(parallelism\) for TI](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-test-splitting.md).

Stage-level parallelism is recommended for Python.

**Pre-Command, Post-Command, and Shell**
- **Pre-Command:** You can enter commands for setting up the environment before running the tests, such as:
- Python 3 is required to use TI for Python. You can use **Pre-Command** to install the Python 3 binary if it is not already installed on the build machine or available in the specified . Python 3 is preinstalled on Harness Cloud build infrastructure.
- If you use another command, such as `python`, to invoke Python 3, you must add an alias, such as `python3 = "python"`.
- You do not need to install coverage tools in **Pre-Command**. If you install a coverage tool, Harness uses the version you install instead of the included version.
- You can specify `PYTHONPATH` in the .
- **Post-Command:** You can enter commands used for cleaning up the environment after running the tests.
- **Shell:** If you supplied a script in **Pre-command** or **Post-command**, select the corresponding shell script type.

**Run Only Selected Tests**

This option must be selected \(`true`\) to enable Test Intelligence.

If this option is not selected \(`false`\), TI is disabled and all tests run on every build.

**Test Globs**

You can override the default test globs pattern. For example, if the default is `*_test.py` or `test_*.py`, you can override it with any other pattern, such as `.test.py`. Because test selection is at the file-level, the test globs pattern references file names. You can include directory structures, such as `microservice1/**/test_*.py`.

**Environment Variables**

You can inject environment variables into the step container and use them in the step's commands. You must input a **Name** and **Value** for each variable.

You can reference environment variables in the **Build Arguments**, **Pre-Command**, or **Post-Command** scripts by name, such as `$var_name`.

Variable values can be [fixed values, runtime inputs, or expressions](../../../../../harness-platform/use-harness-platform/variables-and-expressions/runtime-inputs.md). For example, if the value type is expression, you can input a value that references the value of some other setting in the stage or pipeline.



Using an expression for an environment variable's value.

**STAGE VARIABLES**

are inherently available to steps as environment variables.

**PYTHONPATH**

You can set [`PYTHONPATH`](https://docs.python.org/3/using/cmdline.md#envvar-PYTHONPATH) in the step's `envVariables`, if required. For example:

**Additional container settings**

Settings specific to containers are not applicable in a stages that use VM or Harness Cloud build infrastructure.

**Image Pull Policy**

If you specified a , you can specify an image pull policy:
- **Always:** The kubelet queries the container image registry to resolve the name to an image digest every time the kubelet launches a container. If the kubelet encounters an exact digest cached locally, it uses its cached image; otherwise, the kubelet downloads \(pulls\) the image with the resolved digest, and uses that image to launch the container.
- **If Not Present:** The image is pulled only if it is not already present locally.
- **Never:** The image is not pulled.

**Run as User**

If you specified a , you can specify the user ID to use for running processes in containerized steps.

For a Kubernetes cluster build infrastructure, the step uses this user ID to run all processes in the pod. Go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod) for details.

**Privileged**

For container-based build infrastructures, you can enable this option to run the container with escalated privileges. This is equivalent to running a container with the Docker `--privileged` flag.

**Set Container Resources**

These settings specify the maximum resources used by the container at runtime. These setting are only available for container-based build infrastructures, such as a Kubernetes cluster build infrastructure.
- **Limit Memory:** The maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number using the suffixes `G` or `M`. You can also use the power-of-two equivalents `Gi` and `Mi`. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed. For example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. Go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes) for details.

**Timeout**

The timeout limit for the step. Once the timeout is reached, the step fails and pipeline execution proceeds according to any [Step Failure Strategy settings](../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md) or [Step Skip Condition settings](../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md).

## TroubleshootingDirect link to heading(troubleshooting)

Does Test Intelligence split tests? Can I use parallelism with Test Intelligence?

Go to .

The Test Intelligence call graph is empty on the Tests tab

Go to .

If the Run Tests step fails, does the Post-Command script run?

Go to .

Does Test Intelligence support dynamic code?

Go to .

Errors occur when running TI on Python code

Go to .

Test Intelligence fails with error 'Unable to get changed files list'

Go to .

## Next stepsDirect link to heading(next-steps)
- Go to [Enable parallelism on a Run Tests step](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-test-splitting.md) to further reduce test times using test splitting.
- Go to [Test Intelligence overview](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) to learn about ignoring tests and other TI features.
- Go to [View test results](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) to review test selection and results.

| [Previous Use Run Tests step for Java, Kotlin, or Scala](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-for-java-kotlin-scala.md) | [Next Use the Run Tests step for Ruby](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-for-ruby.md) |

Last updated 19 hours ago

Was this helpful?
```bash
- step:
  type: RunTests
  name: Run Python Tests
  identifier: Run_Python_Tests
  spec:
   language: Python
   buildTool: Pytest ## Specify pytest or unittest.
   runOnlySelectedTests: true ## Must be 'true' to enable TI.
   preCommand: |- ## Optional
    python3 -m venv .venv
    . .venv/bin/activate

    python3 -m pip install -r requirements/test.txt
    python3 -m pip install -e .
```
```bash
pipeline:
 name: Test Intelligence Demo
 identifier: testintelligencedemo
 projectIdentifier: default
 orgIdentifier: default
 properties:
  ci:
   codebase:
    build: <+input>
    connectorRef: YOUR_CODEBASE_CONNECTOR_ID
 stages:
  - stage:
    type: CI
    identifier: Build_and_Test
    name: Build and Test
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: RunTests
         name: Run Python Tests
         identifier: Run_Python_Tests
         spec:
          language: Python
          buildTool: Pytest ## Specify pytest or unittest.
          runOnlySelectedTests: true ## Must be 'true' to enable TI.
          preCommand: |- ## Optional
           python3 -m venv .venv
           . .venv/bin/activate

           python3 -m pip install pytest
           python3 -m pip install -r requirements/dev.txt
           python3 -m pip install -e .
          envVariables:
           PYTHONPATH: /harness ## Exclude if not applicable.
     platform:
      arch: Amd64
      os: Linux
     runtime:
      spec: {}
      type: Cloud
```
```bash
pipeline:
 name: Test Intelligence Demo
 identifier: testintelligencedemo
 projectIdentifier: default
 orgIdentifier: default
 properties:
  ci:
   codebase:
    build: <+input>
    connectorRef: YOUR_CODEBASE_CONNECTOR_ID
 stages:
  - stage:
    type: CI
    identifier: Build_and_Test
    name: Build and Test
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: RunTests
         name: Run Python Tests
         identifier: Run_Python_Tests
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: python:latest ## Specify if required by your build infrastructure.
          language: Python
          buildTool: Pytest ## Specify pytest or unittest.
          runOnlySelectedTests: true ## Must be 'true' to enable TI.
          preCommand: |- ## Optional
           python3 -m venv .venv
           . .venv/bin/activate

           python3 -m pip install pytest
           python3 -m pip install -r requirements/dev.txt
           python3 -m pip install -e .
          envVariables:
           PYTHONPATH: /harness ## Exclude if not applicable.
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
       namespace: YOUR_KUBERNETES_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
```
```
reports:
 type: JUnit
 spec:
  paths:
   - out_report.xml*
```
```bash
python3 -m venv .venv
. .venv/bin/activate

```
       - step:
type: RunTests
name: Run Python Tests
identifier: Run_Python_Tests
spec:
language: Python
...
envVariables:
PYTHONPATH: /harness
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page contains instructions for using Test Intelligence \(v1\) with the **Run Tests** step.

While **Run Tests** step remains backwards compatible, Harness recommends using the newer [**Test**](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v2.md)step \(Test Intelligence v2\) for simplified user experience.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
