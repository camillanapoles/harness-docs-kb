---
title: "rollback-sql"
path: /database-devops/use-db-devops/deployment-pipeline-configuration/step-types/rollback-sql.md
depth: 4
in_degree: 4
out_degree: 7
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **DB Schema and DB Instance:** You must have at least one DB Schema and one DB Instance configured in Harness Database DevOps. Go to [Set up connectors](../../../../database-devops/setup-db-devops/jdbc-connection-string/set-up-connectors.md) to configure your database connector.
- **Tag \(for rollback to a specific tag\):** The target tag must exist in `DATABASECHANGELOG`. Go to [Rollback tags with Apply Schema step](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/using-rollback-tags.md) to learn how tags are created.

### Add the Rollback SQL stepDirect link to heading(add-the-rollback-sql-step)
1. In Harness, go to **Database DevOps** and select your project.
2. Open your pipeline and select the stage where you want to preview rollback SQL.
3. Select **Add Step** and choose **Rollback SQL**.
4. Configure the step parameters described below.
5. Select **Apply Changes**, then save and run the pipeline.

### Step parametersDirect link to heading(step-parameters)
1. **Name** - Display name for the step. The step ID is derived from this name.
2. **Timeout** - Maximum duration before the step times out. Default is `10m`.
3. **Container Registry** - Select the container registry connector that Harness uses to pull the migration container.
4. **Select DB Schema** - Choose the DB Schema associated with the instance you want to preview rollback SQL for.
5. **Select DB Instance** - Choose the DB Instance against which the rollback SQL preview will be generated.
6. **Specify tag to rollback to** - Choose how to identify the rollback target: rollback to a specific tag, or rollback by count. Go to [Rollback for Database Schemas](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/rollback-for-database-schemas.md) for details on each method.
7. **Checkout Path \(optional\)** - Path where the repository is already cloned. When set, Harness skips cloning the repository for this step and runs Liquibase against this path. Go to for details.

### Use the SQL output in downstream stepsDirect link to heading(use-the-sql-output-in-downstream-steps)

The generated rollback SQL is available as a step output expression. Use this to pass the preview SQL into an approval gate or OPA policy step:

### Next stepsDirect link to heading(next-steps)
- Go to [Rollback DB Schema step](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/rollback-dbschema-step.md) to execute the rollback after validating the SQL.
- Go to [Using OPA with Database DevOps](../../../../database-devops/use-db-devops/governance-and-compliance/using-opa-with-database-devops.md) to configure OPA policies that evaluate the generated SQL before rollback.

| [Previous Update SQL](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/update-sql.md) | [Next DB Test and Preview](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/test-and-preview.md) |

Last updated 1 month ago

Was this helpful?
```
<+execution.steps.{stepGroupIdentifier}.steps.{stepIdentifier}.output.sqlCommands>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Rollback SQL** step generates the SQL statements that would be executed during a rollback operation without applying them to the database. It is used for validation, auditing, and policy enforcement before a rollback runs. The generated SQL is surfaced in the Harness UI and can be referenced in downstream approval gates and OPA policy steps.

The Rollback SQL step is a Liquibase-only step. It is not available for Flyway migrations.