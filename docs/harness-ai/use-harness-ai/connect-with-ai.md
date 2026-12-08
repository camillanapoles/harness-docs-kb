---
title: "connect-with-ai"
path: /harness-ai/use-harness-ai/connect-with-ai.md
depth: 2
in_degree: 8
out_degree: 7
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you configure a model connector, ensure you have the following:
- **Harness AI enabled**: Harness AI must be active for your account. Go to to activate Harness AI.
- **Model access**: An API key for your chosen model provider or LiteLLM server, or an AWS, GCP, or Azure connector configured with credentials and permissions for model access.
- **Connector permissions**: Permission to create and manage connectors in your Harness project. Go to [RBAC in Harness](../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) to review the permissions required to manage connectors.
* * *

### Available model connectorsDirect link to heading(available-model-connectors)

Harness AI supports three model connector types to access different LLM providers.

#### Anthropic Model ConnectorDirect link to heading(anthropic-model-connector)

Connect to Claude models using an Anthropic API key, a Bedrock API key, or cloud provider connector authentication.

**Supported models**:
- Claude Opus \(latest\)
- Claude Sonnet \(latest\)
- Claude Haiku \(latest\)

**Connection methods**:
- Direct Anthropic API
- AWS Bedrock \(cross-region inference profiles supported\)
- Cloud provider authentication through an AWS, GCP, or Azure connector

**Best for**: Teams using Claude models for Worker Agents, especially those with AWS Bedrock infrastructure.

Go to [Anthropic Model Connector](../../harness-ai/use-harness-ai/connect-with-ai/anthropic-model-connector.md) to configure the connector.

#### Anthropic Connector \(OAuth\)Direct link to heading(anthropic-connector-oauth)

Connect to Claude.ai using OAuth authentication for direct access to Anthropic hosted models.

**Authentication method**:
- OAuth 2.0 with Claude.ai

**Best for**: Teams who prefer OAuth authentication and direct access to Claude.ai without managing API keys.

Go to [Anthropic Connector](../../harness-ai/use-harness-ai/connect-with-ai/anthropic-harness-connector.md) to configure the connector.

#### OpenAI Model ConnectorDirect link to heading(openai-model-connector)

Connect to GPT models with configurable reasoning effort levels.

Authenticate with an API key or an AWS, GCP, or Azure cloud provider connector. For LiteLLM, configure the server URL, API key, and exact model name using the .
- GPT-5.5 with reasoning effort configuration

**Reasoning effort levels**:
- Low
- Medium
- High

**Best for**: Teams using OpenAI GPT models with specific reasoning requirements for complex tasks.

Go to [OpenAI Model Connector](../../harness-ai/use-harness-ai/connect-with-ai/openai-model-connector.md) to configure the connector.
* * *

### Choose a connectorDirect link to heading(choose-a-connector)

Select your model connector based on your infrastructure, model preference, and authentication requirements.

#### Decision criteriaDirect link to heading(decision-criteria)

Consider these factors when choosing a connector.

**Infrastructure**:
- Do you have existing AWS Bedrock infrastructure? Use Anthropic Model Connector with Bedrock.
- Do you prefer direct API access? Use Anthropic Model Connector or OpenAI Model Connector.
- Do you need OAuth authentication? Use Anthropic Connector \(OAuth\).

**Model preference**:
- Need Claude models \(Opus, Sonnet, Haiku\)? Use Anthropic Model Connector or Anthropic Connector \(OAuth\).
- Need GPT models with reasoning effort control? Use OpenAI Model Connector.
- Need cross-region model access via Bedrock? Use Anthropic Model Connector with inference profiles.

**Authentication**:
- API key management: Anthropic Model Connector or OpenAI Model Connector.
- OAuth 2.0: Anthropic Connector \(OAuth\).
- IAM roles or OIDC: Anthropic Model Connector or OpenAI Model Connector with **Cloud Provider** authentication, referencing an existing AWS, GCP, or Azure connector.

**Cost and billing**:
- AWS consolidated billing: Anthropic Model Connector with Bedrock.
- Direct provider billing: Anthropic Model Connector \(direct API\) or OpenAI Model Connector.
- Claude.ai subscription: Anthropic Connector \(OAuth\).
* * *

### Configure your connectorDirect link to heading(configure-your-connector)

Once you have chosen a connector type, follow the configuration steps for your selected provider.

#### Configuration stepsDirect link to heading(configuration-steps)
1. Navigate to **Connectors** in your Harness project, organization, or account settings.
2. Search for your chosen connector type in the connector catalog.
3. Follow the provider-specific configuration steps:
  - [Anthropic Model Connector configuration](../../harness-ai/use-harness-ai/connect-with-ai/anthropic-model-connector.md)
  - [OpenAI Model Connector configuration](../../harness-ai/use-harness-ai/connect-with-ai/openai-model-connector.md)
  - [Anthropic Connector \(OAuth\) configuration](../../harness-ai/use-harness-ai/connect-with-ai/anthropic-harness-connector.md)

#### Common configuration elementsDirect link to heading(common-configuration-elements)

All model connectors require the following configuration elements.
- **Connector name**: Unique identifier for the connector.
- **Authentication credentials**: API key, OAuth token, or a reference to a cloud provider connector configured with IAM role, OIDC, or other supported credentials.
- **Default model selection**: Choose the default model for Worker Agents using this connector.
* * *

### Configure Model ConnectorsDirect link to heading(configure-model-connectors)

The Model Connector defines the LLM provider and default model for your Worker Agent. When you create or select a connector, you choose a default model that the agent uses at runtime unless overridden by the optional **Model Name** field.

If you leave the model unset on both the LLM connector and the Worker Agent, Harness uses a default model for that provider. These defaults can change. The current defaults are Claude Sonnet 5.5 for Anthropic and GPT-5.4 for OpenAI.

Harness supports the following Model Connectors:
- **Anthropic Model Connector**: Run agents on Claude models using API key or AWS, GCP, or Azure cloud provider connector authentication. Go to [Anthropic Model Connector](../../harness-ai/use-harness-ai/connect-with-ai/anthropic-model-connector.md) to review supported models and setup options.
- **OpenAI Model Connector**: Run agents using API key or AWS, GCP, or Azure cloud provider connector authentication, or connect to LiteLLM. Go to [OpenAI Model Connector](../../harness-ai/use-harness-ai/connect-with-ai/openai-model-connector.md) to review supported models, effort levels, and setup options.

If you do not have access to a model provider, Harness offers a managed LLM connector you can use instead.
* * *

### Managed connector optionDirect link to heading(managed-connector-option)

Harness offers a managed LLM connector, `harnessLlm` \(`account.harnessLlm`\), for teams without their own model provider access. Go to to select it on a Worker Agent and set the model.

**MANAGED CONNECTOR BILLING**

Until August 2026, usage of the Harness-managed LLM connector is included in your Harness subscription at no additional cost. After August 2026, Harness bills managed LLM connector usage separately, in addition to your Harness subscription.

**When to use**:
- Evaluating Harness AI Worker Agents.
- No existing model provider relationship.
- Want simplified setup without managing API keys.
* * *

### Next stepsDirect link to heading(next-steps)
- [Worker Agents](../../harness-ai/use-harness-ai/core-capabilities/in-your-pipelines/worker-agent.md): Create AI-powered agents that use your configured model connector.
- [DevOps Agent](../../harness-ai/new-experience/use-harness-ai/ai-agents/devops-agent.md): Use AI to create and manage pipelines.

| [Previous Harness AI Chat use cases](../../harness-ai/use-harness-ai/harness-create-with-ai/harness-ai-chat-guide.md) | [Next Anthropic Model Connector](../../harness-ai/use-harness-ai/connect-with-ai/anthropic-model-connector.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Model connectors enable Harness AI Worker Agents to access large language models \(LLMs\) from Anthropic and OpenAI. Choose the connector that matches your AI model provider and configure it to run autonomous agents inside your pipelines.

Anthropic and OpenAI model connectors support **Cloud Provider** authentication through existing AWS, GCP, and Azure connectors. Reuse the cloud connector's IAM role, OpenID Connect \(OIDC\), or other supported authentication method to obtain model access credentials. You can also use an OpenAI connector with a hosted LiteLLM OpenAI-compatible endpoint.