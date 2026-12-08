---
title: "index"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/index.md
depth: 5
in_degree: 3
out_degree: 9
images_b64: 0
---
#### RequirementsDirect link to heading(requirements)

The following permissions and settings are required to use the **SEI Azure DevOps Services integration**:
- You have registered for Azure DevOps Services and created organizations and projects in ADO.
- All SEI-relevant ADO projects use **Git** for version control.
- You have enabled **Third-party application access via OAuth** in your [ADO organization policies](https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/change-application-access-policies?view=azure-devops).
- Your Azure DevOps account has one of the following access levels: **Basic**, **Basic \+ Test Plans**, or **Visual Studio Professional/Enterprise**. For more information about Azure DevOps Access Levels, see the [official Microsoft documentation](https://docs.microsoft.com/en-us/azure/devops/organizations/security/access-levels?view=azure-devops#supported-access-levels).
- You have **Reader** permission \(or higher\) for all SEI-relevant Azure DevOps projects. For more information about Azure DevOps permissions, see the [official Microsoft documentation](https://docs.microsoft.com/en-us/azure/devops/organizations/security/permissions-access?view=azure-devops).

Before you configure the **SEI Azure DevOps integration**, you must generate a **Personal Access Token**.

The SEI Azure DevOps integration only ingests projects accessible to the provided token. If access changes later, ingestion for those projects will stop until access is restored.
1. Sign in to your **Azure DevOps organization** with your **Microsoft account** using the following URL: `https://dev.azure.com/{yourorganisation}`.
2. Navigate to your **User Settings**:
  - Click on your profile picture in the top right corner.
  - Select **Security** from the dropdown menu.
  - Under **Personal Access Tokens**, click on the **\+ New Token** button.
3. In the **Organization** dropdown, select **All accessible organizations**.
Due to a limitation in Azure DevOps, the PAT token must be configured with the All accessible organizations scope to ensure Harness can retrieve the user data.
4. Configure the **Scopes** by choosing the required level of access for the token as given below.

If you have enabled an allowlist in your Azure DevOps account, certain Harness IP addresses must be added to it in order to allow communication between the Harness Platform and Azure DevOps. If the necessary IPs are not whitelisted, the integration may fail to authenticate or sync data properly.

To ensure your integration can work correctly, refer to the list of [Harness Platform IPs](../../../../../harness-platform/use-harness-platform/references/allowlist-harness-domains-and-ips.md) that may need to be whitelisted in your firewall.

#### Add the integrationDirect link to heading(add-the-integration)
1. In your **Harness Project**, select the **SEI Module**, and go to your **Account**.
2. Select **Integrations** under **Data Settings**.
3. Select **Available Integration**, locate the **Azure DevOps Services** integration, and select **Install**.
4. Select **Using OAuth** as the type of authentication to configure the integration. You are redirected to the Azure Devops platform, sign in with your Azure DevOps credentials to authenticate via OAuth.
5. Enter a **Name** for the integration.
6. The **Description** and **Tags** are optional.
7. Specify the **Azure DevOps Organizations** to associate with the integration. If left unspecified, all accessible organizations will be associated.
1. Select **Integrations** under **Data Settings**.
2. Select **Available Integration**, locate the **Azure DevOps Services integration**, and select **Install**.
3. Choose the authentication type as **Using Personal Access Token \(PAT\)** and click **Next** in the instructions page.
4. Configure and **Save** the integration.
  - Enter a **Name** for the integration.
  - The **Description** and **Tags** are optional.
  - Add the **Personal Access Token** you previously generated in Azure DevOps.
  - Select the specific Azure DevOps services you want to integrate:
   - Azure Boards
   - Azure Pipelines
   - Azure Repos
  - Click **Validate Connection** to validate the connection, and once successful, you will have the integration set up under the **Your Integrations** tab.
Different integrations will be automatically created for all the Azure DevOps services.
For example:
   - Azure integration - Boards for Azure Boards
   - Azure integration - Pipelines for Azure DevOps Pipelines
   - Azure integration - Repos for Azure DevOps Repos

After adding the integration, it may take up to 24 hours for data to fully sync to SEI. During this time, any widgets you set up in Insights may not display data until the sync is complete.

#### LimitationsDirect link to heading(limitations)
1. The Azure DevOps integration ingests and retains data for the last 90 days.
2. The SCM Rework metric, including the Rework widget, is not stable for the Azure DevOps integration.
3. Data for the following widgets \(duration metrics\) is not available:
  - CICD Job Duration Report
  - CICD Job Duration Single Stat
  - CICD Job Duration Trend Report
  - CICD Pipeline Jobs Duration Report
  - CICD Pipeline Jobs Duration Trend Report
4. The integration does not accurately reflect the pipeline stage status across the widgets.
5. If the access token used for the integration loses access to some projects \(i.e. when projects are removed or permissions change\), SEI will stop ingesting data from those projects. Data ingestion continues for the remaining accessible projects.
If project access is restored later, ingestion resumes **incrementally** for the newly accessible projects. Historical data will not be backfilled automatically, since SEI has no reference point for when to start ingestion.
To capture historical data for newly added projects, contact [Harness Support](../../../../../engineering-insights-classic/troubleshooting-and-resources/sei-support.md) to schedule a manual ingestion re-run for the selected projects.

#### See alsoDirect link to heading(see-also)
- [Reauthenticate](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/reauthenticate-integration.md)
- [Ingested data from Azure Repos](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/sei-azure-repos-datasheet.md)
- [Ingested data from Azure Pipelines](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/sei-azure-pipelines-datasheet.md)
- [Ingested data from Azure Boards](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/sei-azure-boards-datasheet.md)

| [Previous Boards Metadata](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/boards-metadata.md) | [Next Pipelines Metadata](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/azure-devops/pipelines-metadata.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure DevOps \(ADO\) is a Microsoft product that provides version control, reporting, requirements management, project management, automated builds, testing and release management capabilities. It covers the entire application lifecycle, and enables DevOps capabilities.

Use the SEI Azure DevOps Services integration to integrate SEI with ADO Services. SEI ingests pipelines, Git repos, Team Foundation Version Control \(TFVC\), and Azure Boards data from ADO Services.

Azure DevOps Services is a cloud offering. To integrate with the on-premises offering, Azure DevOps Server, you must use an [Ingestion Satellite](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/satellite-overview.md).