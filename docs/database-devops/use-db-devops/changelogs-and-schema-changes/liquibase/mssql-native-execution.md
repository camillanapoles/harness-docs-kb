---
title: "mssql-native-execution"
path: /database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/mssql-native-execution.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
## What is MSSQL native execution?Direct link to heading(what-is-mssql-native-execution)

Some SQL Server deployments need the behavior and capabilities of SQL Server native command-line tooling. Standard database migration workflows work for many SQL Server changes, but scripts can rely on SQL Server-specific execution behavior, including batch separation with `GO` statements.

MSSQL native execution uses SQLCMD to execute database changes. You enable it by setting `runWith: sqlcmd` on the changeset in your Liquibase changelog.

Key characteristics:
- Native SQLCMD execution for SQL Server changes
- Support for existing `.sql` files referenced from a Liquibase changelog
- Support for inline SQL in a changeset
- Native handling of statement splitting and delimiters, including `GO` batches
* * *

## How can I run my existing SQL server scripts in a pipeline?Direct link to heading(how-can-i-run-my-existing-sql-server-scripts-in-a-pipeline)

Harness Database DevOps supports two approaches for defining SQL Server changesets with SQLCMD. Both approaches use the same pipeline execution flow, approvals, and governance model as other database types.

In this approach, the changeset references a file path that contains the SQL Server script. This method is well-suited for:
- Existing SQL Server `.sql` files
- Large or complex scripts
- Reusable operational logic
- Cleaner separation of logic and configuration

```
databaseChangeLog:
 - changeSet:
   id: create-customers
   author: dbadmin
   runWith: sqlcmd
   changes:
    - sqlFile:
      path: create_customers.sql
      relativeToChangelogFile: true
```
You keep your SQL Server scripts as SQL files while you define how those changes run through the changelog. The `runWith` attribute tells Liquibase to use SQLCMD for that changeset.

### How it worksDirect link to heading(how-it-works)

When you reference an external SQL file, the execution flow follows these steps:
- The changeset references the path to a `.sql` file stored in version control.
- You set `runWith` to `sqlcmd`.
- At runtime, the pipeline loads and executes the script with SQLCMD against the configured SQL Server instance.

This pattern keeps large scripts out of inline definitions and leaves the SQL independently maintainable.

In this approach, you define a SQL Server changeset and provide the SQL directly in the changeset definition. This method is well-suited for:
- Small or self-contained changes
- Quick schema or data updates
- Readable, review-friendly pull requests

The `runWith` attribute tells Liquibase to use SQLCMD for that changeset.

### How it worksDirect link to heading(how-it-works-1)

When you provide SQL inline in the changeset, the execution flow follows these steps:
- You specify the changeset metadata and set `runWith` to `sqlcmd`.
- You provide the SQL inline in the changeset.
- During pipeline execution, SQLCMD executes the SQL against the target SQL Server instance.

This approach supports rapid iteration while you keep full traceability through the changelog.
* * *

## Why native execution mattersDirect link to heading(why-native-execution-matters)

You often have existing SQL Server scripts that are already tested and used in production. Those scripts can rely on SQL Server-specific execution behavior, including batch separation with `GO` statements.

With MSSQL native execution, you continue to use SQL Server-native execution while you bring those changes into a standardized Database DevOps workflow.

For example, an existing SQL Server script can contain multiple batches:

When you use the SQLCMD native executor, SQLCMD handles statement splitting and delimiters natively. Liquibase recommends that you do not configure `endDelimiter` or `splitStatements=true` for SQLCMD changesets.

You preserve the SQL Server execution model instead of adapting scripts for a different execution path.
* * *

## Keep existing SQL server workflowsDirect link to heading(keep-existing-sql-server-workflows)

You do not have to choose between existing SQL Server scripts and a modern database delivery process.

Continue to maintain SQL Server scripts in Git and reference them from your Liquibase changelog:

The SQL remains independently maintainable, while the changelog provides the metadata needed to manage the change through Database DevOps.
* * *

## What you can do with MSSQL native executionDirect link to heading(what-you-can-do-with-mssql-native-execution)

With MSSQL native execution in Harness Database DevOps, you can:
- Execute SQL Server changes natively using SQLCMD.
- Reuse existing SQL Server scripts without changing the underlying database logic.
- Version database changes alongside application code.
- Automate SQL Server deployments through Database DevOps pipelines.
- Configure SQLCMD execution for paths, arguments, timeouts, and other runtime requirements.
- Capture SQLCMD output for troubleshooting and operational visibility.
- Bring native database execution into a standardized delivery workflow.

**SQLCMD setup in Harness**

To use the native executor, set `runWith: sqlcmd` on the changeset in your Liquibase changelog. Harness provides and manages SQLCMD.
* * *

## Choose the right approachDirect link to heading(choose-the-right-approach)

The choice between inline SQL and file-based scripts depends on your workflow, script complexity, and maintainability needs. Use the following guidelines:

Use case

Recommended approach

Small or quick updates

Inline SQL Server script

Large or complex logic

File-based SQL Server script

Reusable scripts

Existing production `.sql` files

Simple schema or data fixes
* * *

## Get startedDirect link to heading(get-started)

To use MSSQL native execution, set `runWith` to `sqlcmd` in your changeset:

Commit the changelog and SQL file to your source repository, and use the changeset as part of your Harness Database DevOps pipeline.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Get started with changelogs](../../../../database-devops/setup-db-devops/get-started-with-changelogs.md) to review a full end-to-end changelog example.
- Go to [Supported platforms](../../../../database-devops/new-to-database-devops/dbdevops-supported-platforms.md) to review Microsoft SQL Server support in Database DevOps.
- Go to [Automatic and custom rollbacks](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/automatic-and-custom-rollback.md) to configure rollback strategies for your changesets.
- Go to [MongoDB changesets & native command execution](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/mongodb-command.md) to compare native execution for MongoDB with `mongosh`.

| [Previous Oracle Native Executor](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/oracle-native-executor.md) | [Next Work with SQL Files \\| Harness Developer Hub](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/working-with-sql-files-or-harness-developer-hub.md) |

Last updated 1 month ago

Was this helpful?
```
databaseChangeLog:
 - changeSet:
   id: add-customer-status
   author: dbadmin
   runWith: sqlcmd
   changes:
    - sql: |
      ALTER TABLE Customers
      ADD CustomerStatus VARCHAR(50);
```
```
CREATE TABLE Customers (
  CustomerId INT PRIMARY KEY,
  CustomerName NVARCHAR(200),
  CreatedAt DATETIME2
);
GO

CREATE INDEX IX_Customers_CustomerName
ON Customers(CustomerName);
GO
```
```
databaseChangeLog:
 - changeSet:
   id: 1
   author: dbadmin
   runWith: sqlcmd
   changes:
    - sqlFile:
      path: migrations/create_schema.sql
      relativeToChangelogFile: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide shows you how to execute Microsoft SQL Server changes with MSSQL native execution and the SQLCMD native executor in Harness Database DevOps. You keep existing SQL Server scripts and run them through Liquibase changelogs and Database DevOps pipelines. Go to [Get started with changelogs](../../../../database-devops/setup-db-devops/get-started-with-changelogs.md) to review a full changelog example.

Harness Database DevOps supports MSSQL native execution so you can execute SQL Server changes with SQLCMD while you manage those changes through your existing Database DevOps workflows. Use this when your scripts rely on SQL Server-specific execution behavior that the native command-line tooling provides.