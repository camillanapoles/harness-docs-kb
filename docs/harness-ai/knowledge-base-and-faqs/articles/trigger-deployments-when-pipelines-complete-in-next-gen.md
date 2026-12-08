---
title: "trigger-deployments-when-pipelines-complete-in-next-gen"
path: /harness-ai/knowledge-base-and-faqs/articles/trigger-deployments-when-pipelines-complete-in-next-gen.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Problem StatementDirect link to heading(problem-statement)

How can I trigger deployments or a pipeline after the completion of another pipeline?

### ResolutionDirect link to heading(resolution)

You can trigger Harness Pipeline deployments when specific Harness Pipelines complete their deployments.

For example, you might create a Pipeline to test a deployment in one environment. When it completes its deployment, a Trigger executes a second Pipeline to deploy to your stage environment.

The solution involves automating the triggering of a pipeline upon the successful completion of another pipeline by using custom triggers and webhooks. Here is a breakdown:

#### 1. Create a Custom Trigger in the Target Pipeline:Direct link to heading(id-1-create-a-custom-trigger-in-the-target-pipeline)
- **Target Pipeline:** This is the pipeline that you want to start automatically after the completion of another pipeline \(the source pipeline\).
- **Custom Trigger:** A custom trigger is set up in the target pipeline, which listens for specific events \(like a webhook call\) to start the pipeline. This trigger can be configured to start the pipeline when it receives a specific request or notification.
- **Custom Webhook Trigger** https://developer.harness.io/docs/platform/triggers/custom-trigger-passing-data

#### 2. Add a Webhook Notification in the Source Pipeline:Direct link to heading(id-2-add-a-webhook-notification-in-the-source-pipeline)
- **Source Pipeline:** This is the pipeline that, once it finishes, should trigger the target pipeline.
- **Webhook Notification:** A webhook is a way for an application to send real-time data to other applications. In this case, when the source pipeline finishes, it sends a webhook notification.
- **Passing the Custom Trigger URL:** The webhook notification includes the URL of the custom trigger created in the target pipeline. This URL is the endpoint that the webhook will hit to trigger the target pipeline.
- **Passing Token \(if mandatory\):** Some systems require authentication for security reasons. If the custom trigger requires authentication, you would pass a token as part of the request header in the webhook. This token is often stored as a secret to keep it secure.
- **Webhook Notifications:** https://developer.harness.io/docs/platform/notifications/notifications/configure-notifications\#configure-pipeline-notifications

#### Workflow Summary:Direct link to heading(workflow-summary)
1. **Setup the Custom Trigger:** In the target pipeline, create a custom trigger that listens for a webhook event.
2. **Configure the Source Pipeline:** Add a webhook notification to the source pipeline that will be triggered upon its completion.
3. **Trigger the Target Pipeline:** When the source pipeline finishes, it sends a webhook request to the custom trigger URL of the target pipeline. If required, it includes a secret token for authentication.
4. **Target Pipeline Starts:** The target pipeline starts executing based on the custom trigger's configuration.

This setup ensures that the target pipeline automatically runs after the successful completion of the source pipeline, creating a seamless automation flow between the two pipelines.

| [Previous Harness ServiceNow connector using OIDC Refresh Token](../../../harness-ai/knowledge-base-and-faqs/articles/snow-connector-oidc-refresh-token.md) | [Next Platform FAQs](../../../harness-ai/knowledge-base-and-faqs/harness-platform-faqs.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This section describes how to trigger deployments or a pipeline after the completion of another pipeline.