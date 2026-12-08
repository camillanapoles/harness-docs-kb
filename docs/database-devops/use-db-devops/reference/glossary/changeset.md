---
title: "changeset"
path: /database-devops/use-db-devops/reference/glossary/changeset.md
depth: 4
in_degree: 6
out_degree: 2
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)

A **changeset** in Harness Database DevOps \(built on Liquibase\) is a discrete, version-controlled unit of work that describes a single change to a database schema or its data. It could be a DDL change like adding a column, or a DML operation like inserting test data.

Changesets form the core building blocks of changelogs and are executed in sequence during deployment, ensuring consistency and traceability of database modifications.

Here is a sample changeset written in YAML:

```
databaseChangeLog:
 - changeSet:
   id: add-users
   author: jane.doe
   context: dev
   changes:
    - createTable:
      tableName: users
      columns:
       - column:
         name: id
         type: int
       - column:
         name: username
         type: varchar(255)
```
In above, the key components are:
- `id`: A unique identifier for the change. \(It can be a simple string or a combination of numbers and letters.\)
- `author`: Person responsible for the change.
- `context`: Optional tag to filter execution.
- `changes`: The actual change operation \(DDL or DML\).

### Why changesets are importantDirect link to heading(why-changesets-are-important)

Changesets help:
- Track and audit every change made to the database.
- Ensure consistent deployment across environments.
- Enable rollback and safe failure handling.
- Facilitate CI/CD for databases with minimal manual intervention.

### How a changeset worksDirect link to heading(how-a-changeset-works)

When a deployment runs, Harness Database DevOps \(via Liquibase\) executes changesets in the order they appear in the changelog. Before running, it checks the "DATABASECHANGELOG" table to determine if a given changeset \(by author:id:filepath\) has already been executed.

#### Execution conditionsDirect link to heading(execution-conditions)
- If not previously run, the changeset is executed and recorded.
- If already executed, it is skipped, unless:
 - `runAlways`: true is set.
 - `runOnChange`: true and the checksum differs.

This mechanism ensures idempotency and traceability of database changes.

#### Common attributes in a changesetDirect link to heading(common-attributes-in-a-changeset)

Each changeset supports a set of attributes that control how, when, and where it is executed.

Attributes

Description

Required

`author`

Creator's identifier. Required if `strict=true`.

✅

`id`

Unique identifier for the change. Can include decimals or text.

✅

`context`

Tag for environment-specific execution.

❌

`labels`

Logical grouping of changesets for filtering.

❌

`runAlways`

Executes every time, regardless of prior runs. Default: false.

❌

`runOnChange`

Re-executes if the contents of the changeset change.

❌

`runInTransaction`

Controls transactional execution. Default: true.

❌

`preConditions`

Checks to validate database state before executing.

❌

`failOnError`

Determines whether failure of a changeset halts execution. Default: true.

❌

`dbms`

Restricts execution to specific DB types.

❌

`logicalFilePath`

Custom path to define the changeset identity \(used if changelog file is moved/renamed\).

❌

#### Sub-tags inside a changesetDirect link to heading(sub-tags-inside-a-changeset)

Nest the following sub-tags within a changeset to provide additional metadata, validation, or rollback behavior.

Sub-Tag

`comment`

Adds inline documentation.

Specifies pre-checks for conditional execution.

`rollback`

Defines how to revert the changes. Supports SQL or Liquibase syntax.

`validCheckSum`

Allows custom or legacy checksums to be considered valid.

### Transaction handling in Harness Database DevOpsDirect link to heading(transaction-handling-in-harness-database-devops)

Harness Database DevOps leverages Liquibase’s `runInTransaction` flag to control transactional execution of changesets:
- `runInTransaction: true`: Changesets execute as a single, atomic transaction. If any statement within the changeset fails, the entire transaction is rolled back. Harness surfaces the failure in pipeline logs, halts downstream steps, and preserves database consistency.
- `runInTransaction: false`: Each statement is committed immediately upon success. On encountering an error, Harness marks the changeset as failed; prior successful statements remain applied. This mode can be appropriate for large data migrations where partial progress is acceptable, but it risks leaving the database in a partially updated state.

### ConclusionDirect link to heading(conclusion)

A changeset is the building block of schema evolution in Harness Database DevOps. It encapsulates a single database change and supports robust features like conditional execution, transaction control, and deployment safety. By following best practices such as one change per changeset, clear authorship, and use of [contexts](../../../../database-devops/use-db-devops/reference/glossary/context.md), you enable scalable, predictable, and auditable database deployments across all environments.

### Next stepsDirect link to heading(next-steps)

The following resources provide information about changesets and their role in database change management:
- Go to [Changelog](../../../../database-devops/use-db-devops/reference/glossary/changelog.md) to understand how changesets are grouped and executed in sequence.
- Go to [Contexts](../../../../database-devops/use-db-devops/reference/glossary/context.md) to filter changesets based on environment-specific needs.

### FAQDirect link to heading(faq)

#### 1. How do I manage multiple database environments with Liquibase?Direct link to heading(id-1.-how-do-i-manage-multiple-database-environments-with-liquibase)

Managing multiple environments \(dev, test, staging, prod\) with Liquibase can become complex, especially when using different changelog configurations, contexts, and manual approvals. **Harness Database DevOps** simplifies this by offering native environment-aware pipelines, context-based filtering, approval gates, and audit trails that ensure the right changes reach the right environments automatically and securely.

#### 2. Can I automate Liquibase changesets in CI/CD pipelines?Direct link to heading(id-2.-can-i-automate-liquibase-changesets-in-ci-cd-pipelines)

Yes, but setting up Liquibase in custom CI/CD pipelines often involves scripting, managing secrets, and ensuring rollback safety. **Harness Database DevOps** provides built-in CI/CD integrations with GitOps, approvals, rollback workflows, and visibility across every changeset without any scripting needed. You get end-to-end changelog promotion and governance with minimal configuration.

#### 3. What is the best way to track which Liquibase changesets ran in production?Direct link to heading(id-3.-what-is-the-best-way-to-track-which-liquibase-changesets-ran-in-production)

Liquibase tracks execution via the `DATABASECHANGELOG` table, but lacks centralized reporting or audit capabilities. **Harness** offers a visual dashboard showing **who deployed what**, **when**, and **where** with Git-linked changelogs, change approvals, and environment-level audit logs. This eliminates the guesswork and improves compliance posture.

#### 4. How do I roll back a failed Liquibase deployment?Direct link to heading(id-4.-how-do-i-roll-back-a-failed-liquibase-deployment)

Liquibase supports manual rollbacks via custom rollback blocks or SQL, but this is error-prone without automation. With **Harness**, you can define rollback changesets, link them to environments, and automatically execute them on failure, triggered by pipeline conditions or user input. This makes recovery fast, safe, and consistent across teams.

#### 5. Can I preview the SQL generated by Liquibase before applying it?Direct link to heading(id-5.-can-i-preview-the-sql-generated-by-liquibase-before-applying-it)

Liquibase’s `updateSQL` command lets you preview SQL, but integrating it into approval workflows is manual. **Harness Database DevOps** automatically previews SQL in pull requests and during pipeline execution, giving DBAs visibility into the exact SQL that will run, along with diffs, context filters, and approver visibility before any database change is applied.

| [Previous Changelog](../../../../database-devops/use-db-devops/reference/glossary/changelog.md) | [Next Context](../../../../database-devops/use-db-devops/reference/glossary/context.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.