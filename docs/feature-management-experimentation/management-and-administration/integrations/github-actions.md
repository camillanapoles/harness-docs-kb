---
title: "github-actions"
path: /feature-management-experimentation/management-and-administration/integrations/github-actions.md
depth: 3
in_degree: 2
out_degree: 6
images_b64: 0
---
## Feature Flags Evaluator GitHub ActionDirect link to heading(feature-flags-evaluator-github-action)

[GitHub Actions](https://docs.github.com/en/actions/learn-github-actions/understanding-github-actions) is a continuous integration and continuous delivery \(CI/CD\) platform. GitHub Actions allows you to trigger workflows that execute a series of commands on your GitHub repository files.

The Feature Flags Evaluator GitHub Action integrates the Harness FME SDK into your existing GitHub workflows. This GitHub Action uses the [Harness FME Node.js SDK](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/server-side-sdks/nodejs-sdk.md) to evaluate feature flags and outputs the feature flag treatment results for use later in the workflow.

The [Split Feature Flags Evaluator GitHub Action](https://github.com/marketplace/actions/split-software-feature-flags-evaluator) is a community-supported integration. We do our best to ensure that we share only high-quality community integrations and solutions but we do not work on these projects directly, nor can we guarantee that they are consistently maintained.

## How it worksDirect link to heading(how-it-works)

GitHub workflows are triggered by events on your repository, like a merge into the main branch. A GitHub workflow step can run the Feature Flags Evaluator GitHub Action and make the feature flag evaluation results available to other workflow steps and jobs. This allows you to refine your CI/CD processes using Harness FME feature flags.

## Set up the Feature Flags EvaluatorDirect link to heading(set-up-the-feature-flags-evaluator)

### In Harness FMEDirect link to heading(in-harness-fme)

In the Harness FME, you first need to create your feature flags. Take note of the FME environment for which you create your feature flag targeting rules. In **FME Settings**, find the *server-side SDK API Key* for this environment and store it as a GitHub [secret](https://docs.github.com/en/actions/security-guides/using-secrets-in-github-actions) for use in your GitHub workflow.

### In a GitHub workflowDirect link to heading(in-a-github-workflow)

Go to [Split Software: Feature Flags Evaluator](https://github.com/marketplace/actions/split-software-feature-flags-evaluator) in GitHub Marketplace to integrate the Feature Flags Evaluator into a GitHub workflow.

## About this integrationDirect link to heading(about-this-integration)

This is a third-party integration that has been tested by the Harness FME team. Harness does not own or maintain this integration. For more information, contact [Harness Support](../../../feature-management-experimentation/troubleshooting-and-resources/fme-support.md).

If you would like a demo of Harness FME or help to implement any of its integrations, contact [Harness Support](../../../feature-management-experimentation/troubleshooting-and-resources/fme-support.md).

## Next stepsDirect link to heading(next-steps)
- Go to [Create a Feature Flag](../../../feature-management-experimentation/use-fme/feature-management/setup/create-a-feature-flag.md) to create a flag that your integration can act on.
- Go to [Define feature flag treatments and targeting](../../../feature-management-experimentation/use-fme/feature-management/setup/define-feature-flag-treatments-and-targeting.md) to configure treatments and targeting rules for a flag.

| [Previous FullStory](../../../feature-management-experimentation/management-and-administration/integrations/fullstory.md) | [Next Google Analytics 4 \(GA4\)](../../../feature-management-experimentation/management-and-administration/integrations/google-analytics.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.