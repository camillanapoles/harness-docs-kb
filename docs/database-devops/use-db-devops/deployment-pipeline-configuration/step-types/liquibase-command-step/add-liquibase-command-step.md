---
title: "add-liquibase-command-step"
path: /database-devops/use-db-devops/deployment-pipeline-configuration/step-types/liquibase-command-step/add-liquibase-command-step.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
### Supported Liquibase commands in Harness Database DevOpsDirect link to heading(supported-liquibase-commands-in-harness-database-devops)

Harness executes Liquibase commands natively within the pipeline execution framework, applying governance, secret management, and auditing automatically.

#### Run Liquibase command for diff-logDirect link to heading(run-liquibase-command-for-diff-log)

Generates a structured log of differences between two database states. In Harness, this is commonly used for:
- Validating alignment before deployment
- Feeding results into policy checks or PR workflows

#### Run Liquibase command for generate-changelogDirect link to heading(run-liquibase-command-for-generate-changelog)

Creates a new changelog based on the current structure of a target database. Learn how to use for [Creating Changelogs](../../../../../database-devops/setup-db-devops/get-started-with-changelogs.md) Harness surfaces the generated changelog as an artifact, supporting workflows such as:
- Bootstrapping new schemas into version control
- Reconstructing a missing or outdated changelog
- Preparing a starting point before onboarding to DB DevOps

#### Run Liquibase command for release-locksDirect link to heading(run-liquibase-command-for-release-locks)

Releases any locks held by Liquibase on the database, useful in scenarios where a previous operation was interrupted or failed. Harness provides visibility into lock status and facilitates recovery workflows by:
- Allowing automated recovery in CI/CD pipelines using failure strategies.
- Enabling manual intervention with clear logging and audit trails.

**Use cases:**
- Resolving locks after failed deployments.
- Ensuring database availability for subsequent operations.

### Next stepsDirect link to heading(next-steps)
- Go to [Create a pipeline in Database DevOps](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/create-a-pipeline.md) to build a pipeline that uses the Liquibase Command step.
- Go to [Rollback for database schemas](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/rollback-for-database-schemas.md) to configure rollback strategies for Liquibase migrations.

| [Previous Executing SQL commands](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/liquibase-command-step/running-arbitrary-sql-commands.md) | [Next Flyway Command Step](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/flyway-command-step.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When you create a pipeline in Harness Database DevOps, the Liquibase command step can help play a role in managing database changes. This step allows users to apply schema modifications and execute SQL scripts seamlessly within the pipeline.

Here is how you can add the Liquibase command step to your pipeline:
1. In Harness, go to the **Database DevOps** module and select your **Project**.
2. Under the **Pipeline** tab, select the pipeline that you want to add the Liquibase command step to.
3. Within the pipeline configuration, select **Add Step**.
4. Select the **Liquibase Command Step**.
5. Configure the Liquibase Command Step by either selecting:
  1. **Command**: Specify the command you want to execute \(e.g.`diff-log`, `generate-changelog`\)
  2. **Schema Name**: Enter the name of the database schema that the command will affect.
  3. **Instance Name**: Specify the database instance where the command will be executed.
  4. **Tag**: This is an optional step but you can create a tag that indicates the version or state you want to apply or rollback changes to.
  5. **Checkout Path**: Optional. Enter the path where the repository is already cloned. When set, Harness skips cloning the repository for this step and runs the command against this path. Go to for details.
6. At the next step after these configurations, review the configuration to ensure it is set how you would like.
7. Select **Save the pipeline**.
8. Run the pipeline and monitor the execution.

**WHEN THE CLONE IS SKIPPED**

The Liquibase command step skips cloning the repository when **Checkout Path** is set or when **Exclude ChangeLog File** is selected.

To create a pipeline in Database DevOps, you can refer to the Harness documentation detailing how to [Create a pipeline](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/create-a-pipeline.md)