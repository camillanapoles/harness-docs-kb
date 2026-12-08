---
title: "code-pr"
path: /harness-ai/new-experience/personalization/code-pr.md
depth: 3
in_degree: 2
out_degree: 5
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you generate PR summaries and use AI-assisted code review, ensure you have the following:
- **Harness AI access**: Harness AI must be active for your account. Go to [Overview of Harness AI](../../../harness-ai/new-experience.md) to enable Harness AI.
- **Harness Code Repository access**: A repository managed in Harness Code Repository with permission to create and review pull requests. Go to [Manage pull requests](../../../code-repository/use-harness-code/pull-requests/code-pr.md) to work with PRs.
* * *

## PR summary generationDirect link to heading(pr-summary-generation)

Harness AI automatically generates comprehensive summaries for pull requests by analyzing the code changes in the PR. This eliminates the need for developers to manually write detailed PR descriptions.

When you create or update a pull request, Harness AI analyzes the diff and generates a summary that includes:
- **Purpose of the changes**: A clear description of what the PR accomplishes and why the changes were made.
- **Issues addressed**: Identification of bugs, feature requests, or technical debt the PR resolves.
- **Potential impacts**: Analysis of how the changes may affect the existing codebase, including dependencies and downstream effects.
- **File-level change summaries**: A breakdown of what changed in each file, so reviewers can navigate large PRs.

### Generate a PR summaryDirect link to heading(generate-a-pr-summary)

Generate a summary to give reviewers immediate context on a pull request without reading every line of the diff.
1. Create or open a pull request in Harness Code Repository.
2. Click **Generate Summary**, powered by Harness AI.
3. Review the AI-generated description that appears in the PR description field.
4. Edit the summary if needed, then click **Save**.

### BenefitsDirect link to heading(benefits)

AI-generated summaries improve review speed and consistency across every pull request.
- **Faster reviews**: Reviewers understand the intent and scope of changes without reading every line of code.
- **Consistent documentation**: Every PR gets a well-structured description, which improves traceability and audit trails.
- **Better communication**: Clear summaries reduce back-and-forth between authors and reviewers.
- **Improved code quality**: Better understanding of changes helps teams catch issues earlier in the review process.
* * *

## Code review assistanceDirect link to heading(code-review-assistance)

Harness AI facilitates code review by providing intelligent analysis of code changes within pull requests. Reviewers use AI to understand complex changes, identify potential issues, and make informed decisions.

Key code review capabilities include:
- **Code change analysis**: AI analyzes the semantic meaning of code changes, not just the diff, to explain what changed and why it matters.
- **File change summaries**: For each modified file, AI generates a concise summary of what changed and its purpose.
- **Impact assessment**: AI identifies potential side effects, breaking changes, or areas that may need additional testing.

These capabilities map directly into your development workflow, so teams maintain high code quality while accelerating the review process.
* * *

## Enable PR summariesDirect link to heading(enable-pr-summaries)

Enable Harness AI to make PR summaries and code review assistance available across your repositories. PR summary generation is available for all repositories managed in Harness Code Repository.

To use AI-powered PR summaries, go to [Overview of Harness AI](../../../harness-ai/new-experience.md) to enable Harness AI in your account settings.
* * *

## Next stepsDirect link to heading(next-steps)

Use AI-powered PR summaries and code review to accelerate reviews while keeping code quality high.
- **Harness AI**: Go to [Overview of Harness AI](../../../harness-ai/new-experience.md) to review available AI features.
- **Pull requests**: Go to [Manage pull requests](../../../code-repository/use-harness-code/pull-requests/code-pr.md) to create, review, and merge PRs in Harness Code Repository.
- **AI agents in PRs**: Go to [AI agents in pull requests](../../../code-repository/use-harness-code/pull-requests/ai-agents.md) to automate review workflows.

| [Previous Rules](../../../harness-ai/new-experience/personalization/rules.md) | [Next MCP Connectors](../../../harness-ai/new-experience/personalization/harness-ai-mcp-connectors.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness AI enhances the code review process by automatically generating pull request \(PR\) summaries and providing intelligent analysis of code changes. These capabilities help teams review code faster, maintain quality, and improve collaboration.