---
title: "group"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/group.md
depth: 5
in_degree: 6
out_degree: 8
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How a Group step organizes child steps into a named sequential container
- How to apply timeout, on-failure, strategy, and conditional execution to a group as a unit
- How the group's overall status reflects the outcome of its child steps
* * *

## YAMLDirect link to heading(yaml)

```
stages:
 - name: build
  id: build
  steps:
   - name: setup-and-compile
    id: setup_and_compile
    group:
     steps:
      - name: install-deps
       id: install_deps
       run:
        script: npm install
      - name: compile
       id: compile
       run:
        script: npm run build
```
Steps inside `group.steps` run in order. The group completes when all steps finish, or stops early if a step fails \(subject to on-failure rules on the group\).
* * *

## Advanced settingsDirect link to heading(advanced-settings)

The group supports all step-level advanced settings. These apply to the group as a whole, not to individual steps inside it. The default step group timeout is `2h`. Go to [Execution controls](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls.md) to review how each control works.

### TimeoutDirect link to heading(timeout)

Terminates the entire group if it exceeds the specified duration. When a group times out, it is marked as **Expired**. Go to [Timeout](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/timeout.md) to set the duration.

### On failureDirect link to heading(on-failure)

Controls what happens when any step inside the group fails. Go to [On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to review the failure types and actions.

### StrategyDirect link to heading(strategy)

Loops the entire group using a matrix, for, or while strategy. Each iteration runs all steps in the group. Go to [Strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to configure each looping option, and go to [Concurrency](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/concurrency.md) to limit how many iterations run at the same time.

### Conditional executionDirect link to heading(conditional-execution)

Skips the entire group based on a JEXL condition. Go to [Conditional execution](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md) to write the condition.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Steps overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review step types and common advanced settings.
- Go to [On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to configure failure handling.
- Go to [Strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to loop a group across values.
- Go to [Conditional execution](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md) to skip a group based on a condition.

| [Previous Steps](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) | [Next Parallel](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/parallel.md) |

Last updated 5 days ago

Was this helpful?
```
- name: setup-and-compile
 id: setup_and_compile
 timeout: 15m
 group:
  steps:
   - name: install-deps
    id: install_deps
    run:
     script: npm install
   - name: compile
    id: compile
    run:
     script: npm run build
```
```
- name: deploy-group
 id: deploy_group
 on-failure:
  - errors:
    - all
   action: ignore
 group:
  steps:
   - name: pre-check
    id: pre_check
    run:
     script: ./pre-check.sh
   - name: deploy
    id: deploy
    run:
     script: ./deploy.sh
```
```
- name: test-env
 id: test_env
 strategy:
  matrix:
   env:
    - staging
    - production
 group:
  steps:
   - name: seed
    id: seed
    run:
     script: ./seed.sh ${{ matrix.env }}
   - name: test
    id: test
    run:
     script: ./test.sh ${{ matrix.env }}
```
```
- name: prod-checks
 id: prod_checks
 if: <+OnPipelineSuccess>
 group:
  steps:
   - name: smoke-test
    id: smoke_test
    run:
     script: ./smoke-test.sh
   - name: notify
    id: notify
    run:
     script: ./notify.sh
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A **Group** \(Serial step group\) is a named container that runs its steps sequentially. Use a group to:
- Organize related steps under a single name for clarity in the execution view
- Apply a shared timeout, on-failure rule, or strategy to a set of steps as a unit
- Reference the group's overall status in downstream conditions