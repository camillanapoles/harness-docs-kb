---
title: "rollback-matrix-deployments"
path: /database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/rollback-matrix-deployments.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Database schema and instances:** You need a configured database schema and one instance for each database you want to update. To configure database connectors, go to [Set up connectors](../../../../database-devops/setup-db-devops/jdbc-connection-string/set-up-connectors.md).
- **Kubernetes connector:** You need a Kubernetes connector for the step group infrastructure. The delegate must be able to reach the databases.
- **Rollback definitions:** Each changeset must have a rollback definition \(for example, a `rollback:` block in a Liquibase changelog\). To review rollback script patterns, go to [Automatic and custom rollbacks](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/automatic-and-custom-rollback.md).
- **Rollback tags:** The Apply Schema step produces a `preStartTag` output for each instance. To understand how tags are created and accessed, go to [Use rollback tags with Apply Schema step](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/using-rollback-tags.md).
* * *

### Add the apply stageDirect link to heading(add-the-apply-stage)

Create a Custom stage with a matrix strategy over the instance identifiers. Add a step group that contains a DB Schema Apply step. Set `dbInstance` to the matrix value.

Keep the step group identifier \(`sg`\) and step identifier \(`apply`\) consistent. The rollback stage references them by name.

### Add the rollback stageDirect link to heading(add-the-rollback-stage)

Add a second Custom stage after the apply stage. The rollback stage requires:
- The **same matrix, in the same order** as the apply stage.
- A **conditional execution** that determines when the stage runs.
- A DB Schema Rollback step whose `tag` is the `preStartTag` of the matching apply iteration.

Select a rollback approach based on how you want to handle the instances that succeeded.

This approach reverts every instance to its pre-deployment state, including instances that were updated successfully. Use this when you need all instances on the same schema version after a failure.

The `pipelineStatus: Failure` condition runs this stage if any earlier stage in the pipeline failed. This is the simplest option.

To run the rollback only when the apply stage specifically failed \(and not when other stages fail\), use a condition that checks the apply stage status:

Use this alternative when the pipeline has other stages whose failure should not trigger the rollback.

This approach reverts only the instances that failed. Instances that updated successfully keep the new version. Use this when your application tolerates mixed schema versions across instances.

The condition is evaluated separately for each iteration. `<+strategy.iteration>` resolves to the iteration index, so iteration 2 checks the status of `apply_2`. Set `pipelineStatus: All` so the stage evaluates even when an earlier stage failed.

**Keep both matrices in the same order**

The index in `<+strategy.iteration>` links each rollback iteration to the matching apply iteration. If you reorder or edit one matrix list, change the other the same way. A mismatch causes an instance to rollback to another instance's tag.

**Use a separate stage for rollback**

Configure the rollback as a separate pipeline stage. Do not add a conditional DB Schema Rollback step or a conditional step group inside the apply stage.
* * *

## How the tag expression resolvesDirect link to heading(how-the-tag-expression-resolves)

A stage-level matrix creates one stage per combination. The stage identifier receives an index suffix that corresponds to the position in the matrix list: `apply_0`, `apply_1`, `apply_2`. The step group and step inside each iteration keep their original identifiers.

The following table shows how each rollback iteration resolves to the correct apply stage and its `preStartTag`:

Rollback iteration

`<+matrix.instance>`

`<+strategy.iteration>`

Resolved tag source

`inst_a`

`0`

`pipeline.stages.apply_0...output.preStartTag`

`inst_b`

`1`

`pipeline.stages.apply_1...output.preStartTag`

`inst_c`

`2`

`pipeline.stages.apply_2...output.preStartTag`
* * *

### Expected resultsDirect link to heading(expected-results)

The following tables show the expected pipeline behavior when `inst_a` and `inst_b` succeed and `inst_c` fails on its second changeset.

Stage

Result

`apply_0` \(`inst_a`\)

Success

`apply_1` \(`inst_b`\)

`apply_2` \(`inst_c`\)

Failed

`rollback_all_0` \(`inst_a`\)

Success. Rolled back to the pre-deployment tag.

`rollback_all_1` \(`inst_b`\)

`rollback_all_2` \(`inst_c`\)

Success. Partially applied changes are reverted.

After the rollback, all instances are on the same schema version \(the version before the deployment\). The overall pipeline status is **Failed** because the apply stage failed. The success of the rollback stage does not change that status.

`rollback_failed_0` \(`inst_a`\)

Skipped. `inst_a` keeps the new version.

`rollback_failed_1` \(`inst_b`\)

Skipped. `inst_b` keeps the new version.

`rollback_failed_2` \(`inst_c`\)

After the rollback, `inst_a` and `inst_b` are on the new version, and `inst_c` is on the old version. The overall pipeline status is **Failed** because an apply iteration failed. The success of the rollback stage does not change that status.
* * *

### Choose a rollback approachDirect link to heading(choose-a-rollback-approach)

Use the following comparison to decide which rollback approach fits your deployment requirements.

Rollback all

Rollback only failed

Healthy instances after a failure

Reverted to the pre-deployment tag

Keep the new version

Failed instances after a failure

Reverted

Fleet state after the pipeline

Uniform \(all on the old version\)

Mixed \(old and new versions\)

Rollback stage condition

The apply stage failed anywhere

The specific apply iteration failed
* * *

## LimitationsDirect link to heading(limitations)

Review the following limitations before configuring matrix rollback strategies:
- **Each matrix iteration runs independently.** A failure in one iteration does not prevent other iterations from starting, even with `maxConcurrency: 1`. To review failure handling for Database DevOps steps, go to [Failure strategies in Database DevOps](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/failure-strategies.md).
- **Index-based references.** Stage names use the format `<identifier>_<index>`, not the instance name. The index corresponds to the position of the instance in the matrix list.
- **Tag creation.** If the last changeset already has a tag, `preStartTag` is that existing tag. Otherwise, Harness creates a new tag. To understand tag creation behavior, go to [Use rollback tags with Apply Schema step](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/using-rollback-tags.md).
- **Connectivity errors.** A database connection error during rollback fails that iteration. Re-run the pipeline for the affected instance.
- **Mixed state \(failed-only rollback\).** After a partial failure with the failed-only approach, some instances are on the new version and some on the old version. If your application does not tolerate mixed versions, use the roll-back-all approach.
* * *

## Next stepsDirect link to heading(next-steps)
- To configure other rollback strategies including rollback by tag, count, and specific changeset, go to [Rollback for database schemas](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/rollback-for-database-schemas.md).
- To understand how `preStartTag` values are created and accessed, go to [Use rollback tags with Apply Schema step](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/using-rollback-tags.md).
- To configure failure handling for Database DevOps pipeline steps, go to [Failure strategies in Database DevOps](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/failure-strategies.md)

| [Previous DB DevOps Failure Strategies](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/failure-strategies.md) | [Next Tag Database Changeset](../../../../database-devops/use-db-devops/deployment-pipeline-configuration/rollback-and-failure-strategies/tag-database-changeset.md) |

Last updated 25 days ago

Was this helpful?
apply-stage.yaml

```
- stage:
  name: apply
  identifier: apply
  type: Custom
  spec:
   execution:
    steps:
     - stepGroup:
       name: sg
       identifier: sg
       steps:
        - step:
          type: DBSchemaApply
          name: apply
          identifier: apply
          spec:
           connectorRef: account.harnessImage
           migrationType: Liquibase
           dbSchema: my_schema
           dbInstance: <+matrix.instance>
          timeout: 10m
       stepGroupInfra:
        type: KubernetesDirect
        spec:
         connectorRef: my_k8s_connector
  strategy:
   matrix:
    instance:
     - inst_a
     - inst_b
     - inst_c
    maxConcurrency: 3
```
rollback-all-stage.yaml

```
- stage:
  name: rollback all
  identifier: rollback_all
  type: Custom
  when:
   pipelineStatus: Failure
  spec:
   execution:
    steps:
     - stepGroup:
       name: sg
       identifier: sg
       steps:
        - step:
          type: DBSchemaRollback
          name: rollback
          identifier: rollback
          spec:
           connectorRef: account.harnessImage
           migrationType: Liquibase
           dbSchema: my_schema
           dbInstance: <+matrix.instance>
           tag: <+pipeline.stages.apply_<+strategy.iteration>.spec.execution.steps.sg.steps.apply.output.preStartTag>
          timeout: 10m
       stepGroupInfra:
        type: KubernetesDirect
        spec:
         connectorRef: my_k8s_connector
  strategy:
   matrix:
    instance:
     - inst_a
     - inst_b
     - inst_c
    maxConcurrency: 3
```
```
when:
 pipelineStatus: All
 condition: <+pipeline.stages.apply.status> == "FAILED"
```
rollback-failed-stage.yaml

```
- stage:
  name: rollback failed
  identifier: rollback_failed
  type: Custom
  when:
   pipelineStatus: All
   condition: <+pipeline.stages.apply_<+strategy.iteration>.status> == "FAILED"
  spec:
   execution:
    steps:
     - stepGroup:
       name: sg
       identifier: sg
       steps:
        - step:
          type: DBSchemaRollback
          name: rollback
          identifier: rollback
          spec:
           connectorRef: account.harnessImage
           migrationType: Liquibase
           dbSchema: my_schema
           dbInstance: <+matrix.instance>
           tag: <+pipeline.stages.apply_<+strategy.iteration>.spec.execution.steps.sg.steps.apply.output.preStartTag>
          timeout: 10m
       stepGroupInfra:
        type: KubernetesDirect
        spec:
         connectorRef: my_k8s_connector
  strategy:
   matrix:
    instance:
     - inst_a
     - inst_b
     - inst_c
    maxConcurrency: 3
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When you deploy a schema change to multiple database instances with a matrix looping strategy, one instance can fail while others succeed. You can rollback instances to the state they were in before the deployment started, either by reverting all instances or only the instances that failed.

The pattern uses two stages:
1. An **apply stage** with a matrix strategy that runs a DB Schema Apply step once per instance.
2. A **rollback stage** with the same matrix that runs a DB Schema Rollback step, using the `preStartTag` that the matching apply iteration produced.

Every DB Schema Apply step outputs a `preStartTag`. This tag marks the last changeset of the instance before the update runs. Rolling back to this tag restores the instance to its pre-deployment state. In a matrix, each iteration is a separate instance of the stage, and each one has its own `preStartTag`. The rollback stage reads each tag and rolls the matching instance back.

**Each matrix iteration produces its own tag**

A failed matrix iteration does not stop the other iterations. Every instance is attempted, and every instance produces a `preStartTag`. Whether the rollback stage rolls back only the failed instance or every instance, including those updated successfully, depends on the rollback approach you choose.