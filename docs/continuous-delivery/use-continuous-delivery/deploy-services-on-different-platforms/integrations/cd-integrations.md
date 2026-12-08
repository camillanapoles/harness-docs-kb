---
title: "cd-integrations"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/integrations/cd-integrations.md
depth: 4
in_degree: 1
out_degree: 8
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand which issue tracking platforms, such as , integrate with Harness CD.
- Understand how to integrate for approvals and ticketing.
- Understand how Harness connects to and tooling.
- How to use the [shell script step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md) and [HTTP step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/http-step.md) to integrate with platforms without a native connector.
* * *

## Requirements and planningDirect link to heading(requirements-and-planning)

We integrate with Jira, GitLab, Azure DevOps and GitHub for issue tracking and requirements.
- Jira
- GitLab
- GitHub
- Azure DevOps Boards

## UX designDirect link to heading(ux-design)

Harness supports integration with various UX Design tools such as Figma. Customers can also streamline deployments without gates using Feature Flags. Feature Flags grant developers control over feature rollouts with or without UX.

You can use the [shell script step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md) to integrate with various UX Design tools.

## System Center Configuration Manager \(SCCM\)Direct link to heading(system-center-configuration-manager-sccm)

Harness supports integration with System Center Configuration Manager \(SCCM\) using Harness Pipelines. For example, the [shell script step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md) will support an integration with SCCM.

For example, to create a pipeline that installs required infrastructure in a Windows environment, use the [CLI](https://learn.microsoft.com/en-us/mem/configmgr/core/servers/deploy/install/use-a-command-line-to-install-sites) within a [shell script step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md). Use the required CLI commands in the step, and add the step where it is needed in the deployment pipeline.

## ModelingDirect link to heading(modeling)

Harness supports integration with flow modeling tools \(LucidChart, Visio, and others\) and database modeling tools \(ER/Studio, Erwin Data Modeler\).

These platforms are supported through native pipeline tools and steps such as the [shell script step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md) or the [HTTP step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/http-step.md).

For example, consider a pipeline that transfers a test plan document in LucidChart from the development team to the test team when an artifact deploys successfully to a QA or dev environment. To do this, follow these broad steps:
1. Store the access token for the LucidChart V1 API in the [Harness Secret Manager](../../../../harness-platform/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md).
2. Use the [HTTP step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/http-step.md) to build a request for the desired API endpoint. In this example, the API endpoint is `/transferUserContent` as a `POST` request. Fill out the required fields in the step as described in the step reference doc.
3. Add the step to the end of the deployment pipeline for artifacts going to the QA or dev environment, so that the transfer happens after a successful deployment.

## IT Service Management \(ITSM\)Direct link to heading(it-service-management-itsm)

ServiceNow is the most common ITSM tool, followed closely by Jira, among customers who need an ITSM integration.

For ServiceNow, Harness can:
- [Delegate approvals to ServiceNow](../../../../harness-platform/use-harness-platform/approvals/service-now-approvals.md) and create and update tickets using the Harness pipeline.
- [Flow incidents to and from Service Reliability Management](../../../../service-reliability-management/use-srm/monitored-services/change-source/servicenow-change-source.md). Jira can also be [used for approvals](../../../../harness-platform/use-harness-platform/approvals/adding-jira-approval-stages.md).

## Internal Developer Portal \(IDP\)Direct link to heading(internal-developer-portal-idp)

Harness provides plugins for Backstage. For more information, see the [Harness Backstage plugins repository](https://github.com/harness/backstage-plugins).

## Value Stream Management Platform \(VSMP\)Direct link to heading(value-stream-management-platform-vsmp)

Harness integrates with Value Stream Management platforms such as Jellyfish.

For more information, see the [Iterable blog on the Harness and Jellyfish integration](https://iterable.com/blog/deployment-frequency-tracking-with-harness-jellyfish-integration/).

Since Jellyfish exposes an API, you can use the Harness [shell script step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md) or [HTTP step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/http-step.md) to integrate with Jellyfish.

The broad steps are as follows:
1. Use the [Harness Secret Manager](../../../../harness-platform/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md) to store the API key or other relevant secrets for Jellyfish in Harness.
2. Build the request in the shell script step or the HTTP step. The shell script step allows for more customizability, whereas the HTTP step gives more readability.
3. Add the step to the correct spot in the pipeline. Consider adding the deploy to Jellyfish in parallel to the production deploy step for more access to built-in variables.

For more information, see the Iterable blog referenced above.

## FAQsDirect link to heading(faqs)

For frequently asked questions about Harness integration with other platforms, go to [Integrations FAQs](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/integrations/integrations-faqs.md).

## Next stepsDirect link to heading(next-steps)
- [Integrations FAQs](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/integrations/integrations-faqs.md): Find answers to common questions about integrating Harness CD with other platforms.
- [Shell Script step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md): Build custom integrations with platforms that do not have a native connector.
- [HTTP step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/http-step.md): Call a REST API endpoint directly from a pipeline stage.
- [Harness Secret Manager](../../../../harness-platform/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md): Store API keys and tokens used by your integrations.

| [Previous Integrations](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/integrations.md) | [Next Integrations FAQs](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/integrations/integrations-faqs.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness supports a wide range of use cases and integrations with other platforms for your DevOps workflow.