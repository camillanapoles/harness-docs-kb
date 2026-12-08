---
title: "working-with-sql-files-or-harness-developer-hub"
path: /database-devops/use-db-devops/changelogs-and-schema-changes/working-with-sql-files-or-harness-developer-hub.md
depth: 3
in_degree: 3
out_degree: 4
images_b64: 0
---
## SQL file directory organizationDirect link to heading(sql-file-directory-organization)

A well-organized SQL file directory structure is crucial for maintaining database changes. The following is a recommended structure:

```
db/
 ├── master.yaml         # Main changelog file
 ├── changes/
 │  ├── release-1/
 │  │  ├── 001-create-users-table.sql
 │  │  ├── 002-add-email-column.sql
 │  │  └── 003-create-orders-table.sql
 │  └── release-2/
 │    ├── 001-add-payment-table.sql
 │    └── 002-alter-users-table.sql
 └── application/
```
Below are sample contents for the files referenced in the folder structure above:

`db/master.yaml`

```
databaseChangeLog:
 - includeAll:
   path: changes/release-1/
   relativeToChangelogFile: true
 - includeAll:
   path: changes/release-2/
   relativeToChangelogFile: true
```
### Liquibase formatted SQL filesDirect link to heading(liquibase-formatted-sql-files)

Harness DBOps supports seamless integration of Liquibase formatted SQL files, enabling you to track database changes effectively. Harness DBOps uses metadata in the SQL files to help identify and manage changes.

SQL files in Liquibase require special comments that contain metadata for tracking changes. Every Liquibase SQL file must begin with the following comment to indicate it contains these structured comments.

In the above example SQL Schema, the comments:
1. `--liquibase formatted sql` - Required at the top of every SQL file to indicate it contains Liquibase metadata
2. `--changeset --changeset john-doe:1` - Defines a changeset with the **specified author** \(john-doe\) and **ID**\(1\) which is unique within the changelog file. This comment is similar to YAML changesets.

### SQL format rulesDirect link to heading(sql-format-rules)

Do not include a space before `--liquibase formatted sql`. Formatting variations may cause the Liquibase parser to return an error. When specifying changeset attributes in a formatted SQL changelog, any attribute value that contains spaces must be quoted. For example:

Notice:
- `context`: "production" does not need quotes \(no spaces\), but it is valid to include them. Go to [Contexts](https://6a994c14e7528334531dbe29--harness-developer.netlify.app/docs/database-devops/concepts/glossary/context) to understand how contexts control deployment scope.
- `labels`: "schema-update critical" requires quotes due to the space between words.

**TIP**

Using space in author name is not recommended. Prefer to use dot/dash separated names.

### SQL statement formatDirect link to heading(sql-statement-format)

When `splitStatements` is set to `false` in your changeset, avoid trailing semicolons on individual SQL statements.

With `splitStatements: false`, some JDBC drivers treat a trailing semicolon as an additional empty statement, which can cause migration failures. When `splitStatements: true` \(the default\), Liquibase uses the semicolon as the statement delimiter, so semicolons are required.

### Include and includeAll tagsDirect link to heading(include-and-includeall-tags)

Liquibase provides two primary tags for referencing other changelog files in your root changelog: include and includeAll. The `include` tag allows you to include a single SQL file in your changelog:

While `includeAll` allows you to include multiple SQL files in your changelog:

Use `includeAll` for releases or environments where speed and scalability are prioritized and Use `include` when explicit control and maintainability are needed, especially in controlled isolated environments.

### ChangesetDirect link to heading(changeset)

Each changeset in a formatted SQL file begins with a comment of the form:

Go to [Changeset](https://6a994c14e7528334531dbe29--harness-developer.netlify.app/docs/database-devops/concepts/glossary/changeset) to review the full changeset attribute reference.

### Rollback actionsDirect link to heading(rollback-actions)

If you need to roll back a change, you can specify rollback actions directly in the changeset. These actions will be executed when the changeset is rolled back.

**CAUTION**

When using SQL format for your changelog files, rollback actions are required. Go to [Automatic and custom rollback](https://6a994c14e7528334531dbe29--harness-developer.netlify.app/docs/database-devops/concepts-and-features/automatic-and-custom-rollback) to understand rollback strategies and implementation options.

A clear and consistent SQL file structure allows teams to manage database changes with properly Liquibase formatted SQL files. By following the best practices for directory organization, changeset formatting, spacing, and rollback definitions, you can ensure your changelogs are well-structured, maintainable, and CI/CD-ready.

## Next stepsDirect link to heading(next-steps)
- Go to [Changelog](../../../database-devops/use-db-devops/reference/glossary/changelog.md) to understand the changelog file format and how changesets are ordered.
- Go to [Contexts](../../../database-devops/use-db-devops/reference/glossary/context.md) to learn how to control which changesets apply to which environments.
- Go to [Automatic and custom rollback](https://6a994c14e7528334531dbe29--harness-developer.netlify.app/docs/database-devops/concepts-and-features/automatic-and-custom-rollback) to configure rollback strategies for your SQL files.

| [Previous MSSQL Native Execution](../../../database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/mssql-native-execution.md) | [Next Flyway](../../../database-devops/use-db-devops/changelogs-and-schema-changes/flyway.md) |

Last updated 7 days ago

Was this helpful?
```bash
--liquibase formatted sql

--changeset john-doe:1
CREATE TABLE users (
   id INT PRIMARY KEY,
   name VARCHAR(255),
   mobile_number VARCHAR(255)
);

--changeset john-doe:2
CREATE INDEX idx_users_mobile ON users(mobile_number);
```
```bash
--changeset john-doe:add_columns context:"production" labels:"schema-update critical"
ALTER TABLE users ADD COLUMN first_name VARCHAR(50);
ALTER TABLE users ADD COLUMN last_name VARCHAR(50);
```
```
-- splitStatements: false — trailing semicolon causes an empty-statement error
CREATE TABLE customer (
 customer_id VARCHAR(36) NOT NULL
);

-- splitStatements: false — omit the trailing semicolon
CREATE TABLE customer (
 customer_id VARCHAR(36) NOT NULL
)
```
```
databaseChangeLog:
 - changeSet:
   id: 1
   author: john-doe
   changes:
    - include:
      path: changes/release-1/001-create-users-table.sql
```
--changeset john-doe:1
--include: changes/release-1/001-create-users-table.sql
```
```
databaseChangeLog:
 - changeSet:
id: 2
author: john-doe
changes:
    - includeAll:
path: changes/release-2/
```
--changeset john-doe:2
--includeAll: changes/release-2/
```
```bash
--changeset author:id attribute1:value1 attribute2:value2 [...]
```
```
 changes:
  - sql:
    sql: |
      CREATE TABLE test1 (
      id INT PRIMARY KEY,
      name VARCHAR(255)
     );
 rollback:
  - sql:
    sql: DROP TABLE test1;
 changes:
  - sql:
    sql: |
     INSERT INTO test1 (id, name) VALUES (1, 'john');
     INSERT INTO test1 (id, name) VALUES (2, 'josh');
  rollback:
   - sql:
     sql: DELETE FROM test1 WHERE id IN (1, 2);
```
--changeset john-doe:1
create table test1 (
id int primary key,
name varchar(255)
);
--rollback drop table test1;

--changeset john-doe:2
insert into test1 (id, name) values (1, 'john');
insert into test1 (id, name) values (2, 'josh');

--rollback delete from test1 where id in (1, 2);
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A well-structured SQL file directory ensures consistent, traceable, and collaborative database change management with Harness DBOps. This guide walks through best practices for organizing SQL changelogs, structuring includeAll blocks, and writing maintainable formatted SQL changesets.

**TIP**
Consider this as an example implementation of our changelog directory structure.