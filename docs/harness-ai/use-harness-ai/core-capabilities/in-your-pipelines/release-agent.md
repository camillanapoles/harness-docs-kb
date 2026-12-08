---
title: "release-agent"
path: /harness-ai/use-harness-ai/core-capabilities/in-your-pipelines/release-agent.md
depth: 4
in_degree: 6
out_degree: 2
images_b64: 0
---
### What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you use Release Agent, ensure you have the following:
- **Harness FME access**: Access to the Feature Management and Experimentation module.
- **Admin permissions**: Admin role to enable or disable Release Agent for your team \(required only for configuration\).
- **Active feature flags or experiments**: At least one feature flag or experiment configured to use AI Summarize features \(optional for Ask Release Agent\).
* * *

### Ask Release AgentDirect link to heading(ask-release-agent)

Ask Release Agent provides conversational assistance for FME tasks and workflows. Navigate to the FME navigation menu and click **Ask Release Agent** to open the chat modal.

#### Example questionsDirect link to heading(example-questions)

Release Agent can answer questions across setup, configuration, best practices, and troubleshooting:
- How do I set up a JavaScript SDK in my codebase?
- How do I create and manage feature flags in FME?
- How can I integrate FME with my application using the SDK?
- What are the best practices for naming feature flags and events?
- How do I set up an A/B test in Harness FME?
- Can you explain how FME's targeting rules work?
- How can I use segments to target specific groups of users?
- What data types can I track using FME events for measurement?
- How do I interpret the metrics on my experiments' results?
- How do I export data from FME for further analysis?
- What are the implications of feature flag rollout strategies, such as canary releases?
- How do I troubleshoot issues with the FME SDK?
- Can I use FME across multiple environments, and how?
- How does Harness FME handle data privacy and security?
- What are best practices for cleaning up old flags and technical debt?
* * *

### AI SummarizeDirect link to heading(ai-summarize)

AI Summarize analyzes and summarizes metric results on feature flags and experiments. This feature helps you understand performance data and experiment outcomes without manual analysis.

#### Feature flag metricsDirect link to heading(feature-flag-metrics)

To use AI Summarize on a feature flag metric, drill into a metric tile on a feature flag's Metrics impact dashboard and click **Summarize**.

#### Experiment results and metricsDirect link to heading(experiment-results-and-metrics)

AI Summarize works on both individual experiment metrics and overall experiment results.

To summarize an experiment metric, drill into a metric on an experiment's Metrics dashboard and click **Summarize**.

To summarize an experiment's overall results, select an experiment on the **Experiments** page and click **Summarize**.

Go to to understand how AI Summarize works.
* * *

### Enable Release Agent for your teamDirect link to heading(enable-release-agent-for-your-team)

Admins can enable or disable Release Agent and control experimentation data processing through FME settings.
1. Navigate to **FME Settings** > **AI settings**.
2. Select the **Enable Release Agent** toggle to turn the chatbot on or off for your team.
3. Select the **Enable processing of experimentation data** toggle to enable or disable AI Summarize features. When you enable processing of experimentation data, the data is protected by the privacy policies described in the .
4. Click **Save**.
* * *

### Your data usageDirect link to heading(your-data-usage)

Release Agent processes data with accuracy and privacy standards to ensure secure and reliable AI assistance.

#### AccuracyDirect link to heading(accuracy)

While Release Agent strives to provide accurate information, it cannot guarantee the accuracy, completeness, or timeliness of all information. Large Language Models \(LLMs\) can struggle with precision and context of numerical information.

You can reach out to [support@split.io](mailto:support@split.io) if you have questions or require additional help.

#### PrivacyDirect link to heading(privacy)

Your data is protected by the [Harness privacy policy](https://www.harness.io/legal/privacy), which applies when you use the product. Release Agent uses OpenAI as a data subprocessor for the data summarization feature, so your data is additionally protected by the [OpenAI Enterprise privacy policy](https://openai.com/enterprise-privacy/).

Additional ways that your privacy is protected:
- **No training on your data**: Neither Harness nor OpenAI uses your data for model training.
- **Minimal data sharing**: Harness sends OpenAI only the minimal necessary information required to create data summarization.
* * *

### Feedback and supportDirect link to heading(feedback-and-support)

Submit support inquiries or report issues with Release Agent via [support@split.io](mailto:support@split.io).

Provide detailed descriptions and reproduction steps for issues to facilitate expedited troubleshooting. Your feedback is instrumental for the iterative enhancement of Release Agent.
* * *

### Next stepsDirect link to heading(next-steps)
- [AI-Native Software Delivery: Proven Practices to Produce High-Quality Software Faster](https://www.harness.io/resources/ai-native-software-delivery-proven-practices-to-produce-high-quality-software-faster)

| [Previous Harness Agents reference](../../../../harness-ai/use-harness-ai/core-capabilities/in-your-pipelines/worker-agent/harness-agents-references.md) | [Next In code](../../../../harness-ai/use-harness-ai/core-capabilities/in-code.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Release Agent is an in-app AI chatbot designed to streamline the use of Harness Feature Management and Experimentation \(FME\). It offers multilingual support, rapid responses, and knowledge-based assistance by using Harness public documentation and blogs. Release Agent makes it easy for all developers to get the help they need without leaving the Harness interface.