---
title: "targets-with-artifactory"
path: /database-devops/use-db-devops/deployment-pipeline-configuration/targets-with-artifactory.md
depth: 3
in_degree: 2
out_degree: 4
images_b64: 0
---
### ConclusionDirect link to heading(conclusion)

By utilizing the Artifactory connector and specifying the optional archive path field, users can effectively manage their database change logs in a more structured and reliable manner. This integration not only enhances the deployment process but also ensures that change logs are versioned and accessible.

By correctly configuring the "Path to Archive File \(Optional\)" and "Path to Schema File" fields, you can efficiently manage your database change logs stored in Artifactory. This approach provides version control, traceability, and centralized storage for your database schema changes.

For any further questions or assistance regarding the Artifactory connector or the archive path configuration, contact your DevOps team or consult the relevant documentation.

### Next stepsDirect link to heading(next-steps)
- Go to [Set up connectors](../../../database-devops/setup-db-devops/jdbc-connection-string/set-up-connectors.md) to configure the Artifactory connector for your project.
- Go to [Build a changelog](../../../database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/build-a-changelog.md) to structure your changelog files for use with the Artifactory connector.

| [Previous Use expressions with database instance tags](../../../database-devops/use-db-devops/deployment-pipeline-configuration/use-jexl-expressions.md) | [Next Schema Git Connector Expressions](../../../database-devops/use-db-devops/deployment-pipeline-configuration/schema-git-connector-expressions.md) |

Last updated 2 months ago

Was this helpful?
```
  my-changelog.zip
  ├── changelog/
  │  ├── v1.0/
  │  │  └── changelog.sql
  │  └── v1.1/
  │    └── changelog.sql
```
```
You would specify `changelog/v1.0/changelog.sql` as the archive path if you want to point to the change log for version 1.0.
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This document outlines the process for utilizing the Artifactory connector to download a zip file containing change logs and how to specify the optional archive path field to point to the root change log inside that zip file. This integration allows for a seamless transition from using a Git repository to an Artifactory instance for managing database change logs.

#### Key benefitsDirect link to heading(key-benefits)

Using the Artifactory connector provides the following advantages.
- Centralized storage of build artifacts.
- Version control and traceability of change logs.
- Reduced dependency on Git repositories for change log management.

#### Use the Artifactory connectorDirect link to heading(use-the-artifactory-connector)

To use the Artifactory connector effectively:
1. **Configure the Connector**: In your DB DevOps project settings, select the Artifactory connector and provide necessary authentication details.
2. **Specify the Archive Path**: In the "Path to Archive File \(Optional\)" field, enter the path to the archive in your Artifactory repository.
3. **Set the Schema File Path**: In the "Path to Schema File" field, enter the relative path to the changelog file within the archive.
4. **Save and Apply**: After entering the paths, save your configuration. When the pipeline runs, it will:
  1. Download the specified archive from Artifactory
  2. Extract the archive
  3. Locate the changelog file using the provided schema file path
  4. Execute the changes described in the changelog

#### Specify the archive pathDirect link to heading(specify-the-archive-path)

Follow these steps to configure the archive path in your pipeline.
1. **Locate the Archive Path Field**: In your pipeline configuration, find the field labeled "Archive Path" or "Optional Archive Path."
2. **Enter the Path**: Input the path to the root change log within the downloaded zip file. This path should be relative to the root of the zip file. For example, if your zip file structure is as follows:
3. **Validate the Configuration**: Ensure that the specified path is correct and that the change log exists at that location within the zip file. This validation step is crucial to avoid runtime errors during the pipeline execution.