---
title: "upload-artifacts-to-jfrog"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md
depth: 6
in_degree: 10
out_degree: 11
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to add the Upload Artifacts to JFrog Artifactory step
- How to publish build metadata to JFrog Artifactory
- How to add local files as build dependencies
- How to post artifacts to the Artifacts tab

## Before you beginDirect link to heading(before-you-begin)
- **Harness account**: You need a Harness account with CI module access.
- **Artifactory connector**: You need a [Harness Artifactory connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/artifactory-connector-settings-reference.md) with read/write permission to your JFrog Artifactory instance.

### Add the Upload Artifacts stepDirect link to heading(add-the-upload-artifacts-step)

Add the **Upload Artifacts to JFrog Artifactory** step to your pipeline's [Build stage](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).

```
 - step:
   type: ArtifactoryUpload
   name: ArtifactoryUpload_1
   identifier: ArtifactoryUpload_1
   spec:
    connectorRef: YOUR_ARTIFACTORY_CONNECTOR_ID
    target: groupId/artifactId/version
    sourcePath: path/to/source
```
The **Upload Artifacts to JFrog Artifactory** step has the following settings. Depending on the build infrastructure, some settings might be unavailable or optional.

**Name, Description, Tags**
- **Name**: A name for the step. Harness automatically assigns an **ID** \([Entity Identifier](../../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **ID** until the step is saved, then it is locked.
- **Description** and **Tags**: Optional metadata.

**Artifactory Connector**

Select the [Harness Artifactory connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/artifactory-connector-settings-reference.md) to use for this upload. The JFrog Account associated with the connector must have read/write permission.

This step supports Artifactory connectors that use either anonymous or username and password authentication.

If the connector uses username and password authentication, the `PLUGIN_USERNAME` and `PLUGIN_PASSWORD` used by this step are derived from the selected Artifactory connector.

**Target, Source Path**

The **Target** is the target path in the JFrog Artifactory registry. This is a target repository name relative to the server URL in the connector. If `pom.xml` is not present, then the **Target** must be a full path to an artifacts folder, such as `groupId/artifactId/version`.

**Source Path** is a path, relative to the stage workspace, to the artifact file/folder that you want to upload. The root stage workspace directory is `/harness`.

If you want to upload a compressed file, you must use a [Run step](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to compress the artifact before uploading it.

**Additional container settings**

Settings specific to containers are not applicable when using the step in a stage with self-managed VM or Harness Cloud build infrastructure.

**Run as User**

Specify the user ID to use to run all processes in the pod if running in containers. For more information, go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod).

**Set container resources**

Set maximum resource limits for the resources used by the container at runtime:
- **Limit Memory:** The maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number using the suffixes `G` or `M`. You can also use the power-of-two equivalents `Gi` and `Mi`. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed; for example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. For more information, go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes).

**Upload as flat**

A boolean value that determines the file structure and hierarchy when uploading to Artifactory. By default, this value is `true`.

If set to:
- `true`: Artifacts or files are uploaded to the exact target path specified and their hierarchy in the source repository is ignored.
- `false`: Artifacts are uploaded to the target path in artifactory while maintaining the hierarchy of the source repository.

This setting is available only if the feature flag `CI_ENABLE_UPLOAD_AS_FLAT` is enabled. When enabled, you will see the Upload As Flat option under Optional Configuration in the step configuration UI. To enable the flag, contact [Harness Support](mailto:support@harness.io).

**Timeout**

Set the timeout limit for the step. Once the timeout limit is reached, the step fails and pipeline execution continues. To set skip conditions or failure handling for steps, go to:
- [Step Skip Condition settings](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md)
- [Step Failure Strategy settings](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md)

### JFrog CLI flagsDirect link to heading(jfrog-cli-flags)

You can use [stage variables](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to pass the following optional flags supported by the [JFrog CLI](https://docs.jfrog-applications.jfrog.io/jfrog-applications/jfrog-cli):
- `PLUGIN_BUILD_NAME`: Specify the name of the build associated with the uploaded artifacts in JFrog Artifactory. Use this flag to organize and track artifacts by their build name.
- `PLUGIN_BUILD_NUMBER`: Specify the build number associated with the uploaded artifacts in JFrog Artifactory. Use this flag to version and identify different builds of the same project or component.
- `JFROG_CLI_HOME_DIR`: to change the folder in which .jfrog will be created, to a path that is writable by the user running the container.

### Publish Build metadata to JFrog Artifactory ArtifactDirect link to heading(publish-build-metadata-to-jfrog-artifactory-artifact)

The built-in **Upload Artifacts to JFrog Artifactory** step uses the [Artifactory Drone plugin](https://github.com/harness/drone-artifactory). You can use the plugin directly in case there is some configuration or flags that are not supported natively in the built-in step.

To enable the publication of build information, you must set the `publish_build_info` to `true`. This feature requires both `build_name` and `build_number` to be specified, as they are essential for tracking and organizing builds in Artifactory. You can also set `targetProps` to pass additional custom properties.

For example:

### Add local files as build dependenciesDirect link to heading(add-local-files-as-build-dependencies)

To add dependencies from the local file system to the build info, you must add the `add-build-dependencies` flag. This feature requires `build_name`, `build_number`, and `dependency` to be specified.

Other options include:
- `exclusions`: Exclude files with the regex defined in this setting.
- `from_rt`: Boolean. If true, will add dependencies from Artifactory instead of the local file system.
- `spec_path`: Add a dependency from a specific file path.

Example:

### Post artifacts to the Artifacts tabDirect link to heading(post-artifacts-to-the-artifacts-tab)

When using the built-in steps for Artifacts, the artifacts are automatically posted to the Artifacts tab of a Build execution by Harness.

If you are publishing artifacts through Plugin or Run steps, you can use the [Artifact Metadata Publisher plugin](https://github.com/drone-plugins/artifact-metadata-publisher) to publish artifacts to the [Artifacts tab](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md). To do this, add a [Plugin step](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) after the **Upload Artifacts to JFrog Artifactory** step.

Configure the **Plugin** step settings as follows:
- **Name:** Enter a name.
- **Container Registry:** Select a Docker connector.
- **Image:** Enter `plugins/artifact-metadata-publisher`.
- **Settings:** Add the following two settings as key-value pairs.
 - `file_urls`: Provide a URL to the artifact that was uploaded in the **Upload Artifacts to JFrog Artifactory** step. If you uploaded multiple artifacts, you can provide a list of URLs.
 - `artifact_file`: Provide any `.txt` file name, such as `artifact.txt` or `url.txt`. This is a required setting that Harness uses to store the artifact URL and display it on the **Artifacts** tab. This value is not the name of your uploaded artifact, and it has no relationship to the artifact object itself.

Add a `Plugin` step that uses the `artifact-metadata-publisher` plugin.
- `connectorRef`: Use the built-in Docker connector \(`account.harness.Image`\) or specify your own Docker connector.
- `image`: Must be `plugins/artifact-metadata-publisher`.
- `file_urls`: Provide the URL to the artifact that was uploaded in the **Upload Artifacts to JFrog Artifactory** step. If you uploaded multiple artifacts, you can provide a list of URLs.
- `artifact_file`: Provide any `.txt` file name, such as `artifact.txt` or `url.txt`. This is a required setting that Harness uses to store the artifact URL and display it on the **Artifacts** tab. This value is not the name of your uploaded artifact, and it has no relationship to the artifact object itself.

### Build logs and artifact filesDirect link to heading(build-logs-and-artifact-files)

When you run the pipeline, you can observe the step logs on the [build details page](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md).

If the Upload Artifacts step succeeds, you can find the artifact in your JFrog repo.

If you used the Artifact Metadata Publisher, you can find a link to the artifact on the [Artifacts tab](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md).

On the **Artifacts** tab, select the step name to expand the list of artifact links associated with that step.

If your pipeline has multiple steps that upload artifacts, use the dropdown menu on the **Artifacts** tab to switch between lists of artifacts uploaded by different steps.

## TroubleshootingDirect link to heading(troubleshooting)

Certificate signed by unknown authority error when uploading

Go to .

mkdir permission denied when running as non-root

Go to .

Can I run the Upload Artifacts to JFrog Artifactory step with a non-root user?

Go to .

Can I send artifacts by email?

Go to .

How do I show content on the Artifacts tab?

Go to .

## Next stepsDirect link to heading(next-steps)
- Go to [Build and Push to JFrog Docker registries](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-jfrog.md) to push Docker images to a JFrog Docker registry.
- Go to [Artifacts tab](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md) to publish artifacts from Plugin or Run steps.

| [Previous Upload Artifacts to GCS](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-gcs-step-settings.md) | [Next Upload Artifacts to S3](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3.md) |

Last updated 5 days ago

Was this helpful?
```
    variables:
     - name: PLUGIN_BUILD_NAME
      type: String
      description: "Name of the build associated with the uploaded artifacts in JFrog"
      required: false
      value: <+pipeline.name> # You can use an expression or a fixed value.
```
```
    variables:
     - name: PLUGIN_BUILD_NUMBER
      type: String
      description: "Build number associated with the uploaded artifacts in JFrog"
      required: false
      value: <+pipeline.executionID> # You can use an expression or a fixed value.
```
```
    variables:
     - name: JFROG_CLI_HOME_DIR
      type: String
      description: "Change the path of where the JFrog is to a writable directory"
      required: false
      value: /harness/temp # the path to the directory that is writable.
```
```
- step:
  type: Plugin
  name: plugin
  identifier: plugin
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: plugins/artifactory
   settings:
    access_token: YOUR_JFROG_TOKEN
    url: YOUR_JFROG_ARTIFACTORY_URL
    source: /path/to/source
    target: /path/to/target
    build_name: <+pipeline.identifier> # You can use an expression or a fixed value.
    build_number: <+pipeline.sequenceId> # You can use an expression or a fixed value.
    publish_build_info: true
    targetProps: key1=123;projectName=ExampleApp # Optional metadata/properties
```
```
- step:
  type: Plugin
  name: AddBuildDependencyStep
  identifier: AddBuildDependencyStep
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: plugins/artifactory
   settings:
    command: add-build-dependencies
    access_token: YOUR_JFROG_TOKEN
    url: YOUR_JFROG_ARTIFACTORY_URL
    module: test_module
    build_name: <+pipeline.identifier> # You can use an expression or a fixed value.
    build_number: <+pipeline.sequenceId> # You can use an expression or a fixed value.
    dependency: /harness/add_deps/**/*.jar
    exclusions: /harness/add_deps/exclude_test/**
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
           file_urls: https://complete/url/to/artifact/on/jfrog
           artifact_file: artifact.txt
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the **Upload Artifacts to JFrog Artifactory** step in your CI pipelines to to [JFrog Artifactory](https://www.jfrog.com/confluence/display/JFROG/JFrog+Artifactory) *non-Docker* registries. To learn how to push Docker images to JFrog *Docker* registry, go to [Build and Push to JFrog Docker registries](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-jfrog.md).