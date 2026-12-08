---
title: "delegate-executions-api"
path: /harness-platform/new-experience/harness-platform-resources/delegates/delegate-executions-api.md
depth: 4
in_degree: 2
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to , including each possible status value.
- Understand the on which executions the API can return, including the retention window.

## Before you beginDirect link to heading(before-you-begin)
- Contact Harness Support to enable `PL_ENABLE_DELEGATE_EXECUTIONS_API` on your account. The flag is not self-serve.
- The API only works for stages that ran on Delegate 3.x. Stages that ran on the classic \(1.x\) delegate are not supported.

## Use the API endpointDirect link to heading(use-the-api-endpoint)

**Endpoint**

**Request parameters**

The request body is a JSON array of up to 100 execution ID strings.

Parameter

Required

Description

`accountIdentifier`

Yes

Your Harness account identifier, passed as a query parameter.

Request body

A JSON array of up to 100 CI stage execution IDs, not pipeline execution IDs.

Pass the **stage execution ID** of the CI stage, not the pipeline execution ID. Passing a pipeline execution ID returns `NOT_FOUND` for that entry.

**Example request**

**Find a stage execution ID**

The delegate executions API requires a CI stage execution ID, not a pipeline execution ID.

To find the stage execution ID, use one of the following approaches:
- Call `GET /pipelines/execution/v2/{planExecutionId}` for the pipeline execution.
- In the response, check `data.pipelineExecutionSummary.layoutNodeMap` for the stage by name, and take its `nodeExecutionId`. This value is the stage execution ID.
- If you already know the stage node ID, go directly to `data.pipelineExecutionSummary.layoutNodeMap['<STAGE_NODE_ID>'].nodeExecutionId`.

## Response formatDirect link to heading(response-format)

The endpoint returns a map of each execution ID to a status.

Status

Meaning

`ASSIGNED`

A delegate was assigned. Delegate details are filled in: ID, name, hostname, delegate group identifier, and owner.

`QUEUED`

The record is active, but no delegate has picked it up yet.

`TIMED_OUT`

The record was closed without a delegate ever being assigned.

`NOT_FOUND`

No record exists for that ID.

If `PL_ENABLE_DELEGATE_EXECUTIONS_API` is not enabled for your account, the endpoint returns an `InvalidRequestException` indicating the API is not enabled.

## LimitationsDirect link to heading(limitations)
- **Delegate 3.x only**: The API only works for Delegate 3.x stage executions. Classic \(1.x\) delegate executions are not supported.
- **Stage execution ID, not pipeline execution ID**: Pass the CI stage execution ID. A pipeline execution ID returns `NOT_FOUND`.
- **One day retention**: Execution records are retained for approximately 24 hours after a stage finishes cleanup. Querying an execution older than that returns `NOT_FOUND`.

## TroubleshootingDirect link to heading(troubleshooting)

The API returns NOT\_FOUND for an execution that ran on Delegate 3.x

Check the following:
- You passed the CI stage execution ID, not the pipeline execution ID.
- The stage ran on Delegate 3.x, not the classic delegate.
- The stage finished within the last 24 hours. Records older than that are removed.
- `PL_ENABLE_DELEGATE_EXECUTIONS_API` is enabled for your account.

If the issue persists, run a new pipeline on Delegate 3.x and query the API with its stage execution ID to confirm the flag and endpoint are working for your account.

## Next stepsDirect link to heading(next-steps)
- [Overview](../../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md): Learn about the Delegate 3.x execution model and how stage executions map to delegate tasks.
- [Feature Parity](../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md): Review the current support matrix for Delegate 3.x.

| [Previous OpenTelemetry Observability](../../../../harness-platform/new-experience/harness-platform-resources/delegates/configure-opentelemetry-observability.md) | [Next Disaster Recovery Strategy](../../../../harness-platform/new-experience/harness-platform-resources/delegates/disaster-recovery-strategy.md) |

Last updated 11 days ago

Was this helpful?
```
POST /gateway/ng/api/delegate-executions?accountIdentifier={accountIdentifier}
```
```
["<STAGE_EXECUTION_ID_1>", "<STAGE_EXECUTION_ID_2>"]
```
```bash
curl --location 'https://<HOST>/gateway/ng/api/delegate-executions?accountIdentifier=<ACCOUNT_ID>' \
--header 'Content-Type: application/json' \
--header 'x-api-key: <PAT_OR_SAT>' \
--data '["<STAGE_EXECUTION_ID_1>", "<STAGE_EXECUTION_ID_2>"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This feature is in Beta and requires enablement. [View all early access features.](../../../../release-notes/features.md)

**CLOSED BETA**

Delegate 3.x is in closed beta and available to selected users only. The product team determines access based on supported use cases. Go to [Feature Parity](../../../../harness-platform/new-experience/harness-platform-resources/delegates/feature-parity.md) for the latest details.

The delegate executions API reports whether a delegate was assigned to a Delegate 3.x stage execution. Use it to check the delegate assignment status for one or more stage executions.