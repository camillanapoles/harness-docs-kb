---
title: "timeout"
path: /harness-platform/new-experience/harness-pipelines/overview/execution-controls/timeout.md
depth: 5
in_degree: 7
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to set a maximum run time for a stage or step using the `timeout` key
- What duration formats are accepted
- How a timed-out stage is marked and how to handle timeouts using on-failure rules
* * *

## YAMLDirect link to heading(yaml)

Use the `timeout` key on the stage:

```
stages:
 - name: build
  id: build
  timeout: 30m
  steps:
   - name: compile
    id: compile
    run:
     script: make build
```
* * *

## Duration formatDirect link to heading(duration-format)

Format

Example

Equivalent

Seconds

`90s`

1 minute 30 seconds

Minutes

`30m`

30 minutes

Hours

`2h`

2 hours

Days

`1d`

24 hours

Combined

`1h 30m`

1 hour 30 minutes
* * *

## BehaviorDirect link to heading(behavior)
- When a stage times out, it is marked as **Expired** and the pipeline is stopped.
- You can configure [On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) with `errors: [timeout]` to handle timeouts specifically, for example to retry the stage.
- Individual steps can also have their own timeouts. If a step times out before the stage timeout is reached, the step expires first.

Set timeouts conservatively. A stage with no timeout \(or `24h`\) can hold up the pipeline for a full day if it hangs on a network call or a waiting step.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to configure retry or abort behavior when a timeout occurs.
- Go to [Pipelines overview](../../../../../harness-platform/new-experience/harness-pipelines/overview.md) to review the pipeline model.

| [Previous Conditional execution](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md) | [Next Policy enforcement](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/policy-enforcement.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Timeout duration** sets the maximum time a stage or step is allowed to run. If it is still running when the timeout expires, Harness terminates it and marks it as Expired. The default for stages is `24h`.