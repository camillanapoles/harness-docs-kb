---
title: "harness-llm-connector"
path: /harness-ai/new-experience/use-harness-ai/ai-agents/harness-llm-connector.md
depth: 4
in_degree: 2
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness AI enabled**: Harness AI must be active for your account. Go to [Overview of Harness AI](../../../../harness-ai/new-experience/new-to-harness-ai/getting-started.md) for more information.
- **Managed connector enabled**: The **Enable Harness Managed LLM Connectors** setting under **Account Settings** > **General** > **Default Settings** > **Harness AI** must be on. Contact your account administrator if the setting is off.
- **Worker Agent permissions**: If you declare , include `ai_llm_gateway: access` so the agent can reach the Harness LLM Gateway.
* * *

## How the connector worksDirect link to heading(how-the-connector-works)

Property

Value

**Name in the UI**

Harness LLM

**Identifier**

`harnessLlm` \(referenced as `account.harnessLlm`\)

**Scope**

Account

**Used by**

Worker Agents

**Models**

Models from Anthropic and OpenAI that Harness hosts and manages

**Credentials**

None required from you

**Editable**

No. The connector is view-only.

Harness provisions the connector at the account level. Because it is shared across the account, every project in the account can select it. You choose the model for each Worker Agent, so one connector serves agents that use different models.

Harness adds models to the connector over time. The **Model name** list in the Worker Agent editor shows the models available to your account today.
* * *

## Use the connector in a Worker AgentDirect link to heading(use-the-connector-in-a-worker-agent)

1

Open or create a Worker Agent.

2

For **Model provider**, select **Select model provider**. On the **Existing** tab, select **Harness LLM**.

3

For **Model name**, select a model from the list. The list includes Claude models, such as `claude-opus-4-5`, and GPT models, such as `gpt-5.5`.

4

Save the agent.

If you leave **Model name** empty, Harness uses a default model that can change over time. Set the model explicitly when you need consistent results between runs.
* * *

## Use the connector in YAMLDirect link to heading(use-the-connector-in-yaml)

Set `connector` to `account.harnessLlm`, and set the model with `env.MODEL`:

To use a GPT model instead, change only the model:
* * *

## Move from the deprecated connectorsDirect link to heading(move-from-the-deprecated-connectors)

Agents that reference **Harness Anthropic** \(`harnessAnthropic`\) or **Harness OpenAI** \(`harnessOpenAI`\) keep running. To move an agent to the Harness LLM Connector:

Open the Worker Agent and set **Model provider** to **Harness LLM**.

Set **Model name** to the model the agent used before.

Save the agent, then run it again to confirm the result.

Your own Anthropic Model Connector and OpenAI Model Connector are not deprecated. Keep using them when you want agents to run with your own provider credentials, cloud provider connectors, or LiteLLM endpoints.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Harness LLM does not appear in the list of connectors

Confirm that **Enable Harness Managed LLM Connectors** is on under **Account Settings** > **General** > **Default Settings** > **Harness AI**. Turning the setting on can trigger provisioning of the connector.

The agent cannot reach the model

If the agent has an explicit permission block, add `ai_llm_gateway: access` to it.

I cannot select Harness Anthropic or Harness OpenAI for a new agent

These connectors are deprecated and are available only to existing references. Select **Harness LLM** instead.
* * *

## Next stepsDirect link to heading(next-steps)
- [Harness Agents](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/harness-agents.md): Create and configure agents that use this connector.
- : Use your own Anthropic or Bedrock credentials.
- : Use your own OpenAI or LiteLLM credentials.

| [Previous Harness Managed Worker Agents](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/harness-managed-agents.md) | [Next Building Custom Agents](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/create-agent.md) |

Last updated 1 month ago

Was this helpful?
```
agent:
 uses: harnessAI@1.0.0
 with:
  prompt: Review the codebase and summarize improvements.
  connector: account.harnessLlm
  env:
   MODEL: claude-opus-4-5
```
```
agent:
 uses: harnessAI@1.0.0
 with:
  prompt: Review the codebase and summarize improvements.
  connector: account.harnessLlm
  env:
   MODEL: gpt-5.5
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness LLM Connector gives your [Harness Agents](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/harness-agents.md) access to models that Harness hosts and manages. You do not need an Anthropic or OpenAI account, API key, or cloud provider connector. Select the connector, choose a model, and run your agent.

The Harness LLM Connector replaces the separate **Harness Anthropic** and **Harness OpenAI** connectors with a single connector that serves models from multiple providers.

**Harness Anthropic and Harness OpenAI are deprecated**

Existing references to these connectors continue to work. You cannot select them for new references. Go to to switch your agents to the Harness LLM Connector.