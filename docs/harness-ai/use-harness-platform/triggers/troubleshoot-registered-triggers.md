---
title: "troubleshoot-registered-triggers"
path: /harness-ai/use-harness-platform/triggers/troubleshoot-registered-triggers.md
depth: 3
in_degree: 3
out_degree: 3
images_b64: 0
---
### Troubleshoot webhook failuresDirect link to heading(troubleshoot-webhook-failures)

To troubleshoot webhook failures, do the following:
1. Open your Harness pipeline in Pipeline Studio.
2. Select **Triggers**.
3. Select **Trigger Explorer**.
4. Select **Webhook**.
5. In **Enter Event Correlation id**, enter the `eventCorrelationId` value from the cURL response payload.

6. Select **Search**.
Harness returns the following information:
  - **Event Correlation Id**
  - **Trigger Name**
  - **Trigger Status**
  - **Message**
  - **Payload**

#### cURL exampleDirect link to heading(curl-example)

**Sample cURL command**

**Sample response**

In this example, you enter the `eventCorrelationId` value in the **Search** field.
1. Open your Harness pipeline in Pipeline Studio.
2. Select **Triggers**.
3. Select **Trigger Explorer**.
4. Select **Webhook**.
5. In **Enter Event Correlation id**, enter the `data` value from the webhook response payload.

6. Select **Search**.
Harness returns the following information:
  - **Event Correlation Id**
  - **Trigger Name**
  - **Trigger Status**
  - **Message**
  - **Payload**

#### Webhook exampleDirect link to heading(webhook-example)

The pipeline below runs when a repo has a PR.

This example uses the [tweety repo](https://github.com/michaelcretzman/linux_tweet_app).

**Sample pipeline URL**

`https://app.harness.io/ng/account/\<YOUR_ACCOUNT_ID>/cd/orgs/default/projects/CD_Docs/pipelines/tweety/executions?storeType=INLINE`

In this example, you enter the `data` value in the **Search** field.

### Troubleshoot Git event triggersDirect link to heading(troubleshoot-git-event-triggers)

For more troubleshooting information specific to Git event triggers, go to [Trigger pipelines using Git events](../../../harness-ai/use-harness-platform/triggers/triggering-pipelines.md).

| [Previous Webhook triggers reference](../../../harness-ai/use-harness-platform/triggers/triggers-reference.md) | [Next Enforce Authorization RBAC on Custom Triggers](../../../harness-ai/use-harness-platform/triggers/triggers-enforcerbac.md) |

Last updated 1 month ago

Was this helpful?
```bash
~ % curl -X POST -H 'content-type: application/json' --url 'https://app.harness.io/gateway/pipeline/api/webhook/custom/v2?accountIdentifier=<YOUR_ACCOUNT_ID>&orgIdentifier=default&projectIdentifier=CD_Docs&pipelineIdentifier=tweety&triggerIdentifier=Custom' -d '{"sample_key": "sample_value"}'
```
```
{"status":"FAILED","data":{"eventCorrelationId":"64e3e215d2bb844cfab9e155","apiUrl":"https://app.harness.io/gateway/pipeline/api/webhook/triggerExecutionDetails/64e3e215d2bb844cfab9e155?accountIdentifier=<YOUR_ACCOUNT_ID>","uiUrl":"https://app.harness.io/ng/#/account/<YOUR_ACCOUNT_ID>/cd/orgs/default/projects/CD_Docs/deployments?pipelineIdentifier=tweety&page=0","uiSetupUrl":"https://app.harness.io/ng/#/account/<YOUR_ACCOUNT_ID>/cd/orgs/default"}}
```
```
{"status":"FAILED","data":"64e3e5b58cdd8704d75bd99d","metaData":null,"correlationId":"1a75bbef-862c-469e-b8ab-e06dd95e4999"}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can troubleshoot failures of your cURL or webhook initiated triggers in the Harness platform.

After a trigger runs, you can use the **Trigger Explorer** to troubleshoot cURL or webhook initiated failures. For cURL, you enter the `eventCorrelationId` from the response. For webhooks, you enter the `data` value from the webhook response payload.