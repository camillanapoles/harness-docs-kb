---
title: "harness-ai"
path: /harness-ai/use-harness-ai/harness-ai.md
depth: 2
in_degree: 19
out_degree: 22
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you enable Harness AI, ensure you have the following:
- **Harness account access**: Account-level permissions to enable Harness AI. Go to [Getting started with Harness Platform](../../harness-ai/new-to-harness-platform/get-started.md) to create or access your account.
- **Account Settings permissions**: Permission to modify account settings to enable AI features.
* * *

### Enable AIDirect link to heading(enable-ai)

Enable Harness AI to use AI-powered features across all Harness modules.
1. Navigate to **Account Settings**.
2. Under **General**, select **Default Settings**.
3. Select the **Harness AI** tile.
4. Enable the **Harness AI** setting.
5. Optional: Select **Allow Overrides** to let organizations and projects enable or disable Harness AI independently.
* * *

### Harness AI featuresDirect link to heading(harness-ai-features)

Harness AI provides capabilities across platform, code repository, and module-specific features. The following table lists all available AI features organized by module.

Module

Feature

Description

Availability

**Platform**

[Harness Agents](../../harness-ai/use-harness-ai/core-capabilities/in-your-pipelines/worker-agent.md)

Autonomous AI agents that run inside pipelines, building, deploying, testing, remediating, and optimizing the software delivery lifecycle from commit to production.

Generally available

[DevOps Agent](../../harness-ai/use-harness-ai/core-capabilities/in-harness-ui/devops-agent.md)

Agentic AI assistant that creates and manages pipelines, stages, steps, services, environments, connectors, and secrets through natural language prompts.

AI-powered root cause analysis for pipeline failures with automated fix recommendations and YAML auto-repair.

Generate and integrate [Open Policy Agent](../../harness-ai/use-harness-platform/governance/policy-as-code/harness-governance-overview.md) \(OPA\) Rego policies to meet compliance standards.

AI-generated natural language summaries of pipelines, executions, and dependent resources.

[DevOps Agent \(Resource Creation\)](../../harness-ai/use-harness-ai/harness-create-with-ai.md)

Create Services, Environments, Connectors, and Secrets through conversational AI prompts.

[Harness AI Rules](../../harness-ai/use-harness-ai/govern-ai-output/harness-ai-rules.md)

Configure account, organization, project, and personal rules that guide Harness AI output for pipelines, builds, security, cost, code, and other SDLC workflows.

[Harness AI Memories](../../harness-ai/use-harness-ai/context-and-memory/harness-ai-memories.md)

Personalize Harness AI responses with private user-level context captured from chat interactions.

[Support Agent](../../harness-ai/use-harness-ai/core-capabilities/in-harness-ui/support-agent.md)

AI-powered first line of support that answers product and documentation questions with contextual examples from the knowledge base.

[Dashboard Intelligence](../../harness-ai/use-harness-platform/harness-dashboards/dashboard-legacy/use-dashboard-intelligence-by-ai.md)

Craft customized dashboards with widget-level control through interactive AI prompts.

[MCP Server](../../harness-ai/use-harness-ai/connect-with-ai/index.md)

[Model Context Protocol](https://modelcontextprotocol.io/introduction) \(MCP\) server with 11 tools and 142 resource types enabling integration with external AI tools like Cursor, Windsurf, Claude Desktop, and VS Code.

[Harness CLI 3.0](../../harness-ai/use-harness-cli/harness-cli/harness-cli-overview.md)

Harness Unified CLI is the officially supported command-line tool for the Harness platform. It replaces module-specific CLIs with a single interface. Built for secure DevSecOps, it provides a consistent workflow for developers and reliable execution for AI agents.

Public Beta

**Code Repository**

[PR Summaries & Code Review](../../harness-ai/use-harness-ai/core-capabilities/in-code/code-pr.md)

AI-generated pull request descriptions with code change analysis, file-level summaries, and impact assessment to facilitate code review.

[VS Code Extension](../../harness-ai/use-harness-ai/core-capabilities/in-your-ide/vscode-extension.md)

Monitor Harness pipelines, view logs, manage approvals, and use AI-assisted debugging in Visual Studio Code.

**CI**

[Troubleshoot CI builds](../../continuous-integration/troubleshooting-and-resources/troubleshoot-harness-ci/ai.md)

Resolve build failures with Harness AI DevOps Agent root cause analysis.

AI DevOps Agent creates CI, CD, IaCM, IDP, SCS, STO, DB DevOps, and Chaos Engineering pipelines and stages.

**CD**

[Troubleshoot CD deployments](../../harness-ai/use-harness-ai/core-capabilities/in-harness-ui/ci-agent.md)

Resolve deployment failures with AI root cause analysis.

AI-powered management of 13 [GitOps](../../continuous-delivery/use-gitops/get-started/harness-git-ops-basics.md) resource types including applications, ApplicationSets, agents, clusters, and repositories. Query status, sync, inspect events and logs, and manage resources through natural language.

**IaCM**

AI DevOps Agent creates [Infrastructure as Code Management](../../infrastructure-as-code-management/index.md) \(IaCM\) pipelines for provisioning infrastructure with Terraform and other IaC tools.

**CCM**

Generate rules for asset governance with detailed descriptions to optimize cloud spend.

**STO**

[Security remediation](../../security-testing-orchestration/use-sto/sto-remediate-issues/ai-based-remediations.md)

AI-powered vulnerability analysis and remediation recommendations to secure applications.

**SCS**

[Vulnerability Remediation](../../software-supply-chain-assurance/use-scs/open-source-management/oss-risks-remediation.md)

AI-powered dependency analysis of repository-generated [SBOMs](../../software-supply-chain-assurance/use-scs/open-source-management/sbom-gitlab-ci-cd/generate-sbom.md) with actionable remediation recommendations to secure applications.

**CE**

[ChaosGuard](https://app.gitbook.com/s/lSkpbpeYJ3rfGUkIrcyQ)

Generate conditions for chaos experiments with ChaosGuard.

**FME**

[Release Agent](../../harness-ai/use-harness-ai/core-capabilities/in-your-pipelines/release-agent.md)

AI-powered release intelligence with documentation summarization and experiment result analysis.

**AIDI**

[AI DLC Insights](https://app.gitbook.com/s/QuwxUw8LlL8BX8QTYNwz/new-to-ai-dlc-insights/overview)

AI-powered analysis of developer productivity, AI tool adoption impact, and engineering metrics including [DORA](../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/efficiency/dora-metrics.md) and SPACE frameworks.

**AI SRE**

Automated incident documentation with real-time communication monitoring across Slack, Zoom, and Microsoft Teams.

**AI Test Automation**

[AI Test Copilot](../../ai-test-automation/use-ai-test-automation/test-authoring/harness-ai-copilot/natural-language-tests.md)

Natural language test generation with intent-driven testing, automated step decomposition, and AI assertions.
* * *

### AI modelsDirect link to heading(ai-models)

Harness AI Chat uses **Claude Opus 4.8** as its default model, running on **AWS Bedrock** and **Google Vertex AI**.
* * *

### Terms and data privacyDirect link to heading(terms-and-data-privacy)

Go to [Harness AI Terms](https://www.harness.io/legal/aida-terms) for the Harness AI terms of use.
* * *

### FAQDirect link to heading(faq)

What natural languages does Harness AI support?

Harness AI can generate in widely used languages including English, Dutch, Spanish, French, German, Hindi, Korean, and Mandarin.

Does Harness AI support code translation between programming languages?

Yes. Harness AI provides code translation capabilities powered by large language models \(LLMs\). You can convert logic from one programming language to another using natural language prompts directly within your IDE.

**Example prompts**:
- "Convert this Python script to Java"
- "Refactor this C\+\+ logic into Go"

The system achieves high-fidelity translations through specialized models that understand language-specific idioms and framework equivalences.

**Supported languages and versions**:

Programming Language

Version

Java

8, 11, 17, 21

Python

2.7, 3.6-3.12

JavaScript/TypeScript

ES6\+, TypeScript 4.x-5.x

C\#

.NET Framework 4.x, .NET Core 3.x, .NET 5\+

C/C\+\+

C11/C14/C17, C\+\+11/14/17/20

COBOL

IBM Enterprise COBOL

FORTRAN

77, 90, 2003, 2008

Go

1.16\+

Rust

2018, 2021 editions

Ruby

2.x, 3.x

PHP

5.x, 7.x, 8.x

Kotlin

1.4\+

Swift

5.x

Does Harness support LLM-powered translation?

Yes. Harness AI uses the following large language models to generate and adapt code:
- OpenAI GPT-4o
- Google Gemini Flash
- Claude Opus 4.8

Are domain-specific use cases supported?

Yes. Harness AI supports domain-specific tasks such as DevOps policy creation, YAML generation, and semantic validation using specialized language models. This ensures high relevance and accuracy for industry-specific needs.

Does Harness AI support runtime awareness features?

Harness AI offers comprehensive runtime awareness capabilities that empower developers and DevOps teams to manage, automate, and optimize software delivery processes with precision. Runtime interaction features are fully integrated into the Harness platform and IDE-based workflows.

Which application delivery features does Harness AI support?

Harness AI supports the following application delivery features:
- In-line autocomplete in IDE
- Multi-file edits and code generation via chat
- Agentic task completion \(for example, refactoring\)
- Build file generation
- Non-code artifact generation
- Prompt-to-app \(create and deploy from a prompt\)

Harness AI uses an open architecture that allows teams to bring their own AI model and templates tailored to internal frameworks or delivery pipelines.

What agentic features does Harness support?

Harness AI natively supports event-based triggers like commits, bug creation, or test failures. These workflows can be configured through integrations with Git hooks, issue trackers, or CI/CD pipelines, allowing organizations to build automated assistants that react to defined events.

Does Harness support multi-modal input for debugging?

Harness AI supports comprehensive multi-modal debugging:
- **Stack traces**: Advanced parsing and analysis of stack traces with context-aware identification of root causes, even in complex distributed systems. The system correlates traces with codebase history to identify recently changed components that may have introduced issues.
- **UI errors**: Visual analysis of UI error screenshots, DOM structures, and console logs to pinpoint frontend issues. The system can identify responsive design breakages, JavaScript exceptions, and CSS conflicts.
* * *

### Next stepsDirect link to heading(next-steps)
- [DevOps Agent](../../harness-ai/use-harness-ai/core-capabilities/in-harness-ui/devops-agent.md): Create pipelines with natural language.
- [Worker Agents](../../harness-ai/use-harness-ai/core-capabilities/in-your-pipelines/worker-agent.md): Build autonomous AI that runs inside pipeline steps.
- [Harness AI Rules](../../harness-ai/use-harness-ai/govern-ai-output/harness-ai-rules.md): Tailor AI output to your enterprise standards.

| [Previous Troubleshooting](../../harness-ai/use-harness-cli/harness-cli/troubleshooting.md) | [Next Get Started](../../harness-ai/use-harness-ai/harness-create-with-ai.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness AI brings intelligence to every stage of the software delivery lifecycle. The Harness Platform leverages Harness AI by combining AI capabilities with DevOps tools, features, and practices to accelerate the software delivery lifecycle. Create with natural language, troubleshoot failures with root cause analysis, optimize cloud costs with AI-powered governance, and automate code review with autonomous agents running inside your pipelines.