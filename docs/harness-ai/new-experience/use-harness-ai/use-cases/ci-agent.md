---
title: "ci-agent"
path: /harness-ai/new-experience/use-harness-ai/use-cases/ci-agent.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you troubleshoot builds and deployments with Harness AI, ensure you have the following:
- **Harness account access**: Access to your Harness account with permissions to view pipelines and enable account settings.
- **CI or CD module access**: Access to the Continuous Integration \(CI\) or Continuous Deployment \(CD\) module where you want to use AI-driven error analysis.
- **Failed pipeline execution**: At least one pipeline execution with a failed step or stage to analyze \(optional for initial setup, required to test AI troubleshooting\).
* * *

## Get started with Harness AI for CIDirect link to heading(get-started-with-harness-ai-for-ci)

To enable Harness AI for CI in your Harness account, perform the following steps:
1. Navigate to **Account Settings**.
2. Select **Default Settings**.
3. Expand the **Harness AI** section.
4. Enable the **Harness AI** setting.
5. Click **Save**.

After enabling Harness AI, AI-driven error analysis and remediation become available when a step fails or when an empty stage \(a stage with no steps\) encounters a failure.

When viewing the logs for the failed step or stage, select the **Harness AI** dialog to review error analysis and troubleshooting suggestions.



An example of Harness AI dialog.

Step logs are available on the [Build details](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md) page.
* * *

## Next stepsDirect link to heading(next-steps)
- [View builds](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md): Access build logs and execution details.
- [Harness AI overview](../../../../harness-ai/new-experience.md): AI capabilities across Harness modules.
- [Harness AI Terms](https://www.harness.io/legal/aida-terms): Legal terms.

| [Previous Harness AI Chat Use Cases](../../../../harness-ai/new-experience/use-harness-ai/use-cases/harness-ai-chat-guide.md) | [Next Optimize Cloud Costs](../../../../harness-ai/new-experience/use-harness-ai/use-cases/ccm-agent.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Harness AI](https://harness.io/products/harness-ai) analyzes log files and correlates error messages with known issues. This feature enables developers to troubleshoot and resolve deployment failures quickly, saving them from sifting through millions of log lines. Harness AI also suggests fixes and predicts potential errors in the code before the build is initiated. This feature works across Harness CI and CD modules.