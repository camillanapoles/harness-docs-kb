---
title: "parallel"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/parallel.md
depth: 5
in_degree: 3
out_degree: 9
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How a Parallel step group runs multiple steps simultaneously to reduce wall-clock time
- How to apply timeout, on-failure, strategy, and conditional execution to the group as a unit
- How failure of one step in the group affects the rest
* * *

## YAMLDirect link to heading(yaml)

```
stages:
 - name: build
  id: build
  steps:
   - name: parallel-group
    id: parallel_group
    parallel:
     steps:
      - name: task-a
       id: task_a
       run:
        script: ./task-a.sh
      - name: task-b
       id: task_b
       run:
        script: ./task-b.sh
```
All steps inside `parallel.steps` start at the same time. The group completes when all steps finish. If any step fails, the group's on-failure rule applies.
* * *

## Advanced settingsDirect link to heading(advanced-settings)

The parallel group supports all step-level advanced settings. These apply to the group as a whole. The default timeout is `2h`. Go to [Execution controls](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls.md) to review how each control works.

### TimeoutDirect link to heading(timeout)

Terminates the entire group if it exceeds the specified duration. When a group times out, it is marked as **Expired**. Go to [Timeout](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/timeout.md) to set the duration.

### On failureDirect link to heading(on-failure)

Controls what happens when any step inside the group fails. Go to [On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to review the failure types and actions.

### StrategyDirect link to heading(strategy)

Loops the entire group using a matrix, for, or while strategy. Each iteration runs all steps in parallel. Go to [Strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to configure each looping option, and go to [Concurrency](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/concurrency.md) to limit how many iterations run at the same time.

### Conditional executionDirect link to heading(conditional-execution)

Skips the entire group based on a JEXL condition. Go to [Conditional execution](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md) to write the condition.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Steps overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review step types and common advanced settings.
- Go to [Group](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/group.md) to run steps sequentially inside a named container.
- Go to [On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to configure failure handling.
- Go to [Strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to loop a group across values.
- Go to [Execution controls](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls.md) to review every control that you can set on a stage or step.

| [Previous Group](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/group.md) | [Next Approvals](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals.md) |

Last updated 5 days ago

Was this helpful?
```
- name: parallel-group
 id: parallel_group
 timeout: 20m
 parallel:
  steps:
   - name: task-a
    id: task_a
    run:
     script: ./task-a.sh
   - name: task-b
    id: task_b
    run:
     script: ./task-b.sh
```
```
- name: parallel-group
 id: parallel_group
 on-failure:
  - errors:
    - all
   action: ignore
 parallel:
  steps:
   - name: task-a
    id: task_a
    run:
     script: ./task-a.sh
   - name: task-b
    id: task_b
    run:
     script: ./task-b.sh
```
```
- name: parallel-group
 id: parallel_group
 strategy:
  matrix:
   env:
    - staging
    - production
 parallel:
  steps:
   - name: smoke-test
    id: smoke_test
    run:
     script: ./smoke.sh ${{ matrix.env }}
   - name: api-test
    id: api_test
    run:
     script: ./api-test.sh ${{ matrix.env }}
```
```
- name: parallel-group
 id: parallel_group
 if: <+OnPipelineSuccess>
 parallel:
  steps:
   - name: notify-slack
    id: notify_slack
    run:
     script: ./notify-slack.sh
   - name: notify-email
    id: notify_email
    run:
     script: ./notify-email.sh
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A **Parallel** step group runs all its steps at the same time. Use it to speed up your pipeline when steps do not depend on each other, for example, running tests against multiple environments simultaneously.