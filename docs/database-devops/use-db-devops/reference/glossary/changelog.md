---
title: "changelog"
path: /database-devops/use-db-devops/reference/glossary/changelog.md
depth: 4
in_degree: 5
out_degree: 4
images_b64: 0
---
### What will you learnDirect link to heading(what-will-you-learn)

A **changelog** in Harness Database DevOps, is a version-controlled text file that defines how a database schema should evolve over time. It consists of a sequence of **changesets**, each describing a specific change \(e.g., creating tables, modifying indexes, or adding constraints\).

Harness uses changelogs to apply schema changes in a controlled, traceable, and CI/CD-friendly manner. By tracking every schema update in a changelog, teams can roll changes forward or backward confidently and align schema versioning with application releases.

### How changelog worksDirect link to heading(how-changelog-works)

When running a harness apply step Harness will download your changelog, and run various commands to apply any pending changes to your database, and confirm which have already been applied. E.g. for a liquibase-based changelog we will execute the liquibase 'update' command using liquibase It checks each changeset to determine whether it has been applied by consulting the `DATABASECHANGELOG` table. If the changeset is new, it is executed. Otherwise, it is skipped unless attributes like `runAlways` or `runOnChange` are set. This mechanism ensures that schema changes are applied only once, preventing duplicate updates and maintaining a consistent database state across environments.

### Changelog structureDirect link to heading(changelog-structure)

Changelogs can include:
- One or more **changesets**
- Global **preconditions** that determine whether deployment should proceed
- **Include** or **includeAll** tags to modularize logic
- Environment-aware logic using **contexts** and **labels**

This flexibility allows teams to scale schema management across teams, microservices, and lifecycle stages.

#### Example YAML changelogDirect link to heading(example-yaml-changelog)

```
databaseChangeLog:
 - preConditions:
   - dbms:
     type: postgresql
 - include:
   file: changesets/user-schema.yaml
 - include:
   file: changesets/order-schema.yaml
```
### Runtime behavior and execution flowDirect link to heading(runtime-behavior-and-execution-flow)

When a changelog is executed:
- Liquibase detects format by file extension and header.
- Global preconditions are validated.
- If passed, Liquibase processes changesets in sequence.
- Each executed changeset is recorded in the DATABASECHANGELOG table.
- Each changesets are tracked using the unique combination of
 - id
 - author
 - changelog file name
 - file path

This ensures no duplicate application of schema changes.

### Best practicesDirect link to heading(best-practices)

Follow these practices to keep your changelogs reliable and maintainable:
- Keep each changeset atomic \(one logical change per changeset\).
- Use include or includeAll for modularization and team collaboration.
- Use labels to provide additional context to users about a change, for example the ticket number associated with the change.
- Adopt a consistent naming convention for changelog files and directories.
- Review rollback behavior and use rollback blocks where applicable.

### ConclusionDirect link to heading(conclusion)

A changelog is the backbone of database versioning in Harness Database DevOps. It enables consistent, traceable, and auditable deployment of schema changes across environments. Whether you author changelogs in SQL, YAML, XML, or JSON, the changelog structure is designed to support your team’s collaboration, CI/CD automation, and rollback safety at scale.

### Next stepsDirect link to heading(next-steps)

The following resources provide information about related database change management concepts:
- Learn about [Changesets](../../../../database-devops/use-db-devops/reference/glossary/changeset.md) to understand how individual database changes are defined and managed.
- Explore [Contexts](../../../../database-devops/use-db-devops/reference/glossary/context.md) to understand how to control changeset execution across environments.

### FAQDirect link to heading(faq)

#### 1. What is a changelog in Harness Database DevOps?Direct link to heading(id-1.-what-is-a-changelog-in-harness-database-devops)

A changelog is a text-based file that sequentially lists database changes in the form of changesets. It acts as a source of truth for versioning and deployment of database schema updates.

#### 2. Can I include other changelogs inside a main changelog?Direct link to heading(id-2.-can-i-include-other-changelogs-inside-a-main-changelog)

Yes, using the [`include` or `includeAll`](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/build-a-changelog.md) tags. This modular approach supports better collaboration, parallel development, and reusability of schema definitions.

#### 3. What happens when I run the Harness apply step?Direct link to heading(id-3.-what-happens-when-i-run-the-harness-apply-step)

Liquibase parses the changelog, evaluates global preconditions, and then applies new changesets to the target database. Previously applied changesets are skipped.

#### 4. Where is changelog execution history stored?Direct link to heading(id-4.-where-is-changelog-execution-history-stored)

Harness Database DevOps records applied changesets in the `DATABASECHANGELOG` table. From version 4.27.0 onwards, it also logs metadata in the `DATABASECHANGELOGHISTORY` table.

#### 5. What happens if I am using Liquibase, how can I convert my Liquibase changelog to a Harness changelog?Direct link to heading(id-5.-what-happens-if-i-am-using-liquibase-how-can-i-convert-my-liquibase-changelog-to-a-harness-change)

Harness's changelog is compatible to open source liquibase. Point Harness at your existing changelog

#### 6. What happens if I am using Flyway, how can I convert my Flyway changelog to a Harness changelog?Direct link to heading(id-6.-what-happens-if-i-am-using-flyway-how-can-i-convert-my-flyway-changelog-to-a-harness-changelog)

Flyway changelogs are typically directories of SQL files to run in alphabetical order. Go to [Build a changelog](../../../../database-devops/use-db-devops/changelogs-and-schema-changes/liquibase/build-a-changelog.md) to point Harness at this directory. For example, if your Flyway changelog is in a directory called `sql`, you can use the `includeAll` tag, which can do this:

| [Previous Glossary](../../../../database-devops/use-db-devops/reference/glossary.md) | [Next Changeset](../../../../database-devops/use-db-devops/reference/glossary/changeset.md) |

Last updated 2 months ago

Was this helpful?
```
databaseChangeLog:
 includeAll:
 path: sql
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.