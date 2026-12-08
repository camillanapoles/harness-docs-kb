---
title: "jira-connector-settings-reference"
path: /harness-platform/new-experience/harness-platform-resources/approvals/w-approval-ref/jira-connector-settings-reference.md
depth: 5
in_degree: 1
out_degree: 8
images_b64: 0
---
#### LimitationsDirect link to heading(limitations)

Your Jira REST API account must have permissions to create and edit issues in the relevant Jira projects. The **Administer Jira** permission includes all relevant permissions \(as does the **Administrator** or **Member** permission on [Jira next-gen](https://confluence.atlassian.com/jirasoftwarecloud/overview-of-permissions-in-next-gen-projects-959283605.md)\).

For details, go to Atlassian's documentation on [Operation Permissions](https://developer.atlassian.com/cloud/jira/platform/rest/v3/?utm_source=%2Fcloud%2Fjira%2Fplatform%2Frest%2F&utm_medium=302#permissions), [Issues](https://developer.atlassian.com/cloud/jira/platform/rest/v3/?utm_source=%2Fcloud%2Fjira%2Fplatform%2Frest%2F&utm_medium=302#api-group-Issues), and [Managing Project Permissions](https://confluence.atlassian.com/adminjiracloud/managing-project-permissions-776636362.md#Managingprojectpermissions-Projectpermissionsoverview).

#### NameDirect link to heading(name)

Enter a name for this Connector. You will use this name to select the Connector in Pipeline steps and settings.

#### URLDirect link to heading(url)

Enter the base URL by which your users access your Jira applications. For example: `https://mycompany.atlassian.net`.

In Jira, the base URL is set to the same URL that Web browsers use to view your Jira instance. For details, go to [Configuring the Base URL](https://confluence.atlassian.com/adminjiraserver071/configuring-the-base-url-802593107.md) from Atlassian.If you are using the on-premises Jira server with HTTPS redirects enabled, use the HTTPS URL to ensure the [JIRA client follows redirects](https://confluence.atlassian.com/adminjiraserver/running-jira-applications-over-ssl-or-https-938847764.md).

#### CredentialsDirect link to heading(credentials)

Enter your credentials. For **API Key**, use a Harness [Text Secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md). Go to [Manage API tokens for your Atlassian account](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/) from Atlassian.

#### See alsoDirect link to heading(see-also)
- [Create Jira Issues in CD Stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/create-jira-issues-in-cd-stages.md)
- [Update Jira Issues in CD Stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/update-jira-issues-in-cd-stages.md)
- [Using Jira Approval Steps in CD Stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-harness-approval-steps-in-cd-stages.md)
- [Adding Jira Approval Stages](../../../../../harness-platform/new-experience/harness-platform-resources/approvals/adding-jira-approval-stages.md)

| [Previous Approval connectors reference](../../../../../harness-platform/new-experience/harness-platform-resources/approvals/w-approval-ref.md) | [Next Automation](../../../../../harness-platform/new-experience/harness-platform-resources/automation.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes the settings and permissions for the Jira Connector.

You can connect Harness to Jira using a Harness Jira Connector. This Connector allows you to create and update Jira issues, and to use Jira issues in Approval steps.

For instructions on how to set up this Connector, go to [Add a Jira connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md).

Looking for How-tos? Go to [Create Jira Issues in CD Stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/create-jira-issues-in-cd-stages.md), [Update Jira Issues in CD Stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/update-jira-issues-in-cd-stages.md), and [Adding Jira Approval Stages and Steps](../../../../../harness-platform/new-experience/harness-platform-resources/approvals/adding-jira-approval-stages.md).