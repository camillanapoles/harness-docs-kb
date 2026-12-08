---
title: "ci-agent"
path: /harness-ai/use-harness-ai/core-capabilities/in-harness-ui/ci-agent.md
depth: 4
in_degree: 6
out_degree: 4
images_b64: 1
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you troubleshoot builds and deployments with Harness AI, ensure you have the following:
- **Harness account access**: Access to your Harness account with permissions to view pipelines and enable account settings.
- **CI or CD module access**: Access to the Continuous Integration \(CI\) or Continuous Deployment \(CD\) module where you want to use AI-driven error analysis.
- **Failed pipeline execution**: At least one pipeline execution with a failed step or stage to analyze \(optional for initial setup, required to test AI troubleshooting\).
* * *

### Get started with Harness AI for CIDirect link to heading(get-started-with-harness-ai-for-ci)

To enable Harness AI for CI in your Harness account, perform the following steps:
1. Navigate to **Account Settings**.
2. Select **Default Settings**.
3. Expand the **Harness AI** section.
4. Enable the **Harness AI** setting.
5. Click **Save**.

After enabling Harness AI, AI-driven error analysis and remediation become available when a step fails or when an empty stage \(a stage with no steps\) encounters a failure.

When viewing the logs for the failed step or stage, select the **Harness AI** dialog to review error analysis and troubleshooting suggestions.

![][img-1]

An example of Harness AI dialog.

Step logs are available on the [Build details](../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md) page.
* * *

### Next stepsDirect link to heading(next-steps)
- [View builds](../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md): Access build logs and execution details.
- [Harness AI overview](../../../../harness-ai/use-harness-ai/harness-ai.md): AI capabilities across Harness modules.
- [Harness AI Terms](https://www.harness.io/legal/aida-terms): Legal terms.
- [Harness AI Data Privacy](https://www.harness.io/legal/harness-ai-data-privacy): Data privacy policies.

| [Previous Fix Security Vulnerabilities](../../../../harness-ai/use-harness-ai/core-capabilities/in-harness-ui/sto-agent.md) | [Next Step analysis with AI](../../../../harness-ai/use-harness-ai/core-capabilities/in-harness-ui/step-analysis.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

To analyze successful steps and other steps that have run, use [Step analysis with AI](../../../../harness-ai/use-harness-ai/core-capabilities/in-harness-ui/step-analysis.md). It supports any step type across Harness modules. Step failure diagnosis uses the existing capability.

[Harness AI](https://harness.io/products/harness-ai) analyzes log files and correlates error messages with known issues. This feature enables developers to troubleshoot and resolve deployment failures quickly, saving them from sifting through millions of log lines. Harness AI also suggests fixes and predicts potential errors in the code before the build is initiated. This feature works across Harness CI and CD modules.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
