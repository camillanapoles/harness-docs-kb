---
title: "get-started-bigtable"
path: /database-devops/setup-db-devops/jdbc-connection-string/get-started-bigtable.md
depth: 3
in_degree: 2
out_degree: 10
images_b64: 1
---
## Before you beginDirect link to heading(before-you-begin)
- Active Harness account with Database DevOps module enabled.
- A Google Cloud project with BigTable API enabled and at least one BigTable instance provisioned.
- Permissions to manage BigTable tables and column families \(`bigtable.tables.create`, `bigtable.tables.update`, `bigtable.tables.delete`\).
- Permissions to create connectors and Database DevOps pipelines in Harness. Go to [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md) to configure roles.

## BigTable schema conceptsDirect link to heading(bigtable-schema-concepts)

BigTable is a wide-column NoSQL database. Its schema model differs from relational databases:
- **Table:** The top-level container, identified by a table ID within a BigTable instance.
- **Column family:** A logical grouping of columns within a table. All columns within a family share the same garbage collection policy. You define column families at schema design time.
- **Garbage collection \(GC\) rules:** Policies that automatically delete stale cell versions from a column family. BigTable stores multiple timestamped versions of each cell value. GC rules control how many versions or how long versions are retained.

Unlike SQL databases, BigTable has no `CREATE TABLE` DDL. Harness Database DevOps handles this through custom Liquibase change types that call the BigTable Admin API directly via gRPC.

## OIDC / Workload IdentityDirect link to heading(oidc-workload-identity)

When the Harness runner operates on a GCP-managed environment \(GKE, Cloud Run, Compute Engine\), it can use Application Default Credentials via Workload Identity without a key file. No additional credential configuration is required when Workload Identity is properly configured for the runner's service account.

## Connect to BigTableDirect link to heading(connect-to-bigtable)

The BigTable connection URL uses the following format:

Scenario

URL

Default app profile

`bigtable:projects/<project_name>/instances/<instance_name>`

To create a BigTable connector in Harness:
1. In your Harness project, go to **Connectors** under **Project Setup**.
2. Select **New Connector**, then select **Google Cloud BigTable** under **Cloud Providers**.
3. Enter a **Name** for the connector \(for example, `gcp-bigtable-prod`\).
4. Enter the **Connection URL** in the format above.
5. Under **Credentials**, select **OIDC / Workload Identity**. The runner uses Application Default Credentials from the GCP-managed environment.
6. Select **Save and Continue** to test the connection.

![][img-1]

## Supported change typesDirect link to heading(supported-change-types)

Harness Database DevOps supports thirteen change types for BigTable. Each maps directly to a BigTable Admin API operation.

### createBigtableTableDirect link to heading(createbigtabletable)

Creates a new BigTable table. You can define one or more column families and their GC rules in the same changeset.

**Properties:**

Property

Required

Description

`tableName`

Yes

The ID of the table to create.

`columnFamilies`

List of column family definitions. BigTable requires at least one column family per table.

`columnFamilies[].name`

Column family name.

`columnFamilies[].gcRule`

No

GC rule object. Supports `maxNumVersions`, `maxAge`, `union`, and `intersection`. Omit to store all versions indefinitely.

**Example - Create a table with two column families and a rollback:**

**Example - Create a table with composite GC rules:**

### deleteBigtableTableDirect link to heading(deletebigtabletable)

Deletes a BigTable table and all its data. This operation is irreversible. It is most commonly used as the `rollback` target for a `createBigtableTable` changeset.

The ID of the table to delete.

**Example - Delete a table:**

### createColumnFamilyDirect link to heading(createcolumnfamily)

Adds a new column family to an existing table. Use this change type when you need to extend a table's schema after initial creation.

The ID of the existing table.

`familyName`

The column family name to create.

`gcRule`

GC rule object. Supports `maxNumVersions`, `maxAge`, `union`, and `intersection`. Omit to retain all versions indefinitely.

**Example - Add a column family with a max-age rule and a rollback:**

**Example - Add a column family with a version-based rule:**

**Example - Add a column family with a union rule:**

**Example - Add a column family with an intersection rule:**

**Example - Add a column family with no GC rule:**

### deleteColumnFamilyDirect link to heading(deletecolumnfamily)

Removes a column family and all its data from a table. This operation is irreversible. Harness Database DevOps tracks this changeset in the `DATABASECHANGELOG` table so it does not re-execute on subsequent runs.

The ID of the table containing the column family.

The name of the column family to delete.

Run `deleteColumnFamily` in a separate changeset from `createColumnFamily` operations on the same table. This ensures Harness Database DevOps can track each operation independently and roll back selectively if needed.

**Example - Remove a deprecated column family:**

**Example - Remove multiple column families in sequence:**

### modifyColumnFamilyGCRuleDirect link to heading(modifycolumnfamilygcrule)

Updates the garbage collection rule on an existing column family. Use this change type to tighten or relax data retention policies without recreating the column family.

The name of the column family to modify.

The new GC rule object to apply. Supports `maxNumVersions`, `maxAge`, `union`, and `intersection`.

**Example - Reduce retention to one version per cell:**

**Example - Extend retention to 1 year:**

**Example - Apply an intersection rule to reduce storage costs:**

### dropBigTableRowsDirect link to heading(dropbigtablerows)

Deletes rows from a BigTable table that match a row key prefix or range. Use this change type to purge data as part of a schema migration, for example when retiring a row key scheme before switching to a new one.

The ID of the table to delete rows from.

`rowKeyPrefix`

Delete all rows whose row key starts with this string.

`startRowKey`

Delete rows with row keys greater than or equal to this value. Used together with `endRowKey` to define a range.

`endRowKey`

Delete rows with row keys less than this value \(exclusive\). Used together with `startRowKey`.

Use either `rowKeyPrefix` for prefix-based deletion or `startRowKey`/`endRowKey` for range-based deletion - not both in the same changeset.

**Example - Delete all rows with a given prefix:**

**Example - Delete rows in a key range:**

### modifyChangeStreamConfigDirect link to heading(modifychangestreamconfig)

Enables or updates the change stream on a BigTable table. A change stream captures row mutations in real time and makes them available to consumers such as Dataflow pipelines. Use this change type to set the retention period for captured changes.

The ID of the table to configure the change stream on.

`changeStreamConfig.retentionPeriod`

How long change stream data is retained. Accepts a duration string with a unit suffix: `d` \(days\), `h` \(hours\), `m` \(minutes\), `s` \(seconds\). Maximum is `7d`.

**Example - Enable a change stream with 3-day retention:**

**Example - Extend change stream retention:**

### createBigtableMaterializedViewDirect link to heading(createbigtablematerializedview)

Creates a materialized view on a BigTable table. A materialized view pre-computes and stores the results of a SQL query, enabling fast reads against aggregated or projected data without scanning the full table on every request.

`name`

A unique name for the materialized view.

`query`

A SQL query string that defines the view's contents.

`deletionProtection`

When `true`, prevents the view from being deleted. Defaults to `false`.

**Example - Create a materialized view with a rollback:**

**Example - Create a materialized view with deletion protection:**
* * *

### deleteBigtableMaterializedViewDirect link to heading(deletebigtablematerializedview)

Removes a materialized view. This does not affect the underlying table or its data.

The name of the materialized view to delete.

If `deletionProtection` is set to `true` on the view, use `modifyBigtableMaterializedView` to disable it before running `deleteBigtableMaterializedView`.

**Example - Delete a materialized view:**
* * *

### modifyBigtableMaterializedViewDirect link to heading(modifybigtablematerializedview)

Updates an existing materialized view. Use this change type to replace the SQL query or toggle deletion protection.

The name of the materialized view to modify.

The SQL query string that defines the view.

Set to `true` to enable or `false` to disable deletion protection.

**Example - Update the query on an existing materialized view:**

**Example - Disable deletion protection before removing a materialized view:**
* * *

### createBigtableLogicalViewDirect link to heading(createbigtablelogicalview)

Creates a logical view over a BigTable table. A logical view defines a SQL query that selects specific columns visible to applications, enabling column-level access control and query isolation without duplicating data.

A unique name for the logical view.

A SQL query string that defines the view.

**Example - Create a view over selected columns and a rollback:**

**Example - Create a view with deletion protection enabled:**

### deleteBigtableLogicalViewDirect link to heading(deletebigtablelogicalview)

Removes a logical view. This does not affect the underlying table or its data.

The name of the logical view to delete.

If `deletionProtection` is set to `true` on the view, use `modifyBigtableLogicalView` to disable it before running `deleteBigtableLogicalView`.

**Example - Delete a logical view:**

### modifyBigtableLogicalViewDirect link to heading(modifybigtablelogicalview)

Updates an existing logical view. Use this change type to replace the SQL query or toggle deletion protection.

The name of the logical view to modify.

**Example - Update the query on an existing view:**

**Example - Disable deletion protection before removing a view:**

## Create a changelog fileDirect link to heading(create-a-changelog-file)

Create a YAML changelog file in your repository. A single changelog can contain multiple changesets targeting the same or different tables.

**Example - Full schema setup for a new instance:**

## Change authoring with Harness AIDirect link to heading(change-authoring-with-harness-ai)

The **Author DB Change** workflow supports BigTable. Because BigTable has no SQL DDL, generated changesets use the BigTable change types documented above rather than the generic Liquibase change types used for relational databases. A request to add a column family produces `createColumnFamily`, not `addColumn`.

The following table shows how common authoring requests map to BigTable operations.

Request

Generated BigTable change type

Generic change type not used

Create a table with column families

`createBigtableTable`

`createTable`

Add a column family to an existing table

`createColumnFamily`

`addColumn`

Change retention on a column family

`modifyColumnFamilyGCRule`

`modifyDataType`

Remove a column family

`deleteColumnFamily`

`dropColumn`

Remove a table

`deleteBigtableTable`

`dropTable`

Purge rows by key prefix or range

`dropBigTableRows`

`delete`

Set change stream retention

`modifyChangeStreamConfig`

Not applicable

Create a materialized or logical view

`createBigtableMaterializedView` or `createBigtableLogicalView`

`createView`

Generic relational change types such as `createTable`, `addColumn`, and `dropTable` are not valid against a BigTable instance, because they have no equivalent in the BigTable Admin API. A changelog that contains them fails validation rather than applying a partial change.

Before the generated changeset is committed, the LLM authoring pipeline runs the **DB Test and Preview** step, which executes the Liquibase `validate` command against the selected BigTable instance. Validation confirms that the change types, table names, and column family properties resolve against the target instance.

Go to [Configure Author DB Change](../../../database-devops/use-db-devops/create-database-updates/configure-llm-for-database-devops.md) to set up the authoring pipeline, and to [DB Test and Preview step](../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/test-and-preview.md) to configure the validation step.

## Governance for BigTable changesDirect link to heading(governance-for-bigtable-changes)

BigTable has no SQL DDL, so the preview steps cannot emit SQL statements the way they do for a relational instance. For BigTable they surface the change itself instead: the changelog YAML, and the serialized details of each change, including the table, column families, GC rules, row key ranges, and view properties. Apply and rollback flows therefore remain reviewable without a SQL preview, and the same governance surfaces used for relational databases still apply.

### Apply and rollback previewsDirect link to heading(apply-and-rollback-previews)

Two steps generate a preview without modifying data:

Step

What it previews

**Update SQL**

The pending changesets that an apply would run against the BigTable instance.

**Rollback SQL**

The changes that a rollback would run, resolved from the rollback target.

For a BigTable instance, both steps output the changelog YAML and serialized change details rather than SQL text. Reviewers read the operation and its properties directly, for example a `deleteColumnFamily` naming the table and family it removes.

Rollback coverage depends on the changeset. `deleteBigtableTable` and `deleteColumnFamily` are irreversible, so a rollback preview cannot restore the deleted data. Define an explicit `rollback` block on changesets that support one, as shown in the change type examples above.

Go to [Update SQL step](../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/update-sql.md) and [Rollback SQL step](../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/rollback-sql.md) to configure the previews and reference their output in downstream steps.

### Policy evaluation with OPADirect link to heading(policy-evaluation-with-opa)

Because the preview carries structured change data rather than SQL text, OPA policies for BigTable match on the change type and its properties instead of matching SQL with a regular expression. This supports policies such as the following:
- Deny `deleteBigtableTable` or `deleteColumnFamily` against a production instance.
- Require every new column family to declare a `gcRule`, so that data retention is always explicit.
- Restrict `dropBigTableRows` to changesets that specify a bounded row key range.
- Cap the number of changes in a single changeset.

Go to [Use Rego for Database DevOps steps](../../../database-devops/use-db-devops/governance-and-compliance/using-opa-with-database-devops.md) to create a policy, attach it to a policy set, and evaluate it during a pipeline run.

### Manual approval gatesDirect link to heading(manual-approval-gates)

Place a **Manual Approval** step between the preview step and the apply step so that a reviewer confirms the change before it reaches the instance. The approval message can include the preview step output, which gives approvers the changelog YAML and serialized change details for the pending change.

Go to [Preview SQL with Manual Approval](../../../database-devops/use-db-devops/governance-and-compliance/using-approval-gates-with-harness-ui.md) to build the preview, approval, and apply sequence.

## Next stepsDirect link to heading(next-steps)
- Go to [Apply DB Schema step](../../../database-devops/use-db-devops/deployment-pipeline-configuration/step-types/apply-dbschema-step.md) to apply approved BigTable changesets to an instance.
- Go to [Configure Author DB Change](../../../database-devops/use-db-devops/create-database-updates/configure-llm-for-database-devops.md) to generate BigTable changesets with Harness AI.
- Go to [Use Rego for Database DevOps steps](../../../database-devops/use-db-devops/governance-and-compliance/using-opa-with-database-devops.md) to enforce policies on BigTable changes.

| [Previous IBM DB2](../../../database-devops/setup-db-devops/jdbc-connection-string/set-up-db2-connector.md) | [Next Use Custom Script for Harness Database DevOps](../../../database-devops/setup-db-devops/using-custom-script-for-harness-database-devops.md) |

Last updated 2 months ago

Was this helpful?
```
databaseChangeLog:
 - changeSet:
   id: create-users-table
   author: harness
   changes:
    - createBigtableTable:
      tableName: users
      columnFamilies:
       - name: profile
        gcRule:
         maxAge: 90d
       - name: activity
        gcRule:
         maxNumVersions: 10
   rollback:
    - deleteBigtableTable:
      tableName: users
```
```
databaseChangeLog:
 - changeSet:
   id: create-metrics-table
   author: harness
   changes:
    - createBigtableTable:
      tableName: metrics
      columnFamilies:
       - name: raw
        gcRule:
         intersection:
          - gcRule:
            maxAge: 7d
          - gcRule:
            maxNumVersions: 5
       - name: aggregated
        gcRule:
         union:
          - gcRule:
            maxAge: 365d
          - gcRule:
            maxNumVersions: 1
       - name: labels
```
```
databaseChangeLog:
 - changeSet:
   id: drop-legacy-table
   author: harness
   changes:
    - deleteBigtableTable:
      tableName: legacy_events
```
```
databaseChangeLog:
 - changeSet:
   id: cf-maxage
   author: harness
   changes:
    - createColumnFamily:
      tableName: users
      familyName: sessions
      gcRule:
       maxAge: 7d
   rollback:
    - deleteColumnFamily:
      tableName: users
      familyName: sessions
```
```
databaseChangeLog:
 - changeSet:
   id: cf-basic
   author: harness
   changes:
    - createColumnFamily:
      tableName: users
      familyName: profile
      gcRule:
       maxNumVersions: 3
```
```
databaseChangeLog:
 - changeSet:
   id: cf-union
   author: harness
   changes:
    - createColumnFamily:
      tableName: orders
      familyName: audit_log
      gcRule:
       union:
        - gcRule:
          maxNumVersions: 5
        - gcRule:
          maxAge: 90d
```
```
databaseChangeLog:
 - changeSet:
   id: cf-intersection
   author: harness
   changes:
    - createColumnFamily:
      tableName: products
      familyName: metadata
      gcRule:
       intersection:
        - gcRule:
          maxNumVersions: 2
        - gcRule:
          maxAge: 30d
```
```
databaseChangeLog:
 - changeSet:
   id: cf-no-gc-rule
   author: harness
   changes:
    - createColumnFamily:
      tableName: events
      familyName: raw_data
```
```
databaseChangeLog:
 - changeSet:
   id: 7
   author: harness
   changes:
    - deleteColumnFamily:
      tableName: users
      familyName: legacy_data
```
```
databaseChangeLog:
 - changeSet:
   id: 8
   author: harness
   changes:
    - deleteColumnFamily:
      tableName: events
      familyName: raw_v1

 - changeSet:
   id: 9
   author: harness
   changes:
    - deleteColumnFamily:
      tableName: events
      familyName: raw_v2
```
```
databaseChangeLog:
 - changeSet:
   id: tighten-profile-gc
   author: harness
   changes:
    - modifyColumnFamilyGCRule:
      tableName: users
      familyName: profile
      gcRule:
       maxNumVersions: 1
```
```
databaseChangeLog:
 - changeSet:
   id: extend-raw-retention
   author: harness
   changes:
    - modifyColumnFamilyGCRule:
      tableName: metrics
      familyName: raw
      gcRule:
       maxAge: 365d
```
```
databaseChangeLog:
 - changeSet:
   id: tighten-events-gc
   author: harness
   changes:
    - modifyColumnFamilyGCRule:
      tableName: activity
      familyName: events
      gcRule:
       intersection:
        - gcRule:
          maxAge: 30d
        - gcRule:
          maxNumVersions: 3
```
```
databaseChangeLog:
 - changeSet:
   id: drop-test-rows
   author: harness
   changes:
    - dropBigTableRows:
      tableName: users
      rowKeyPrefix: "test#"
```
```
databaseChangeLog:
 - changeSet:
   id: drop-archived-rows
   author: harness
   changes:
    - dropBigTableRows:
      tableName: events
      startRowKey: "2023-01-01"
      endRowKey: "2024-01-01"
```
```
databaseChangeLog:
 - changeSet:
   id: enable-change-stream
   author: harness
   changes:
    - modifyChangeStreamConfig:
      tableName: user_events
      changeStreamConfig:
       retentionPeriod: 3d
```
```
databaseChangeLog:
 - changeSet:
   id: extend-change-stream-retention
   author: harness
   changes:
    - modifyChangeStreamConfig:
      tableName: user_events
      changeStreamConfig:
       retentionPeriod: 7d
```
```
databaseChangeLog:
 - changeSet:
   id: create-activity-summary-view
   author: harness
   changes:
    - createBigtableMaterializedView:
      name: user_activity_summary
      query: >
       SELECT _key, profile['user_id'] AS user_id
       FROM user_events
       ORDER BY _key ASC
   rollback:
    - deleteBigtableMaterializedView:
      name: user_activity_summary
```
```
databaseChangeLog:
 - changeSet:
   id: create-protected-summary-view
   author: harness
   changes:
    - createBigtableMaterializedView:
      name: orders_summary
      query: >
       SELECT _key, audit_log['action'] AS action
       FROM orders
      deletionProtection: true
```
```
databaseChangeLog:
 - changeSet:
   id: drop-activity-summary-view
   author: harness
   changes:
    - deleteBigtableMaterializedView:
      name: user_activity_summary
```
```
databaseChangeLog:
 - changeSet:
   id: extend-activity-summary-view
   author: harness
   changes:
    - modifyBigtableMaterializedView:
      name: user_activity_summary
      query: >
       SELECT _key, profile['user_id'] AS user_id,
       activity['event_type'] AS event_type
       FROM user_events
       ORDER BY _key ASC
```
```
databaseChangeLog:
 - changeSet:
   id: unprotect-orders-summary
   author: harness
   changes:
    - modifyBigtableMaterializedView:
      name: orders_summary
      query: >
       SELECT _key, audit_log['action'] AS action
       FROM orders
      deletionProtection: false

 - changeSet:
   id: drop-orders-summary
   author: harness
   changes:
    - deleteBigtableMaterializedView:
      name: orders_summary
```
```
databaseChangeLog:
 - changeSet:
   id: create-activity-view
   author: harness
   changes:
    - createBigtableLogicalView:
      name: recent_activity
      query: >
       SELECT _key, activity['event_type'] AS event_type
       FROM user_events
   rollback:
    - deleteBigtableLogicalView:
      name: recent_activity
```
```
databaseChangeLog:
 - changeSet:
   id: create-audit-view
   author: harness
   changes:
    - createBigtableLogicalView:
      name: orders-audit-view
      query: >
       SELECT _key, audit_log['action'] AS action
       FROM orders
      deletionProtection: true
```
```
databaseChangeLog:
 - changeSet:
   id: drop-activity-view
   author: harness
   changes:
    - deleteBigtableLogicalView:
      name: recent_activity
```
```
databaseChangeLog:
 - changeSet:
   id: extend-activity-view
   author: harness
   changes:
    - modifyBigtableLogicalView:
      name: recent_activity
      query: >
       SELECT _key, activity['event_type'] AS event_type,
       activity['timestamp'] AS timestamp
       FROM user_events
```
```
databaseChangeLog:
 - changeSet:
   id: unprotect-audit-view
   author: harness
   changes:
    - modifyBigtableLogicalView:
      name: orders-audit-view
      query: >
       SELECT _key, audit_log['action'] AS action
       FROM orders
      deletionProtection: false

 - changeSet:
   id: drop-audit-view
   author: harness
   changes:
    - deleteBigtableLogicalView:
      name: orders-audit-view
```
```
databaseChangeLog:
 - changeSet:
   id: create-users
   author: platform-team
   changes:
    - createBigtableTable:
      tableName: users
      columnFamilies:
       - name: profile
        gcRule:
         maxAge: 90d
       - name: activity
        gcRule:
         maxNumVersions: 20
       - name: preferences
        gcRule:
         maxAge: 180d

 - changeSet:
   id: create-session-events
   author: harness
   changes:
    - createBigtableTable:
      tableName: session_events
      columnFamilies:
       - name: events
        gcRule:
         intersection:
          - gcRule:
            maxAge: 30d
          - gcRule:
            maxNumVersions: 5
       - name: metadata
        gcRule:
         maxNumVersions: 1

 - changeSet:
   id: create-feature-flags
   author: platform-team
   changes:
    - createBigtableTable:
      tableName: feature_flags
      columnFamilies:
       - name: flags
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide explains how to connect Harness Database DevOps to Google Cloud BigTable and manage schema changes using declarative YAML changelogs. You will create tables, column families, and garbage collection rules through a Liquibase-based extension purpose-built for BigTable's native gRPC API.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
