---
title: "changetypes"
path: /database-devops/use-db-devops/reference/glossary/changetypes.md
depth: 4
in_degree: 3
out_degree: 7
images_b64: 0
---
### Why Change Types matterDirect link to heading(why-change-types-matter)
- Cross-Database Compatibility: You write a single change definition; Liquibase generates SQL for MySQL, PostgreSQL, Oracle, SQL Server, and more.
- Clarity & Safety: Change Types are declarative and easier to understand than raw SQL. They also help avoid mistakes with rollbacks.
- Governance & Review: Each changeset with a defined change type can be tracked, versioned, and peer-reviewed like application code.
- Automation-Friendly: Change Types integrate smoothly into CI/CD pipelines, making database deployments repeatable and reliable.

### Categories of Change TypesDirect link to heading(categories-of-change-types)

Harness Database DevOps supports a wide range of change types for managing schema and data evolution. The change types are grouped by Entity, Constraint, Data, Programmability, and Utility, along with their rollback behavior and examples.

**1. Create Table** Creates a new table with defined columns. By default, when rolled back the table is dropped.

```
- changeType: createTable
 tableName: users
 columns:
  - name: id
   type: int
   constraints:
    primaryKey: true
  - name: name
   type: varchar(255)
```
1. **Drop Table** Removes an existing table. This change type has no automatic rollback; write a manual rollback block with a `createTable` statement if you need to restore the table.

```
- changeType: dropTable
 tableName: users
```
1. **Add Column** Adds new columns to a table. By default when rolled back, drops the added columns.

```
- changeType: addColumn
 tableName: users
 columns:
  - name: email
   type: varchar(255)
```
1. **Drop Column** Removes a column from a table. This change type has no automatic rollback; write a manual rollback block with an `addColumn` statement if you need to restore the column.
1. **Rename Column** Renames a column in a table. When rolled back, renames it back.

Renaming a column directly typically necessitates downtime because it means the database schema is not backwards compatible. For this reason, Harness recommends adding a new column using the new name, and setting up a trigger to sync the two versions. Once the old application version no longer exists in any environment, an additional changeset can be released that removes the trigger and deletes the old column.
1. **Rename Table** Renames a table. When rolled back, renames it back.

Renaming a table directly typically necessitates downtime because it means the database schema is not backwards compatible. For this reason, Harness recommends adding a new table using the new name, and setting up a trigger to sync the two versions. Once the old application version no longer exists in any environment, an additional changeset can be released that removes the trigger and deletes the old table.
1. **Create Index** Creates an index to improve query performance. When rolled back, the index is dropped.
1. **Drop Index** Removes an existing index. This change type has no automatic rollback; write a manual rollback block with a `createIndex` statement if you need to restore the index.
1. **Modify Data Type** Changes the data type of an existing column. This change type has no automatic rollback; write a manual rollback block if you need to revert to the original type.

Depending on the database engine and table size, modifying a column’s data type may acquire locks or trigger a table rewrite. Consider phased rollouts for large production tables.
1. **Add Auto Increment** Configures an existing column as auto-incrementing so the database generates a new value on each insert. This change type has no automatic rollback; write a manual rollback block if you need to reverse it.
1. **Add Lookup Table** Creates a new lookup table populated with the distinct values from a source column, then adds a foreign key on the source table pointing to the new lookup table. The source column is not dropped. When rolled back, the lookup table and foreign key are removed.
1. **Merge Columns** Concatenates the values of two existing columns into a new combined column, then drops both source columns. This change type has no automatic rollback, so back up the source data before you run it.
1. **Set Column Remarks** Adds a descriptive comment to a column, stored in the database catalog. This change type has no automatic rollback; write a manual rollback block if you need to clear the remark.
1. **Set Table Remarks** Adds a descriptive comment to a table, stored in the database catalog. This change type has no automatic rollback; write a manual rollback block if you need to clear the remark.
1. **Add Primary Key** Adds a primary key constraint. When rolled back, drops the primary key.
1. **Drop Primary Key** Removes a primary key. This change type has no automatic rollback; write a manual rollback block with an `addPrimaryKey` statement if you need to restore it.
1. **Add Foreign Key** Defines a foreign key relationship. When rolled back, the foreign key is dropped.
1. **Drop Foreign Key** Removes a foreign key. This change type has no automatic rollback; write a manual rollback block with an `addForeignKeyConstraint` statement if you need to restore it.
1. **Add Unique Constraint** Enforces uniqueness on a column. When rolled back, the constraint is dropped.
1. **Drop Unique Constraint** Removes a uniqueness constraint. This change type has no automatic rollback; write a manual rollback block with an `addUniqueConstraint` statement if you need to restore it.
1. **Add Not Null Constraint** Marks a column as NOT NULL. When rolled back, the NOT NULL constraint is removed.
1. **Drop Not Null Constraint** Removes a NOT NULL constraint. When rolled back, the NOT NULL constraint is restored.
1. **Add Check Constraint** Adds a constraint to validate data at the database level. When rolled back, the constraint is dropped.
1. **Drop Check Constraint** Removes an existing CHECK constraint. This change type has no automatic rollback; write a manual rollback block with an `addCheckConstraint` statement if you need to restore it.
1. **Add Default Value** Sets a default value for a column. When rolled back, the default value is removed.
1. **Drop Default Value** Removes a column’s default value. This change type has no automatic rollback; write a manual rollback block with an `addDefaultValue` statement if you need to restore it.
1. **Drop All Foreign Key Constraints** Removes all foreign key constraints from a table in a single operation. Liquibase cannot roll this change back because it does not record which constraints it dropped. Recreate them individually with `addForeignKeyConstraint` if you need to revert.
1. **Load Data** Loads rows from a CSV file into an existing table using INSERT statements. This change type has no automatic rollback; write a manual rollback block if you need to reverse it. NULL in CSV becomes a database NULL, not the string "NULL".

For reliable rollbacks, version your CSVs in Git or Artifactory \(e.g., users-v1.csv, users-v2.csv\). To deploy new data:

To rollback:

This same pattern is also recommended for `createProcedure` changes.
1. **Insert** Inserts rows into a table. This change type has no automatic rollback; write a manual rollback block with a `delete` statement if you need to reverse it.
1. **Update** Updates rows in a table. This change type has no automatic rollback; write a manual rollback block if you need to revert the changes.
1. **Delete** Deletes rows from a table. This change type has no automatic rollback; write a manual rollback block with an `insert` statement if you need to restore the rows.
1. **Load Update Data** Upserts reference data from a CSV file: updates the row if it exists, inserts it otherwise. This change type has no automatic rollback; write a manual rollback block if you need to reverse it.
1. **Execute SQL** Executes database-specific SQL when a declarative change type is not available. This change type has no automatic rollback; write a manual rollback block if you need to reverse it.
1. **SQL File** Executes SQL from an external file. Useful for complex scripts that are easier to maintain separately. This change type has no automatic rollback; write a manual rollback block if you need to reverse it.
1. **Create View** Creates a database view. When rolled back, the view is dropped.
1. **Drop View** Removes an existing view. This change type has no automatic rollback; write a manual rollback block with a `createView` statement if you need to restore it.
1. **Rename View** Renames a view. When rolled back, renames it back.
1. **Create Procedure** Creates a stored procedure. This change type has no automatic rollback; write a manual rollback block if you need to reverse it.
1. **Drop Procedure** Removes a stored procedure. This change type has no automatic rollback; write a manual rollback block with a `createProcedure` statement if you need to restore it.
1. **Create Sequence** Creates a database sequence for generating ordered numeric values. When rolled back, the sequence is dropped.
1. **Alter Sequence** Modifies properties of an existing sequence. This change type has no automatic rollback; write a manual rollback block if you need to restore prior sequence properties.
1. **Drop Sequence** Removes a sequence. This change type has no automatic rollback; write a manual rollback block with a `createSequence` statement if you need to restore it.
1. **Rename Sequence** Renames a sequence. When rolled back, the sequence is renamed back to the original name.
1. **Stop** Fails the deployment at this point with an error message. This aborts the Apply step rather than pausing it; it is not an approval gate. To require manual sign-off before a deployment proceeds, use a [Harness approval stage](../../../../harness-platform/use-harness-platform/approvals/approvals-tutorial.md) in your pipeline instead.
1. **Output** Emits a message to the Liquibase log or console during deployment. Does not modify the database.

### Change Types vs raw SQLDirect link to heading(change-types-vs-raw-sql)

The table below compares the advantages of using change types versus writing raw SQL for database changes:

Aspect

Change Types

Raw SQL

**Portability**

Works across multiple databases \(Liquibase translates automatically\)

Vendor-specific, different SQL databases have minor SQL syntax differences that may cause failure on different platforms.

**Readability**

Declarative and self-explanatory

Requires SQL expertise to interpret

**Rollback**

Built-in rollback support for most change types

Must be manually written and tested

**Governance**

Easier to version, review, and audit

Harder to maintain compliance and history

**Flexibility**

Covers most schema, data, and constraint changes

Needed for complex, vendor-specific features

Always prefer Change Types for common operations; fall back to raw SQL only when absolutely necessary.

### ConclusionDirect link to heading(conclusion)

Change Types are the building blocks of database changes in Harness Database DevOps. They provide a clear, portable, and automation-friendly way to manage schema and data evolution across diverse database platforms. By leveraging change types, teams can ensure safer deployments, easier rollbacks, and better collaboration in their database development workflows. For complex scenarios not covered by change types, raw SQL can be used, but it should be minimized to maintain the benefits of using change types.

### Next stepsDirect link to heading(next-steps)

You can start authoring and deploying database changes with Harness Database DevOps.
- Go to [Build a changelog](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/build-a-changelog.md) to write your first changelog using change types.
- Go to [Changesets](../../../../database-devops/use-db-devops/reference/glossary/changeset.md) to understand how change types are grouped and tracked.
- Go to [Automatic and custom rollback](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/automatic-and-custom-rollback.md) to learn how rollback behavior works for each change type.
- Go to [Supported platforms](../../../../database-devops/new-to-database-devops/dbdevops-supported-platforms.md) to check which change types are available for your target database.

| [Previous Tag](../../../../database-devops/use-db-devops/reference/glossary/tag.md) | [Next sqlFile](../../../../database-devops/use-db-devops/reference/glossary/sqlfile.md) |

Last updated 2 months ago

Was this helpful?
```
- changeType: dropColumn
 tableName: users
 columnName: email
```
```
- changeType: renameColumn
 tableName: users
 oldColumnName: email
 newColumnName: user_email
```
```
- changeType: renameTable
 oldTableName: users
 newTableName: app_users
```
```
- changeType: createIndex
 tableName: users
 indexName: idx_users_email
 columns:
  - name: email
```
```
- changeType: dropIndex
 tableName: users
 indexName: idx_users_email
```
```
- changeType: modifyDataType
 tableName: users
 columnName: age
 newDataType: bigint
```
```
- changeType: addAutoIncrement
 tableName: users
 columnName: id
 columnDataType: int
```
```
- changeType: addLookupTable
 existingTableName: employees
 existingColumnName: department
 newTableName: departments
 newColumnName: name
 newColumnDataType: varchar(255)
 constraintName: fk_employees_departments
```
```
- changeType: mergeColumns
 tableName: users
 column1Name: first_name
 joinString: " "
 column2Name: last_name
 finalColumnName: full_name
 finalColumnType: varchar(255)
```
```
- changeType: setColumnRemarks
 tableName: users
 columnName: email
 remarks: Primary contact email address for the account
```
```
- changeType: setTableRemarks
 tableName: users
 remarks: Stores all registered application users
```
```
- changeType: addPrimaryKey
 tableName: users
 columnNames: id
```
```
- changeType: dropPrimaryKey
 tableName: users
```
```
- changeType: addForeignKeyConstraint
 baseTableName: orders
 baseColumnNames: user_id
 referencedTableName: users
 referencedColumnNames: id
```
```
- changeType: dropForeignKeyConstraint
 baseTableName: orders
 constraintName: fk_orders_users
```
```
- changeType: addUniqueConstraint
 tableName: users
 columnNames: email
```
```
- changeType: dropUniqueConstraint
 tableName: users
 constraintName: uq_users_email
```
```
- changeType: addNotNullConstraint
 tableName: users
 columnName: email
```
```
- changeType: dropNotNullConstraint
 tableName: users
 columnName: email
```
```
- changeType: addCheckConstraint
 tableName: users
 constraintName: chk_users_age
 checkConstraint: age >= 18
```
```
- changeType: dropCheckConstraint
 tableName: users
 constraintName: chk_users_age
```
```
- changeType: addDefaultValue
 tableName: users
 columnName: status
 defaultValue: active
```
```
- changeType: dropDefaultValue
 tableName: users
 columnName: status
```
```
- changeType: dropAllForeignKeyConstraints
 baseTableName: orders
```
```
- changeType: loadData
 tableName: users
 file: data/users.csv
```
```
- changeType: loadUpdateData
 tableName: users
 file: data/users-v2.csv
```
```
- changeType: loadUpdateData
 tableName: users
 file: data/users-v1.csv
```
```
- changeType: insert
 tableName: users
 columns:
  - name: id
   value: 1
  - name: name
   value: Alice
```
```
- changeType: update
 tableName: users
 where: id=1
 columns:
  - name: name
   value: Alicia
```
```
- changeType: delete
 tableName: users
 where: id=1
```
```
- changeType: sql
 sql: |
  ALTER SYSTEM SET max_connections = 500;
```
```
- changeType: sqlFile
 path: sql/seed-reference-data.sql
 relativeToChangelogFile: true
```
```
- changeType: createView
 viewName: active_users
 selectQuery: SELECT * FROM users WHERE status = 'active'
```
```
- changeType: dropView
 viewName: active_users
```
```
- changeType: renameView
 oldViewName: active_users
 newViewName: enabled_users
```
```
- changeType: createProcedure
 procedureName: archive_old_orders
 procedureBody: |
  BEGIN
   DELETE FROM orders WHERE created_at < NOW() - INTERVAL '1 year';
  END;
```
```
- changeType: dropProcedure
 procedureName: archive_old_orders
```
```
- changeType: createSequence
 sequenceName: order_id_seq
 startValue: 1
 incrementBy: 1
```
```
- changeType: alterSequence
 sequenceName: order_id_seq
 incrementBy: 10
```
```
- changeType: dropSequence
 sequenceName: order_id_seq
```
```
- changeType: renameSequence
 oldSequenceName: order_id_seq
 newSequenceName: order_seq
```
```
- changeType: stop
 message: Deployment halted — verify prerequisites before re-running.
```
```
- changeType: output
 message: Starting schema migration for release 2.0
 target: STDOUT
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Liquibase-compatible schema is composed of one or more Change Types. These are a structured instruction that defines particular database updates. Each changeset you write in YAML, XML, JSON, or SQL contains one or more change types. When Applying the change, Database DevOps translates these into the correct SQL statements for the target database platform.