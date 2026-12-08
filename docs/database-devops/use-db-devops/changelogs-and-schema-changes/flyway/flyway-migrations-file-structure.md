---
title: "Relative path to your migration files"
path: /database-devops/use-db-devops/changelogs-and-schema-changes/flyway/flyway-migrations-file-structure.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
# Relative path to your migration files
locations = ["filesystem:migrations"]

# Default schema used for tracking metadata
defaultSchema = "public"

# (Optional) Naming validation
validateMigrationNaming = true

# (Optional) Disable clean operations in production
cleanDisabled = true
```
```
[environments.dev]
url = "jdbc:postgresql://dev-db/app"
user = "app_user"
password = "password123"

[environments.qa]
url = "jdbc:postgresql://qa-db/app"
user = "qa_user"
password = "securepass"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Flyway provides a versioned, convention-driven approach to managing database schema changes. When paired with Harness Database DevOps, Flyway migrations become fully automated, GitOps-driven, and Kubernetes-native. This guide walks you through how to structure your migration files, configure the flyway.toml manifest, and prepare your repository for seamless deployments.

### Flyway migration file structureDirect link to heading(flyway-migration-file-structure)

A typical Flyway-compatible repository looks like this:

```
.
├── migrations/
│ ├── V1__init.sql
│ ├── V2__create_users.sql
│ ├── V3__add_orders_table.sql
│ └── U1__revert_init.sql
│ └── U2__drop_users.sql
├── flyway.toml
└── README.md
```
Recommended naming conventions:
1. `migrations/` as the folder root.
2. `flyway.toml` placed at the top level.
3. Semantic versioning \(V1, V2, V3…\) to maintain predictable ordering.

### Create versioned migration filesDirect link to heading(create-versioned-migration-files)

Flyway processes migrations based on its naming convention:

#### 1. Versioned migrationsDirect link to heading(id-1.-versioned-migrations)

Executed once and never modified.

Examples:
1. `V1__init.sql`
2. `V2__add_users_table.sql`
3. `V3__add_indexes.sql`

Each file contains SQL statements meant to evolve your schema:

#### 2. Undo migrationsDirect link to heading(id-2.-undo-migrations)

Flyway supports a special class of migrations known as Undo Migrations, which use the `U<version>__<description>.sql` naming pattern.

Undo migrations allow you to reverse the effects of a corresponding versioned migration. For example:

**Forward Migration**

**Undo Migration**

**Purpose**

`V1__init.sql`

`U1__revert_init.sql`

Rolls back schema objects created in V1

`V2__create_users.sql`

`U2__drop_users.sql`

Removes objects introduced in V2

Undo migrations are executed when you run the 'DB Schema Rollback' step in your pipeline. This allows for more controlled rollback than relying solely on backups or manual scripts.

#### 3. Create the flyway.toml configuration file \(optional\)Direct link to heading(id-3.-create-the-flyway.toml-configuration-file-optional)

The `flyway.toml` file defines how Flyway connects to your database and manages migrations.

A basic configuration looks like this:

You can also define dynamic configurations using profiles. For example:

**NOTE**

These environments are not used directly by Harness \(Harness uses its own JDBC connectors\). The `flyway.toml` is primarily for local testing or CI pipelines that run Flyway commands outside of Harness. Go to [Use Flyway placeholders with substitution properties](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/flyway/subs-properties-in-flyway.md) to configure those properties.

### Best practices to create migrations filesDirect link to heading(best-practices-to-create-migrations-files)

Some best practices to follow when creating Flyway migrations:
1. Maintain Immutable Versioned Migrations Never modify an existing V1\_\_\*.sql file. If you need to correct a change: Create a new version file, e.g., `V4__fix_users_column.sql`.
2. Keep Migrations Small and Incremental. Smaller files ensure better readability and reduce risk during execution.
3. Enable naming validation in flyway.toml to enforce team-wide consistency: `validateMigrationNaming = true`
4. Use a Single Source of Truth. All schema changes must originate in Git, not from manual DB edits. Harness will ensure schema consistency across environments.

### Next stepsDirect link to heading(next-steps)
- Go to [Use Flyway placeholders with substitution properties](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/flyway/subs-properties-in-flyway.md) to parameterize migrations and apply resolved SQL.
- Go to [Build a Changelog](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/build-a-changelog.md) to learn how to generate changelogs for SQL databases.

| [Previous Flyway](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/flyway.md) | [Next Use Flyway Placeholders with Substitution Properties](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/flyway/subs-properties-in-flyway.md) |

Last updated 2 months ago

Was this helpful?
```
V<version>__<description>.sql
```
```
-- V2__create_users.sql
CREATE TABLE users (
id SERIAL PRIMARY KEY,
username VARCHAR(200) NOT NULL UNIQUE,
created_at TIMESTAMP DEFAULT NOW()
);
```
```
U001__revert_init.sql
U002__remove_users_table.sql
```
```
[flyway]