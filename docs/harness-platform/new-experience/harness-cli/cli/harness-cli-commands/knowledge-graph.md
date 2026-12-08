---
title: "knowledge-graph"
path: /harness-platform/new-experience/harness-cli/cli/harness-cli-commands/knowledge-graph.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** Go to [Install and upgrade](../../../../../harness-platform/new-experience/harness-cli/cli/overview.md) and [Authenticate](../../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md) to set up the CLI.

## Explore the schemaDirect link to heading(explore-the-schema)

List all entity types in the knowledge graph:

```
harness list kg:type
harness get kg:type platform:project
```
Discover which types support queries and how they relate to each other:

```
harness list kg:queryable_type
harness list kg:related_type platform:project
harness list kg:connection platform:project
```
Here, `platform:project` serves as the `<type_id>`.

## Run HQL queriesDirect link to heading(run-hql-queries)

HQL lets you traverse the entity graph and retrieve structured results from your Harness account.

Run a query:

Validate a query without executing it:

Get a step-by-step explanation of how the query engine will process a query:

Print the full HQL grammar reference:

Run `harness execute hql:grammar` to see the complete HQL syntax, supported entity types, field names, and filter operators.

## Next stepsDirect link to heading(next-steps)
- Go to [Supported resources and actions](../../../../../harness-platform/new-experience/harness-cli/cli/supported-resources-and-actions.md) to view the full Knowledge Graph resource matrix.
- Go to [Global flags and output](../../../../../harness-platform/new-experience/harness-cli/cli/global-flags-and-output-formats.md) to learn about output formats and pagination.

| [Previous Resilience Testing](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/resilience-testing.md) | [Next Feature Management & Experimentation](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/fme.md) |

Last updated 7 days ago

Was this helpful?
```bash
harness execute hql:run --query 'find entity "platform:project" | select { * } | limit 10'
```
```bash
harness execute hql:validate --query 'find entity "platform:project" | select { * } | limit 10'
```
```bash
harness execute hql:explain --query 'find entity "platform:project" | select { * } | limit 10'
```
```
harness execute hql:grammar
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the Harness CLI to explore the Knowledge Graph schema and run HQL \(Harness Query Language\) queries against your Harness entity graph at runtime.

The Knowledge Graph exposes the Harness entity graph schema and provides HQL \(Harness Query Language\), a graph query language for querying entities and their relationships at runtime.