---
title: "platform-whats-supported"
path: /harness-ai/new-to-harness-platform/platform-whats-supported.md
depth: 2
in_degree: 3
out_degree: 54
images_b64: 0
---
### AuthenticationDirect link to heading(authentication)

Authentication is the process of verifying a user’s identity before granting access to an account. In Harness, administrators can configure authentication settings to control how users sign in and manage access to the organization’s account.

For additional details, refer to the [Authentication Overview](../../harness-ai/use-harness-platform/authentication.md).

SSO Type

SSO Providers

Authentication Supported

Authorization Supported \(Group Linking\)

SCIM Provisioning

[SAML 2.0](../../harness-ai/use-harness-platform/authentication/single-sign-on-saml.md)

Okta

Yes

Microsoft Entra ID

Others

No

OneLogin

[OAuth 2.0](../../harness-ai/use-harness-platform/authentication/single-sign-on-sso-with-oauth.md)

Github

N/A

GitLab

Bitbucket

Google

Azure

LinkedIn

LDAP \(Delegate connectivity needed\)

Active Directory

Coming soon

Open LDAP

Oracle LDAP
* * *

### DelegatesDirect link to heading(delegates)

The Delegate is a lightweight worker process packaged and distributed by Harness using different image types. Each Delegate image is identified by a delegate name, and the image type is specified using a tag.

Image Type

Image Tag

Image Description

DELEGATE

`yy.mm.xxxxx`

The release year, month, and version in dot-separated format. Supported on both NextGen and FirstGen Harness Platform.

DELEGATE-MINIMAL

`yy.mm.xxxxx.minimal`

The **minimal** tag is appended to the release year, month, and version in dot-separated format. Supported on both NextGen and FirstGen Harness Platform.

DELEGATE FIPS

`yy.mm.xxxxx-fips`

The release year, month, and version in dot-separated format.

FIPS \(Federal Information Processing Standard\) compliant images compatible only with [FIPS SMP](../../docs/self-managed-enterprise-edition/smp-fips-overview.md) and is not supported for SaaS environments.

DELEGATE FIPS-MINIMAL

`yy.mm.xxxxx.minimal-fips`

The **minimal-fips** tag is appended to the release year, month, and version in dot-separated format.

DELEGATE-LEGACY

`latest`

Delegate that auto upgrades with no flexibility to turn off auto upgrade \(DEPRECATED\)

**SDKs installed with Harness Delegate**

The Harness Delegate includes binaries for the SDKs that are required for deployments with Harness-supported integrations. These include binaries for Helm, ChartMuseum, `kubectl`, Kustomize, and so on.
1. **Kubernetes Deployments**: The following SDKs and tools are certified for Kubernetes deployments.
Manifest Type
Required Tool/SDK
Certified Version
Kubernetes
kubectl
v1.29.2
go-template
v0.4.1
Helm
kubectl
v1.27.0
helm
v3.11.0
Helm \(chart is stored in GCS or S3\)
kubectl
v1.27.0
helm
v3.11
chartmuseum
v0.8.2 and v0.12.0
Kustomize
kubectl
v1.27.0
kustomize
v5.0.4
OpenShift
kubectl
v1.27.0
oc
v4
2. **Native Helm deployments**: The following SDKs and tools are certified for [native helm deployments](../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/helm/native-helm-quickstart.md)
  - `helm` v3.11
  - `kubectl` v.1.27.0
`kubectl` is required if Kubernetes version is 1.16 or later.
3. **Install a delegate with custom SDK and third party tool binaries**
To support customization, Harness provides a Delegate image that excludes all third-party SDK binaries. This image is referred to as the **No Tools Image**. Using the No Tools Image along with the Delegate `YAML`, you can install the required SDK versions using an initialization script defined in the `INIT_SCRIPT` environment variable in the Delegate YAML.
Go to [Install a Delegate with third party custom tool binaries](../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/install-a-delegate-with-3-rd-party-tool-custom-binaries.md) to use the No Tools Delegate image and install specific SDK versions.

Go to the following documentation for additional information about the Delegate:
- [Delegate image types](../../harness-ai/use-harness-platform/delegates/delegate/delegate-concepts/delegate-image-types.md)
- [Deploy Delegate on Kubernetes](../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/overview.md)
- [Deploy Delegate on Docker](../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/overview.md)
- [Install Delegate minimal image without SDKs](../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/build-custom-delegate-images-with-third-party-tools.md)
- [Build custom Delegate images with third-party tools](../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/build-custom-delegate-images-with-third-party-tools.md)
* * *

### Git ExperienceDirect link to heading(git-experience)

[Harness Git Experience](../../harness-ai/use-harness-platform/git-experience/git-experience-overview.md) allows you to store your resource configurations, such as pipelines and input sets, in Git. You can use Git as the single source of truth and modify your configurations using your Git credentials.

Supported Git providers for Harness Git Sync include:
- GitHub
- Bitbucket Cloud
- Bitbucket Server
- Azure Repos, including Azure DevOps Server 2020 and newer
- GitLab

Supported Harness resources \(entities\) in Git using Harness Git Experience:
<details>
<summary>Menu</summary>

- [Pipelines](../../harness-ai/use-harness-platform/git-experience/manage-a-harness-pipeline-repo-using-git-experience.md)
- [Input sets](../../harness-ai/use-harness-platform/git-experience/manage-input-sets-in-simplified-git-experience.md)
- [Templates](../../harness-ai/use-harness-platform/templates/template.md)
- [Services](../../harness-ai/use-harness-platform/git-experience/manage-services-using-git-experience.md)
- [Environments](../../harness-ai/use-harness-platform/git-experience/manage-environments-infra-definitions.md)
- [Infrastructure Definitions](../../harness-ai/use-harness-platform/git-experience/manage-environments-infra-definitions.md)
- [Overrides](../../continuous-delivery/use-continuous-delivery/cd-building-blocks/environments/service-overrides.md)
- [OPA policies](../../harness-ai/use-harness-platform/governance/policy-as-code/configure-gitexperience-for-opa.md)
- [Monitored services](../../harness-ai/use-harness-platform/git-experience/gitx-monitored-services.md), including monitored services created from templates
- [Internal Developer Portal catalog entities](../../internal-developer-portal/use-idp/git-experience/gitx-journey.md)

</details>

Artifact Source templates are not supported with Git Experience.
* * *

### Notifications and collaborationDirect link to heading(notifications-and-collaboration)

Notifications are used to alert your team of new, resurfaced, or critical events. With notifications, you can ensure your team is aware of important events that require action.

Supported notifications methods and collaboration tools:
- [Slack](../../harness-ai/use-harness-platform/notifications-alerts-and-banners/notifications/send-notifications-using-slack.md)
- [Email](../../harness-ai/use-harness-platform/notifications-alerts-and-banners/notifications/add-smtp-configuration.md)
- [Microsoft Teams](../../harness-ai/use-harness-platform/notifications-alerts-and-banners/notifications/send-notifications-to-microsoft-teams.md).
- [PagerDuty](../../harness-ai/use-harness-platform/notifications-alerts-and-banners/notifications/notifications-overview.md)
- [Webhook](../../harness-ai/use-harness-platform/notifications-alerts-and-banners/notifications/notifications-overview.md)

Harness supports approvals for these collaboration tools:
- [Jira](../../harness-ai/use-harness-platform/approvals/adding-jira-approval-stages.md): Supports on-premise version < 9.0.
To enable support for Jira on-premise version 9.0 or later, turn on the feature flag `SPG_USE_NEW_METADATA`.
- [ServiceNow](../../harness-ai/use-harness-platform/approvals/service-now-approvals.md): Supports [Utah](https://docs.servicenow.com/bundle/utah-release-notes/page/release-notes/family-release-notes.md) version and earlier.

For other providers, you can use [custom approvals](../../harness-ai/use-harness-platform/approvals/custom-approvals.md) or [manual approvals](../../harness-ai/use-harness-platform/approvals/adding-harness-approval-stages.md)
* * *

### Software Bill of Materials \(SBOM\) and Open Source Software \(OSS\) componentsDirect link to heading(software-bill-of-materials-sbom-and-open-source-software-oss-components)

The Harness Software Bill of Materials \(SBOM\) provides detailed information about all the packages used to build Harness software. SBOMs are available in CycloneDX format and include key details for each package, such as:
- **Name**: The package or component name.
- **Version**: The specific version used.
- **Licenses**: Licensing information for the package.
- **Supplier**: The vendor or source of the package.
- **Relationships**: Dependencies and connections between packages.

This information helps organizations understand the composition of Harness software, assess licensing, and manage security or compliance requirements effectively.

For detailed information about the SBOM/OSS component list used by Harness, visit the [Harness Trust Center](https://trust.harness.io/).
* * *

### Role-based access control \(RBAC\)Direct link to heading(role-based-access-control-rbac)

Role-based access control \(RBAC\) lets you control who can access your resources and what actions they can perform on the resources. To do this, a Harness account administrator assigns resource-related permissions to members of user groups.

Harness supports managing Role-Based Access Control \(RBAC\) through SCIM \(System for Cross-Domain Identity Management\). This allows you to automate the provisioning and de-provisioning of users and groups from your identity provider, ensuring that access permissions stay up-to-date and consistent across your organization.
- [Okta](../../harness-ai/use-harness-platform/platform-access-control/provision-users-with-okta-scim.md)
- [Microsoft Entra ID](../../harness-ai/use-harness-platform/platform-access-control/provision-users-and-groups-using-azure-ad-scim.md)
- [OneLogin](../../harness-ai/use-harness-platform/platform-access-control/provision-users-and-groups-with-one-login-scim.md)

Go to [Role-Based Access Control \(RBAC\) in Harness](../../harness-ai/use-harness-platform/platform-access-control.md) to configure roles and permissions.
* * *

### Resource hierarchyDirect link to heading(resource-hierarchy)

The Harness Platform is structured hierarchically with three levels of access: Account, Organization \(Org\), and Project. Each level can have its own set of permissions configured, allowing for delegation of responsibilities to various teams. This approach facilitates efficient organization and management of resources, enabling granular access control that is both scalable and easy to manage.

#### ScopesDirect link to heading(scopes)
- **Account** is the highest level. It is your Harness account, and it encompasses all the resources within your Harness subscription.
- **Organization** encompasses projects, resources, and users in a specific domain or business unit. This allows for the management of resources and permissions unique to an organization, separate from other areas of the account.
- **Project** contains related resources, such as apps, pipelines, and environments. This allows for the management of resources and permissions specific to a particular project, separate from the larger org \(business unit\) and account.

The scope at which you create a resource determines its availability and visibility.
- **Account scope**: Resources are available to all organizations and projects within the account.
- **Organization scope**: Resources are available only to that organization and its projects, not to other organizations or the account as a whole.

Choosing the appropriate scope helps you control access and prevent unauthorized use. Go to [Create organizations and projects](../../harness-ai/new-to-harness-platform/get-started.md) to set up organizations and projects at the right scope.

#### Resources across scopesDirect link to heading(resources-across-scopes)

The table below lists resources and their availability at different scopes in Harness:

**Resources**

**Account**

**Org**

**Project**

**Pipeline**

**Services**

**Environments**

**Git Management**

**Connectors**

**Secrets**

**SMTP Configuration**

**Templates**

**Audit Trail**

**Delegates**

**Governance**
* * *

### Secrets managementDirect link to heading(secrets-management)

Harness offers a built-in Secret Management feature for securely storing and using encrypted secrets. Additionally, the platform supports cloud provider secret management services, as shown in the table below.

Provider Name

Key Encryption Support

Encrypted Data Stored with Harness

Support for Referencing Existing Secrets

[AWS KMS](../../harness-ai/use-harness-platform/secrets/secrets-management/add-an-aws-kms-secrets-manager.md)

[AWS Secret Manager](../../harness-ai/use-harness-platform/secrets/secrets-management/add-an-aws-secret-manager.md)

[Hashicorp Vault](../../harness-ai/use-harness-platform/secrets/secrets-management/add-hashicorp-vault.md)

[Azure Key Vault](../../harness-ai/use-harness-platform/secrets/secrets-management/azure-key-vault.md)

[Google KMS](../../harness-ai/use-harness-platform/secrets/secrets-management/add-google-kms-secrets-manager.md)

For more information, see [Secrets Management overview](../../harness-ai/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md).
* * *

### Supported browsersDirect link to heading(supported-browsers)

The following desktop browsers are supported:
- **Chrome**: latest version
- **Firefox**: latest version
- **Safari**: latest version
- All Chromium-based browsers.

Mobile browsers are not supported.
* * *

### Supported screen resolutionDirect link to heading(supported-screen-resolution)

Minimum supported screen resolution is **1440x900**.
* * *

### The Update Framework \(TUF\)Direct link to heading(the-update-framework-tuf)

The Update Framework \(TUF\) is an open source specification for that provides instructions on how to organize, sign, and interact with metadata to secure package managers.

Harness provides native **TUF \(The Update Framework\)** support through the following capabilities:
- **Deployment Templates**
 - [Deployment Templates](../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/custom/custom-deployment-tutorial.md) use shell scripts to connect to target platforms, gather host information, and execute deployment steps.
 - Deployment Templates can obtain the metadata required for TUF, and generate and validate signatures throughout the software lifecycle.
- **OCI Image Registry Support**
 - TUF recommends using an OCI-compliant container registry. Harness supports this via the .
- **Secrets and Key Management**
 - Harness enforces token and key rotation as part of best practices for secrets management. Go to to rotate your API tokens.
- **Continuous Verification**
 - TUF recommends verifying deployments to ensure integrity. Harness supports this via [Continuous Verification](../../continuous-delivery/use-continuous-delivery/verify-deployments/verify-deployments-with-the-verify-step.md).
* * *

### Active Platform feature flagsDirect link to heading(active-platform-feature-flags)

Few Harness Platform features are released behind feature flags to gather feedback from specific customers before a general release. Feature development status is categorized as .

To enable a feature flag in your Harness account, contact [Harness Support](mailto:support@harness.io).

The following table describes active feature flags relevant to Harness Platform.

Flag

Description

`PL_NO_EMAIL_FOR_SAML_ACCOUNT_INVITES`

When activated, it prevents sending email invitations to users of accounts using SSO for authentication during onboarding.

`PL_LDAP_PARALLEL_GROUP_SYNC`

Enable User Group sync operation to fetch data from the LDAP server in parallel. Only enable this if the LDAP server can handle the load.

`PL_NEW_SCIM_STANDARDS`

Enabling the `PL_NEW_SCIM_STANDARDS` feature flag ensures compliance with SCIM 2.0 standards by including the meta fields `createdAt`, `lastUpdated`, `version`, and `resourceType` in CRUD operation responses on users or user groups.

`PL_USE_CREDENTIALS_FROM_DELEGATE_FOR_GCP_SM`

Enabling this Feature Flag will let you use delegate credentials to access the Google Cloud Platform Secret Manager.

`PL_DELEGATE_TASK_CAPACITY_CHECK`

When enabled, account tasks will be broadcasted until timeout. The default behavior is to broadcast tasks up to 3 times to delegates.

`PL_FAVORITES`

Allows you to set the frequently accessed projects and connectors as favorites. Go to [Set favorites](../../harness-ai/use-harness-platform/favorites/set-favorites.md) to configure favorites.

`PL_ALLOW_TO_SET_PUBLIC_ACCESS`

Allows pipeline executions marked for access to public view without authentication. You can share execution URLs, including console logs, without requiring users to sign in. Go to [Allow public access to pipeline executions](../../harness-ai/use-harness-platform/pipelines/executions-and-logs/allow-public-access-to-executions.md) to configure public access to pipeline executions.

`PL_HIDE_ACCOUNT_LEVEL_MANAGED_ROLE`, `PL_HIDE_ORGANIZATION_LEVEL_MANAGED_ROLE`, `PL_HIDE_PROJECT_LEVEL_MANAGED_ROLE`

This feature flag is used to hide managed roles at various levels: account level, organization level, and project level. Existing role bindings for managed roles will still exist for users, but new role bindings with managed roles will not be allowed when the feature flag is enabled. The managed roles will not show up in the list of roles available at the respective scopes. Go to [Manage Roles](../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md) to manage roles

| [Previous Get Started](../../harness-ai/new-to-harness-platform/get-started.md) | [Next Authentication](../../harness-ai/use-harness-platform/authentication.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides an overview of the technologies, features, and integrations supported by Harness to deploy and verify applications.

Go to the following documentation to review **What's Supported** for other Harness modules:
<details>
<summary>Links</summary>

- [Continuous Delivery and GitOps](../../continuous-delivery/new-to-continuous-delivery/cd-integrations.md)
- [Continuous Integration](../../continuous-integration/new-to-harness-ci/ci-supported-platforms.md)
- [Continuous Verification](../../continuous-delivery/use-continuous-delivery/verify-deployments/verify-deployments-with-the-verify-step.md)
- [Cloud Cost Management](../../cloud-cost-management/resources/whats-supported.md)
- [Chaos Engineering](https://app.gitbook.com/s/lSkpbpeYJ3rfGUkIrcyQ)
- [Continuous Error Tracking](../../continuous-error-tracking/whats-supported.md)
- [Feature Flags](../../feature-flags-classic/new-to-feature-flags-classic/ff-supported-platforms.md)
- [Feature Management Experimentation](../../feature-management-experimentation/troubleshooting-and-resources/whats-supported.md)
- [Infrastructure As Code Management](../../infrastructure-as-code-management/troubleshooting-and-resources/whats-supported.md)
- [Internal Developer Portal](../../internal-developer-portal/new-to-idp/whats-supported.md)
- [Security Testing Orchestration](../../security-testing-orchestration/new-to-sto/sto-whats-supported/sto-deployments.md)
- [Service Reliability Management](../../service-reliability-management/new-to-srm/srm-whats-supported.md)
- [AI DLC Insights](../../engineering-insights-classic/troubleshooting-and-resources/sei-supported-platforms.md)
- [Supply Chain Security](../../software-supply-chain-assurance/new-to-scs/ssca-supported.md)

</details>


Go to the following resources for supported technologies and features for the **Self-Managed Enterprise Edition**:
- [Overview](../../self-managed-enterprise-edition/new-to-self-managed-enterprise-edition/smp-overview.md)
- [What's Supported](../../self-managed-enterprise-edition/new-to-self-managed-enterprise-edition/smp-supported-platforms.md)