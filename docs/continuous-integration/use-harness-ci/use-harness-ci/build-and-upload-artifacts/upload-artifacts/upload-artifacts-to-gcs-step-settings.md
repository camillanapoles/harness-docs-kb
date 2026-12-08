---
title: "upload-artifacts-to-gcs-step-settings"
path: /continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-gcs-step-settings.md
depth: 5
in_degree: 1
out_degree: 19
images_b64: 1
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to upload artifacts to Google Cloud Storage using the Upload Artifacts to GCS step
- How to configure the step settings
- How to view artifacts on the Artifacts tab
- How to download artifacts from GCS

## Before you beginDirect link to heading(before-you-begin)
- **GCS access**: You need access to a GCS instance.
- **CI pipeline**: You need a [CI pipeline](../../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- **Artifact generation**: Your pipeline needs steps that generate artifacts to upload, such as by running tests or building code.
- **GCP connector**: You need a GCP connector configured for access to your GCS bucket.

You can use the **Upload Artifacts to GCS** step in your CI pipelines to upload artifacts to Google Cloud Storage \(GCS\). Go to the Google Cloud documentation on [Uploads and downloads](https://cloud.google.com/storage/docs/uploads-downloads) for GCS.

You need:
- Access to a GCS instance.
- A [CI pipeline](../../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- Steps in your pipeline that generate artifacts to upload, such as by running tests or building code. The steps you use depend on what artifacts you ultimately want to upload.
- A .

You can also [upload artifacts to S3](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3.md), [upload artifacts to JFrog](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md), and [upload artifacts to Sonatype Nexus](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-sonatype-nexus.md).

### Add an upload artifacts to GCS stepDirect link to heading(add-an-upload-artifacts-to-gcs-step)

In your pipeline's **Build** stage, add an **Upload Artifacts to GCS** step and configure the accordingly.

Here is a YAML example of a minimum **Upload Artifacts to GCS** step.

### Upload Artifacts to GCS step settingsDirect link to heading(upload-artifacts-to-gcs-step-settings)

The **Upload Artifacts to GCS** step has the following settings. Depending on the stage's build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using a VM or Harness Cloud build infrastructure.

**Name**

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier](../../../../../harness-platform/use-harness-platform/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id**.

**GCP Connector**

The Harness connector for the GCP account where you want to upload the artifact. Go to [Google Cloud Platform \(GCP\) connector settings reference](../../../../../harness-platform/use-harness-platform/connectors/cloud-providers/connect-to-google-cloud-platform-gcp/gcs-connector-settings-reference.md) for details. This step supports GCP connectors that use access key authentication. It does not support GCP connectors that inherit delegate credentials.

**Bucket**

The GCS destination bucket name.

**Source Path**

Path to the file or directory that you want to upload.

You can also use glob patterns in the **Source Path** to match multiple files or file types. For example:

If you want to upload a compressed file, you must use a [Run step](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to compress the artifact before uploading it.

**Target**

Provide a path, relative to the **Bucket**, where you want to store the artifact. Do not include the bucket name; you specified this in **Bucket**.

If you do not specify a **Target**, Harness uploads the artifact to the bucket's main directory.

**Run as User**

Specify the user ID to use to run all processes in the pod, if running in containers. Go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod) for details.

**Set container resources**

Set maximum resource limits for the resources used by the container at runtime:
- **Limit Memory:** The maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number using the suffixes `G` or `M`. You can also use the power-of-two equivalents `Gi` and `Mi`. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed; for example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. Go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes) for details.

**Timeout**

Set the timeout limit for the step. Once the timeout limit is reached, the step fails and pipeline execution continues. To set skip conditions or failure handling for steps, go to:
- [Step Skip Condition settings](../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Step Failure Strategy settings](../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)

### View artifacts on the artifacts tabDirect link to heading(view-artifacts-on-the-artifacts-tab)

You can use the [Artifact Metadata Publisher plugin](https://github.com/drone-plugins/artifact-metadata-publisher) to publish artifacts to the [Artifacts tab](../../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md). To do this, add a [Plugin step](../../../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) after the **Upload Artifacts to GCS** step.

Configure the **Plugin** step settings as follows:
- **Name:** Enter a name.
- **Container Registry:** Select a Docker connector.
- **Image:** Enter `plugins/artifact-metadata-publisher`.
- **Settings:** Add the following two settings as key-value pairs.
 - `file_urls`: Provide a GCS URL that uses the **Bucket**, **Target**, and artifact name specified in the **Upload Artifacts to GCS** step, such as `https://storage.googleapis.com/GCS_BUCKET_NAME/TARGET_PATH/ARTIFACT_NAME_WITH_EXTENSION`. If you uploaded multiple artifacts, you can provide a list of URLs.
 - `artifact_file`: Provide any `.txt` file name, such as `artifact.txt` or `url.txt`. This is a required setting that Harness uses to store the artifact URL and display it on the **Artifacts** tab. This value is not the name of your uploaded artifact, and it has no relationship to the artifact object itself.

Add a `Plugin` step that uses the `artifact-metadata-publisher` plugin.
- `connectorRef`: Use the built-in Docker connector \(`account.harness.Image`\) or specify your own Docker connector.
- `image`: Must be `plugins/artifact-metadata-publisher`.
- `file_urls`: Provide a GCS URL that uses the `bucket`, `target`, and artifact name specified in the **Upload Artifacts to GCS** step, such as `https://storage.googleapis.com/GCS_BUCKET_NAME/TARGET_PATH/ARTIFACT_NAME_WITH_EXTENSION`. If you uploaded multiple artifacts, you can provide a list of URLs.
- `artifact_file`: Provide any `.txt` file name, such as `artifact.txt` or `url.txt`. This is a required setting that Harness uses to store the artifact URL and display it on the **Artifacts** tab. This value is not the name of your uploaded artifact, and it has no relationship to the artifact object itself.

### Build logs and artifact filesDirect link to heading(build-logs-and-artifact-files)

When you run the pipeline, you can observe the step logs on the [build details page](../../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md). If the Upload Artifacts step succeeds, you can find the artifact on GCS. If you used the Artifact Metadata Publisher plugin, you can find the artifact URL on the [Artifacts tab](../../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md).

On the **Artifacts** tab, select the step name to expand the list of artifact links associated with that step.

If your pipeline has multiple steps that upload artifacts, use the dropdown menu on the **Artifacts** tab to switch between lists of artifacts uploaded by different steps.

![][img-1]

### Pipeline YAML examplesDirect link to heading(pipeline-yaml-examples)

This example pipeline uses [Harness Cloud build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md). It produces test reports, uploads the reports to GCS, and uses the Artifact Metadata Publisher to publish the artifact URL on the **Artifacts** tab.

This example pipeline uses a [Kubernetes cluster build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md). It produces test reports, uploads the reports to GCS, and uses the Artifact Metadata Publisher to publish the artifact URL on the **Artifacts** tab.

### Download artifacts from GCSDirect link to heading(download-artifacts-from-gcs)

The **Upload Artifacts to GCS** step uses the [GCS Drone plugin](https://github.com/drone-plugins/drone-gcs). While the plugin’s default behavior is to upload files from the local harness build node to a specified GCS bucket, we can reverse this behavior for download purposes when needed.

### Modes of the GCS Drone pluginDirect link to heading(modes-of-the-gcs-drone-plugin)

**Default Operation \(Upload Mode\)**

By default \(i.e. when `download` is `false`\), the Drone-gcs plugin uploads files. In this mode, it treats:
- `Source`: The local file system on the harness build node.
- `Target`: The destination GCS bucket \(extracted from the `Target` configuration\).

**Download Mode**

When the `Download` flag is set to `true`, the plugin reverses its behavior:
- `Source`: Now points to the GCS bucket \(extracted from the `Source` configuration\).
- `Target`: The local file system where files will be downloaded, as defined by the `Target` configuration.

### Download optionsDirect link to heading(download-options)

You can download artifacts from GCS by:
### Use the OOTB stepDirect link to heading(use-the-ootb-step)

The OOTB **Upload Artifacts to GCS** step in CI is designed to perform upload operations by default. However, since the Drone plugins/gcs plugin supports downloads when the `PLUGIN_DOWNLOAD` variable is set to true, you can simply pass this stage variable to switch the operation mode.

**Configuration Steps**
1. Create a [GCP Connector](../../../../../harness-platform/use-harness-platform/connectors/cloud-providers/connect-to-google-cloud-platform-gcp.md).

This works with an OIDC enabled connector as well. Go to [Configure GCP with OIDC](../../../../../continuous-integration/use-harness-ci/secure-harness-ci/configure-oidc-gcp-wif-ci-hosted.md) for details.
1. Add a pipeline stage variable named `PLUGIN_DOWNLOAD` and set it `true`.
2. Configure the pipeline. Add the **Upload Artifacts to GCS** step and select the GCP connector you created.

Example yaml:

### Use a plugin stepDirect link to heading(use-a-plugin-step)

The complete [Plugin step settings](../../../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) can be configured as follows:

Keys

Type

Description

Value example

`connectorRef`

String

Select a [Docker connector](../../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md).

`YOUR_IMAGE_REGISTRY_CONNECTOR`

`image`

Enter `plugins/gcs`.

`plugins/gcs`

`token`

Reference to a [Harness text secret](../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) containing a GCP service account token to connect and authenticate to GCS.

`<+secrets.getValue("gcpserviceaccounttoken")>`

`source`

The directory or glob pattern to upload/download from your GCS bucket, specified as `BUCKET_NAME/DIRECTORY` or a glob.

`my_cool_bucket/artifacts`

Path to the location where you want to store the downloaded artifacts, relative to the build workspace.

`artifacts` \(downloads to `/harness/artifacts`\)

`ignore`

Glob pattern of files to exclude from the upload/download.

`"*.tmp"`

`download`

Boolean

Must be `true` to enable downloading. If omitted or `false`, the plugin attempts to upload artifacts instead.

`"true"`

The `source` and `ignore` fields support glob patterns. For example:

For example:

**Use a plugin step with OIDC**

To enable OIDC authentication and perform download operations, you need to enable the following feature flag:
- `CI_ENABLE_OUTPUT_SECRETS`

Contact [Harness Support](mailto:support@harness.io) to enable this feature flag.

Then, create two plugin steps in your pipeline:
1. Token Generation Step: This step uses the `plugins/gcp-oidc` image to generate an OIDC token and export it as output variable.
2. Download Operation Step: This step uses the `plugins/gcs` image to perform the download, consuming the token generated in the previous step.

Below is an example configuration:

**Plugin Step 1: Generate the OIDC token**

**Plugin Step 2: Execute the Download Operation**

## TroubleshootingDirect link to heading(troubleshooting)

Can I send artifacts by email?

Go to .

How do I show content on the Artifacts tab?

Go to .

## Next stepsDirect link to heading(next-steps)
- Go to [Upload artifacts to Amazon S3](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3.md) to upload artifacts to Amazon S3.
- Go to [Upload artifacts to JFrog](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md) to upload artifacts to JFrog Artifactory.

| [Previous Upload/download artifacts](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts.md) | [Next Upload Artifacts to JFrog](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md) |

Last updated 1 month ago

Was this helpful?
```
- step:
  type: GCSUpload
  name: upload report
  identifier: upload_report
  spec:
   connectorRef: YOUR_GCP_CONNECTOR_ID
   bucket: YOUR_GCS_BUCKET
   sourcePath: path/to/source
   target: path/to/upload/location
```
```
sourcePath: dist/*.zip    # Upload all ZIP files in the dist directory
ignore: "*.tmp"       # Exclude temporary files
```
```
- step:
  type: Plugin
  name: publish artifact metadata
  identifier: publish_artifact_metadata
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: plugins/artifact-metadata-publisher
   settings:
    file_urls: https://storage.googleapis.com/GCS_BUCKET_NAME/TARGET_PATH/ARTIFACT_NAME_WITH_EXTENSION
    artifact_file: artifact.txt
```
```bash
pipeline:
 name: default
 identifier: default
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODEBASE_CONNECTOR_ID
    repoName: YOUR_CODE_REPO_NAME
    build: <+input>
 stages:
  - stage:
    name: test and upload artifact
    identifier: test_and_upload_artifact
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
       - step: ## Generate test reports.
         type: Test
         name: runTestsWithIntelligence
         identifier: runTestsWithIntelligence
         spec:
          connectorRef: account.GCR
          image: maven:3-openjdk-8
          command: mvn test -Dmaven.test.failure.ignore=true -DfailIfNoTests=false
          shell: Sh
          intelligenceMode: true
          reports:
           - "target/surefire-reports/*.xml"
       - step: ## Upload reports to GCS.
         type: GCSUpload
         name: upload report
         identifier: upload_report
         spec:
          connectorRef: YOUR_GCP_CONNECTOR_ID
          bucket: YOUR_GCS_BUCKET
          sourcePath: dist/*.zip # Supports glob patterns
          target: <+pipeline.sequenceId>
       - step: ## Show artifact URL on the Artifacts tab.
         type: Plugin
         name: publish artifact metadata
         identifier: publish_artifact_metadata
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: plugins/artifact-metadata-publisher
          settings:
           file_urls: https://storage.googleapis.com/YOUR_GCS_BUCKET/<+pipeline.sequenceId>/surefure-reports/
           artifact_file: artifact.txt
```
```bash
pipeline:
 name: allure-report-upload
 identifier: allurereportupload
 projectIdentifier: YOUR_HARNESS_PROJECT_ID
 orgIdentifier: default
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODEBASE_CONNECTOR_ID
    repoName: YOUR_CODE_REPO_NAME
    build: <+input>
 stages:
  - stage:
    name: build
    identifier: build
    description: ""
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
       - step: ## Generate test reports.
         type: Test
         name: runTestsWithIntelligence
         identifier: runTestsWithIntelligence
         spec:
          connectorRef: account.GCR
          image: maven:3-openjdk-8
          command: mvn test -Dmaven.test.failure.ignore=true -DfailIfNoTests=false
          shell: Sh
          intelligenceMode: true
          reports:
           - "target/surefire-reports/*.xml"
       - step: ## Upload reports to GCS.
         type: GCSUpload
         name: upload report
         identifier: upload_report
         spec:
          connectorRef: YOUR_GCP_CONNECTOR_ID
          bucket: YOUR_GCS_BUCKET
          sourcePath: dist/*.zip # Supports glob patterns
          target: <+pipeline.sequenceId>
       - step: ## Show artifact URL on the Artifacts tab.
         type: Plugin
         name: publish artifact metadata
         identifier: publish_artifact_metadata
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: plugins/artifact-metadata-publisher
          settings:
           file_urls: https://storage.googleapis.com/YOUR_GCS_BUCKET/<+pipeline.sequenceId>/surefire-reports/
           artifact_file: artifact.txt
```
```
- stage:
  spec:
   execution:
    steps:
     - step:
       type: GCSUpload
       name: GCSUpload_1
       identifier: GCSUpload_1
       spec:
        connectorRef: gcp-oidc-connector
        bucket: bucketName
        sourcePath: YOUR_BUCKET_NAME/DIRECTORY
        target: path/to/download/destination
   variables:
    - name: PLUGIN_DOWNLOAD
     type: String
     description: ""
     required: false
     value: "true"
```
```
source: dist/*.zip    # Upload all ZIP files in dist directory
target: my-bucket/builds
ignore: "*.tmp"     # Exclude temporary files
```
```
- step:
  type: Plugin
  name: download
  identifier: download
  spec:
   connectorRef: YOUR_DOCKER_CONNECTOR
   image: plugins/gcs
   settings:
    token: <+secrets.getValue("gcpserviceaccounttoken")>
    source: YOUR_BUCKET_NAME/DIRECTORY
    target: path/to/download/destination
    download: "true"
```
```perl
- step:
  type: Plugin
  name: generate-token
  identifier: generate-token
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: plugins/gcp-oidc
   settings:
    project_id: 12345678
    pool_id: 12345678
    service_account_email_id: some-email@email.com
    provider_id: service-account1
    duration: 7200
```
```
- step:
  type: Plugin
  name: download
  identifier: download
  spec:
   connectorRef: YOUR_DOCKER_CONNECTOR
   image: plugins/gcs
   settings:
    token: <+steps.generate-token.output.outputVariables.GCLOUD_ACCESS_TOKEN>
    source: YOUR_BUCKET_NAME/DIRECTORY
    target: path/to/download/destination
    download: "true"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
