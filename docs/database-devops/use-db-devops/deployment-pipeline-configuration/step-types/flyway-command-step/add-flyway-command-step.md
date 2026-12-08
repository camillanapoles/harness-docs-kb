---
title: "add-flyway-command-step"
path: /database-devops/use-db-devops/deployment-pipeline-configuration/step-types/flyway-command-step/add-flyway-command-step.md
depth: 5
in_degree: 2
out_degree: 5
images_b64: 0
---
### Supported Flyway commands in Harness Database DevOpsDirect link to heading(supported-flyway-commands-in-harness-database-devops)

Within the Flyway Command step, you can select and run any of the following Flyway operations. Harness handles the execution lifecycle, governance, logging, and enforcement, eliminating the operational overhead typically associated with manual Flyway CLI invocations.

#### Run Flyway command for migrate-sqlDirect link to heading(run-flyway-command-for-migrate-sql)

Generates the SQL that Flyway would apply during a migration, without executing it. Harness provides the generated SQL in pipeline logs and artifacts, enabling teams to perform governance checks, peer reviews, or automated policy evaluations before any change touches the database.

**Use cases:**
- Previewing changes for audit and compliance
- Validating migration correctness during PR workflows
- Integrating with policy engines to block unsafe migrations

#### Run Flyway command for undo-sqlDirect link to heading(run-flyway-command-for-undo-sql)

Generates the SQL required to reverse the most recently applied migration, without performing the rollback. Harness surfaces the output for review, governance checks, or integration into change-approval workflows.
- Auditing rollback impact
- Preparing controlled rollback procedures
- Ensuring reversibility of migrations in compliance-sensitive environments

### Next stepsDirect link to heading(next-steps)
- Go to [Use Flyway placeholders with substitution properties](../../../../../database-devops/use-db-devops/changelogs-and-schema-changes/flyway/subs-properties-in-flyway.md) to configure placeholders and apply resolved SQL.
- Go to [Create a pipeline in Database DevOps](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/create-a-pipeline.md) to build a pipeline that includes the Flyway Command step.
- Go to [Rollback for database schemas](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/rollback-for-database-schemas.md) to configure rollback strategies for Flyway migrations.

| [Previous Flyway Command Step](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/flyway-command-step.md) | [Next Deploy Database Schema Updates](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/deploying-database-schema.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When you create a pipeline in Harness Database DevOps, the Flyway command step can help play a role in managing database changes. This step allows users to apply schema modifications and execute SQL scripts seamlessly within the pipeline.

Harness Database DevOps executes Flyway commands using the configured DB Schema and DB Instance, centralizing change management while maintaining flexibility for teams that prefer Flyway’s SQL-first migration model.

Here is how you can add and configure the Flyway Command step in a Harness Database DevOps pipeline:
1. In Harness, navigate to the Database DevOps module and open your Project.
2. Under the Pipeline tab, select the pipeline where you want to add the Flyway command step.
3. Inside the pipeline configuration, choose Add Step.
4. Select the Flyway Command Step from the Database DevOps step library.
5. Configure the Flyway Command Step by providing the required details:
  - **Command**: Choose the Flyway operation you want Harness to execute \(e.g., `migrate-sql`, `undo-sql`\).
  - **Schema Name**: Enter the target database schema managed through Harness DB DevOps.
  - **Instance Name**: Select the database instance where the command will run.
  - **Tag \(optional\)**: Provide a tag if you want to associate the command execution with a specific version or state.
6. Review your configuration to ensure alignment with your governance, environment, and promotion strategy.
7. Select Save the pipeline.
8. Run the pipeline and monitor the step execution through the Harness UI for logs, command output, and compliance insights.

To create a pipeline in Database DevOps, you can refer to the Harness documentation detailing how to [Create a pipeline](../../../../../database-devops/use-db-devops/deployment-pipeline-configuration/create-a-pipeline.md)