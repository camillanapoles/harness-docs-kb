---
title: "jira-data-center"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/jira-data-center.md
depth: 5
in_degree: 4
out_degree: 8
images_b64: 0
---
#### Authenticate with JiraDirect link to heading(authenticate-with-jira)

Before you configure the SEI Jira integration, you must generate an Atlassian API token.

**USE A SERVICE ACCOUNT**

The user creating the token must have read access to all projects that you want SEI to track, and the user must be able to search issues within the SEI-relevant projects.

Due to the scope of visibility required, consider using a managed service account, rather than a personal user account, to create the token.
1. Create an Atlassian API token. For instructions, go to the Atlassian documentation on [Managing API tokens for your Atlassian account](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/).
2. Make sure to copy the token somewhere that you can retrieve it when you configure the integration.

If you have enabled an allowlist in your Atlassian account, certain Harness IP addresses must be added to it in order to allow communication between the Harness Platform and Atlassian. If the necessary IPs are not whitelisted, the integration may fail to authenticate or sync data properly.

To ensure your integration can work correctly, refer to the list of [Harness Platform IPs](../../../../../harness-platform/use-harness-platform/references/allowlist-harness-domains-and-ips.md) that may need to be whitelisted in your firewall.

#### Add the Jira integrationDirect link to heading(add-the-jira-integration)

To integrate Harness SEI with Jira Data Center, choose your Jira type as Jira Data Center.

To connect with the on-prem instances of **Jira Software Data Center**, you can use the [Ingestion Satellite](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/run-the-satellite-container.md). The configuration process for the integration is similar to setting up the integration in the cloud but instead uses the ingestion satellite to communicate with the Atlassian server.

To set up the integration for the Jira Data Center:
1. In your **Harness Project**, go to the **SEI Module**, and select **Account**.
2. Select **Integrations** under **Data Settings**.
3. Select **Available Integrations**, locate the **Jira integration**, and select **Install**.
4. Select **Jira Software Data Center** as the integration type.
5. Choose the **Connect via Satellite** option.
6. Define the integration settings:
  - **Integration Name:** Name for your integration.
  - **Description \(optional\):** Add a description for the integration.
  - **Tags \(optional\):** Add tags for the integration if required.
7. Configure the integration settings and authentication:
  - Enter the URL of your Jira On-prem instance, for example, `<https://JIRA.ORGANIZATION-DOMAIN>`. Ensure it is a valid URL.
  - Select the authentication method. You can choose between **Using Jira Personal Access Token** \(recommended\) or **Jira Username** and **Password**.
  - If using a personal access token, enter the token.
  - If using a username and password, enter the username and associated password.
8. Configure advanced integration settings as needed:
  - Select your preferred time zone from the available options.
  - Choose which fields you want to exclude from ingestion.
You may want to exclude fields containing sensitive information like summary, description, and comments. Excluded fields will not be evaluated for hygiene or best practices compliance.
9. Once you have configured the integration, click **Download YAML File** to download the satellite.yml file.

Once you have downloaded the `satellite.yml` file, update it by following the instructions [here](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/run-the-satellite-container.md).

Here is a sample `satellite.yml` file which uses username and password for authentication.

Here is a sample `satellite.yml` file which uses a Personal Access Token for authentication.

The timezone field within the metadata should be in the Atlassian standard version.

To find the correct timezone, go to `https://<ORGANIZATION_ATLASSIAN_URL>/rest/api/2/myself`.

To set up the integration for the cloud instance of Jira Data Center, follow the steps below:
1. In your **Harness Project**, go to the **SEI Module**, and select **Account**.
2. Select **Integrations** under **Data Settings**.
3. Select **Available Integrations**, locate the **Jira integration**, and select **Install**.
4. Select **Jira Software Data Center** as the integration type.
5. Choose the **Connect via Cloud** option.
6. Define the integration settings:
  - **Integration Name:** Name for your integration.
  - **Description \(optional\):** Add a description for the integration.
  - **Tags \(optional\):** Add tags for the integration if required.
7. Configure the integration settings and authentication:
  - Enter the URL of your Jira On-prem instance, for example, `<https://JIRA.ORGANIZATION-DOMAIN>`. Ensure it is a valid URL.
  - Select the authentication method. You can choose between **Using Jira Personal Access Token** \(recommended\) or **Jira Username** and **Password**.
  - If using a personal access token, enter the token.
  - If using a username and password, enter the username and associated password.
8. Configure advanced integration settings as needed:
  - Select your preferred time zone from the available options.
  - Choose which fields you want to exclude from ingestion.
You may want to exclude fields containing sensitive information like summary, description, and comments. Excluded fields will not be evaluated for hygiene or best practices compliance.
9. Click **Validate Connection** to run the pre-flight checks and validate the connection. Once successful, you will have the integration set up under the **Your Integrations** tab.

#### TroubleshootingDirect link to heading(troubleshooting)

Here are some troubleshooting suggestions for Jira integrations.
- While using a username and password for authentication if the satellite fails to set up the connection, edit the generated `satellite.yml` file and use your Jira password as a value for `api_key` in the YAML and keep the `user_name` as is.

Test with the following curl command:
- While using the generated managed token \(Bearer token\) for authentication leave the `user_name` blank and use the managed token that you are generating for `api_key`.

ADFS-based authentication for JIRA using Satellite

ADFS \(Active Directory Federation Services\) is a Microsoft service that provides single sign-on authentication to users across multiple applications or systems. When integrating with Jira using ADFS-based authentication via Satellite, specific fields need to be configured in the `satellite.yml` file.

Update the `satellite.yml` file:

Remove:

Replace with:

Replace `<ADFS_PASSWORD>` with the actual password for the specified ADFS username. Ensure the rest of the file remains unchanged.

Field

Description

`authentication`

This field specifies the authentication method to be used, in this case, ADFS.

`adfs_url`

The URL of the ADFS server endpoint where authentication requests will be sent.

`adfs_client_id`

The client identifier or application ID assigned to your application in the ADFS configuration. It uniquely identifies your application to the ADFS server.

`adfs_resource`

The identifier of the resource for which the access token is being requested. In the context of Jira integration, it specifies the URI of the Jira OAuth API on the ADFS server.

`adfs_username`

The username used for authentication. This could be a service account or a specific user account authorized to access Jira via ADFS.

`adfs_password`

The password associated with the specified ADFS username. It is important to keep this information secure.

If you encounter issues with configuring the Ingestion Satellite, refer to the [Troubleshooting and FAQs](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/satellite-troubleshooting-and-faqs.md).

#### See alsoDirect link to heading(see-also)
- [Connect with Jira Data Center](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/jira-data-center.md)
- [Add custom hygiene misses](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/custom-hygiene-misses.md)
- [Configure custom field mapping](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/custom-fields.md)
- [Reauthenticate](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/reauthenticate-integration.md)
- [Ingested data](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/sei-jira-datasheet.md)

| [Previous Connect with Jira Cloud](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/sei-jira-integration.md) | [Next Add custom hygiene misses](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/custom-hygiene-misses.md) |

Last updated 6 days ago

Was this helpful?
```
satellite:
 tenant: <ACCOUNT_NAME>
 api_key: <SEI_API_KEY>
 url: "https://app.harness.io/gratis/sei/api"
 # Note that this URL is relative to the Environment of your Harness Account.

integrations:
 - id: '<INTEGRATION_ID>'
  url: '<ATLASSIAN_ORGANIZATION_URL>'
  username: <ATLASSIAN_USERNAME>
  application: jira
  api_key: <ATLASSIAN_PASSWORD>
  metadata:
   timezone: '<TIMEZONE>'
   sensitive_fields:
    - description
    - userDetails
jira:
 allow_unsafe_ssl: true
```
integrations:
 - id: '<INTEGRATION_ID>'
url: '<ATLASSIAN_ORGANIZATION_URL>'
application: jira
api_key: <ATLASSIAN_API_KEY>
metadata:
timezone: <ATLASSIAN_ACCOUNT_TIMEZONE>
sensitive_fields:
    - summary
    - description
jira:
allow_unsafe_ssl: true
```
```bash
curl -u "USERNAME:PASSWORD" -X GET "https://host:port/context/rest/api/search?jql=key-<JIRA_KEY>"
```
```bash
curl -H "Authorization: Bearer MANAGED_TOKEN" -X GET "https://host:port/context/rest/api/search?jql=key=<JIRA_KEY>
```
```
username:
api_key:
```
```
authentication: adfs
adfs_url: <ADFS_SERVER_ENDPOINT>
adfs_client_id: <CLIENT_IDENTIFIER> / <APPLICATION_ID>
adfs_resource: <RESOURCE_IDENTIFIER>
adfs_username: <ADFS_USERNAME>
adfs_password: <ADFS_PASSWORD>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Jira Data Center is the self-managed, enterprise edition of Jira. This page explains how you can integrate Harness Software Engineering Insights with Jira Data Center.