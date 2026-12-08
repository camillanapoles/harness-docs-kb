---
title: "overview-1"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1.md
depth: 4
in_degree: 15
out_degree: 15
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to open the Add step panel and add a step to a stage
- Which step types are available
- How to use advanced settings on a step, such as timeout, failure handling, conditions, and policy enforcement

## Add a stepDirect link to heading(add-a-step)

To open the **Add step** panel in the visual editor, select **Add \+** in the stage card on the canvas. The panel lists the available steps. Use **Find steps** to search by name, or select a category on the left:
- **All**: every available step.
- **Builds**, **Deploy**, **Infrastructure**, and **Security**: steps grouped by purpose.
- **User managed** and **AI Agents**: custom steps under **Custom**.

The **All** category lists the full catalog across more than one page. Use the page controls at the bottom of the panel, or **Find steps**, to move through the list. The catalog includes, for example, deployment steps for Kubernetes, Helm, ECS, and Tanzu Application Service, ticketing steps such as **Jira Create Issue** and **ServiceNow Create Ticket**, and security scan steps such as **Bandit Security Scan**, **Grype Security Scan**, and **Semgrep Security Scan**. Steps that are AI agents appear in the catalog and under **AI Agents**.

In the YAML editor, select the **Add step** link under a stage or step group to open the same panel.

## Step typesDirect link to heading(step-types)

The following core step types are available in every stage. Go to [Step YAML reference](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) and [Step library](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/steps.md) for the YAML properties of these steps and the full catalog of prebuilt steps.

Step

Description

**Serial group**

Organizes steps that run sequentially inside a named container

**Parallel group**

Runs multiple steps simultaneously

**Run**

Executes a shell script on a delegate or remote host

**Run test**

Runs test scripts and captures results for test reporting

**Queue**

Controls concurrency by queuing pipeline executions

**Background**

Runs a service in the background for other steps to use, for example, a database or mock server

**Approval**

Pauses execution and waits for a user to approve before continuing

**Barrier**

Synchronization point that holds parallel stages or steps until all reach the barrier

**Action**

Runs a GitHub Action within your pipeline

Go to [Group](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/group.md) and [Parallel](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/parallel.md) for the details of **Serial group** and **Parallel group**.

Go to [Approvals](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals.md) and [Ticketing](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing.md) for the Jira and ServiceNow steps.
* * *

## Advanced settingsDirect link to heading(advanced-settings)

To open a step, select it on the canvas. The **Edit step** panel includes sections such as **Outputs**, **Reports**, **Container**, and **Advanced**. The **Advanced** section exposes the following settings: **Timeout duration**, **On failure**, **Strategy**, **Conditional execution**, and **Policy enforcement**. The first four work the same way as their stage-level equivalents. Go to [Execution controls](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls.md) to review how each control works.

### TimeoutDirect link to heading(timeout)

Maximum time a step is allowed to run before Harness terminates it. Default is `2h`. Go to [Timeout](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/timeout.md) to set the duration.

### On failureDirect link to heading(on-failure)

Defines what Harness does if the step fails. Same list format and action options as stage-level on failure. Go to [On failure](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to review the failure types and actions.

### StrategyDirect link to heading(strategy)

Loops the step multiple times using a for loop, while loop, or matrix. Same syntax as stage-level strategy. Go to [Strategy](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to configure each looping option, and go to [Concurrency](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/concurrency.md) to limit how many iterations run at the same time.

### Conditional executionDirect link to heading(conditional-execution)

Skips the step based on a JEXL condition evaluated at runtime. Go to [Conditional execution](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md) to write the condition.

### Policy enforcementDirect link to heading(policy-enforcement)

Select **Add** under **Policy enforcement** to attach the policy sets that Harness evaluates after the step completes. Go to [Policy enforcement](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/policy-enforcement.md) to add policy sets to a step, and go to [Harness Policy As Code overview](../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md) to learn about policy sets.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Group](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/group.md) to organize steps sequentially.
- Go to [Parallel](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/parallel.md) to run steps simultaneously.
- Go to [Strategy](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to loop a step across values.
- Go to [On failure](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to handle step-level failures.
- Go to [Conditional execution](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md) to skip steps conditionally.
- Go to [Policy enforcement](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/policy-enforcement.md) to evaluate policy sets after a step completes.
- Go to [Step YAML reference](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) for the YAML properties and examples of each step type.
- Go to [Step library](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/steps.md) to browse the prebuilt step templates.

| [Previous Stage YAML reference](../../../../harness-platform/new-experience/harness-pipelines/overview/overview/stages.md) | [Next Group](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/group.md) |

Last updated 4 days ago

Was this helpful?
```
steps:
 - name: build
  id: build
  timeout: 10m
  run:
   script: make build
```
```
steps:
 - name: deploy
  id: deploy
  on-failure:
   - errors:
     - all
    action: ignore
  run:
   script: ./deploy.sh
```
```
steps:
 - name: test
  id: test
  strategy:
   matrix:
    env:
     - staging
     - production
  run:
   script: ./test.sh ${{ matrix.env }}
```
```
steps:
 - name: notify
  id: notify
  if: <+OnPipelineSuccess>
  run:
   script: ./notify.sh
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A **step** is the individual unit of work within a stage. Steps run in the order they are defined. You can group steps, run them in parallel, or loop over them using strategies.