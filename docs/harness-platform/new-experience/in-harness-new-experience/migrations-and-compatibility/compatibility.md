---
title: "Before: Classic Experience Pipeline (v0)"
path: /harness-platform/new-experience/in-harness-new-experience/migrations-and-compatibility/compatibility.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
# Before: Classic Experience Pipeline (v0)
pipeline:
name: Build and Test
identifier: build_test
projectIdentifier: my_project
orgIdentifier: default
stages:
  - stage:
name: Build
identifier: build
type: CI
spec:
cloneCodebase: true
execution:
steps:
       - step:
name: Run Tests
identifier: run_tests
type: Run
spec:
command: npm test
```
v1-pipeline.yaml \(Harness New Experience\)

```
# After: Pipeline v1
pipeline:
name: Build and Test
stages:
  - name: Build
steps:
    - name: Run Tests
run: npm test
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness New Experience provides full backwards compatibility with existing Harness Classic Experience resources. All investments in pipelines, services, environments, connectors, secrets, templates, and expressions are protected. Nothing breaks when you upgrade to the New Experience.

**ZERO BREAKING CHANGES**

Harness New Experience is designed as a non-breaking upgrade. Every Classic Experience resource type continues to function exactly as it did before. The New Experience platform adds new capabilities on top of the existing foundation without removing or modifying existing behavior.

### Compatible resourcesDirect link to heading(compatible-resources)

The following table provides a detailed breakdown of compatibility for each resource type. All resources created in Harness Classic Experience are fully operational in the New Experience environment.

Resource Type

Status

Details

Classic Experience Pipelines

Fully compatible

All existing Classic Experience pipelines \(v0 YAML\) run without modification in the New Experience. The pipeline engine supports both v0 and v1 YAML formats simultaneously. No conversion is required.

Services

Service definitions including artifact sources, manifests, config files, and overrides continue to work as-is. Services can be referenced from both v0 and v1 pipelines.

Environments

Environment definitions, environment groups, and environment-level overrides are fully preserved. Infrastructure definitions within environments work without changes.

Infrastructures

Infrastructure definitions for Kubernetes, ECS, serverless, SSH, WinRM, and all other deployment targets are fully compatible. No changes to infrastructure configuration are needed.

Connectors & Secrets

All connector types \(cloud providers, SCMs, artifact registries, monitoring tools\) and secret configurations work without modification. Scope-based access rules are preserved.

Templates

Pipeline templates, stage templates, and step templates created in the Classic Experience continue to work. Templates can be used in both v0 and v1 pipelines.

Expressions

All Harness expressions \(`<+...>` syntax\) are fully supported. The v1 format also introduces a new `${{ }}` expression syntax that can be used alongside the existing format.

### Pipeline converterDirect link to heading(pipeline-converter)

While existing Classic Experience pipelines work without modification, teams that want to take advantage of the v1 YAML format can use the upcoming automatic pipeline converter to transform their configurations.
- **One-click conversion**: Convert a Classic Experience pipeline to v1 format with a single action from the pipeline editor. No manual YAML editing required.
- **Inline transformation**: The converter performs the transformation in place, updating the pipeline YAML while preserving comments and formatting where possible.
- **Preview before applying**: Review the converted YAML in a side-by-side diff view before applying the changes. This allows you to verify the transformation and make manual adjustments if needed.

The converter handles structural changes, field renames, and format simplifications automatically.

**Before: Harness Classic Experience YAML**

**After: Harness New Experience YAML**

**CONVERSION STRATEGY**

Start by converting low-risk pipelines such as `development` and `testing` to build confidence with the v1 format. Once your team is comfortable, convert staging and production pipelines. The converter preserves all execution logic, so pipeline behavior does not change after conversion.

| [Previous Migration Guide](../../../../harness-platform/new-experience/in-harness-new-experience/migrations-and-compatibility/migration.md) | [Next Agents](../../../../harness-platform/new-experience/in-harness-new-experience/agents.md) |

Last updated 5 days ago

Was this helpful?
before-conversion.yaml \(Harness Classic Experience\)

```