---
title: "update-sql"
path: /database-devops/use-db-devops/deployment-pipeline-configuration/step-types/update-sql.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
### Add the Update SQL stepDirect link to heading(add-the-update-sql-step)
1. In Harness, go to **Database DevOps** and select your project.
2. Open your pipeline and select the stage where you want to preview SQL.
3. Select **Add Step** and choose **Update SQL**.
4. Configure the step parameters described below.
5. Select **Apply Changes**, then save and run the pipeline.

### Step parametersDirect link to heading(step-parameters)
1. **Name** - Display name for the step. The step ID is derived from this name.
2. **Timeout** - Maximum duration before the step times out. Default is `10m`.
3. **Container Registry** - Select the container registry connector that Harness uses to pull the migration container.
4. **Select DB Schema** - Choose the DB Schema that holds your changelog and migration definitions.
5. **Select DB Instance** - Choose the DB Instance against which the SQL preview will be generated.
6. **Checkout Path \(optional\)** - Path where the repository is already cloned. When set, Harness skips cloning the repository for this step and runs Liquibase against this path. Go to for details.

### Use the SQL output in downstream stepsDirect link to heading(use-the-sql-output-in-downstream-steps)

The generated SQL is available as a step output expression. Use this to pass the preview SQL into an approval gate or OPA policy step:

For example, if the step group is `stepGroup1` and the step identifier is `UpdateSQL_1`:

### Next stepsDirect link to heading(next-steps)
- Go to [Apply DB Schema step](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/apply-dbschema-step.md) to apply the reviewed changesets to your database instance.
- Go to [Using OPA with Database DevOps](../../../../database-devops/use-db-devops/governance-and-compliance/using-opa-with-database-devops.md) to configure OPA policies that evaluate the generated SQL before deployment.

| [Previous Rollback DB Schema](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/rollback-dbschema-step.md) | [Next Rollback SQL](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/rollback-sql.md) |

Last updated 1 month ago

Was this helpful?
```
<+execution.steps.{stepGroupIdentifier}.steps.{stepIdentifier}.output.sqlCommands>
```
```
<+execution.steps.stepGroup1.steps.UpdateSQL_1.output.sqlCommands>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Update SQL** step generates the SQL statements that would be applied to a target database from your Liquibase changelog, without executing them. It is used for validation, auditing, and policy enforcement before a deployment runs. The generated SQL is surfaced in the Harness UI and can be referenced in downstream approval gates and OPA policy steps.

The Update SQL step is a Liquibase-only step. It is not available for Flyway migrations.