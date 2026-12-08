---
title: "resource-type-reference"
path: /harness-ai/use-harness-platform/platform-access-control/resource-type-reference.md
depth: 3
in_degree: 3
out_degree: 5
images_b64: 0
---
### Resource typesDirect link to heading(resource-types)

Resource types are grouped by the Harness module or platform area that owns them. Platform resource types are available to every module, and module resource types require a license for that module.

#### Harness PlatformDirect link to heading(harness-platform)

These resource types apply across Harness and are not specific to a single module.

Identifier

Permission key

`ACCOUNT`

`ORGANIZATION`

`PROJECT`

`CONNECTOR`

`DELEGATE`

`DELEGATECONFIGURATION`

`SECRET`

`AUDIT`

`DASHBOARDS`

`TEMPLATE`

`TICKET`

`FILE`

`VARIABLE`

`SMTP`

`SETTING`

`STREAMING_DESTINATION`

`MODULE`

`GITX_WEBHOOKS`

`CERTIFICATE`

`PROVIDER`

`RELEASES`

`INPUT_SET`

`BANNER`

`OIDC_ID_TOKEN`

`DATA_SINK`

`AI_RULES`

rules

`BRANDING`

`LLM_GATEWAY`

`USER`

`SERVICEACCOUNT`

`USERGROUP`

`ROLE`

`RESOURCEGROUP`

`LICENSE`

`AUTHSETTING`

`ACCESS_POLICIES`

`NOTIFICATION`

`NOTIFICATION_CHANNEL`

`NOTIFICATION_RULE`

`DEFAULT_NOTIFICATION_TEMPLATE_SET`

`GOVERNANCEPOLICY`

`GOVERNANCEPOLICYSETS`

`NETWORK_MAP`

#### Continuous Delivery and GitOpsDirect link to heading(continuous-delivery-and-gitops)

These resource types apply to pipelines, deployments, and GitOps.

`PIPELINE`

`SERVICE`

`ENVIRONMENT`

`ENVIRONMENT_GROUP`

`GITOPS_AGENT`

agent

`GITOPS_APP`

application

`GITOPS_REPOSITORY`

repository

`GITOPS_CLUSTER`

cluster

`GITOPS_GPGKEY`

gpgkey

`GITOPS_CERT`

cert

`GITOPS_APPLICATIONSET`

applicationset

`DEPLOYMENTFREEZE`

#### Code RepositoryDirect link to heading(code-repository)

These resource types apply to Harness Code Repository.

`CODE_REPOSITORY`

repo

#### Artifact RegistryDirect link to heading(artifact-registry)

These resource types apply to Harness Artifact Registry.

`ARTIFACT_REGISTRY`

artregistry

`ARTIFACT_FIREWALL_EXCEPTIONS`

firewallexceptions

`HAR_REGISTRY`

#### Security Testing OrchestrationDirect link to heading(security-testing-orchestration)

These resource types apply to Harness STO.

`STO_TESTTARGET`

testtarget

`STO_EXEMPTION`

exemption

`STO_ISSUE`

issue

`STO_SCAN`

scan

`STO_OVERRIDE`

override

#### Supply Chain SecurityDirect link to heading(supply-chain-security)

These resource types apply to Harness SCS.

`SSCA_REMEDIATION_TRACKER`

remediationtracker

`SSCA_ENFORCEMENT_EXEMPTION`

enforcementexemption

#### Feature FlagsDirect link to heading(feature-flags)

These resource types apply to the Harness Feature Flags module.

`FEATUREFLAG`

`FF_PROXYAPIKEY`

proxyapikey

`TARGET`

`TARGETGROUP`

#### Feature Management and ExperimentationDirect link to heading(feature-management-and-experimentation)

These resource types apply to Harness FME.

`FME_ENVIRONMENT`

`FME_TRAFFIC_TYPE`

`FME_FEATURE_FLAG`

`FME_SEGMENT`

`FME_LARGE_SEGMENT`

`FME_METRIC`

`FME_EXPERIMENT`

`FME_CONFIG`

`FME_AICONFIG`

#### Cloud & AI Cost ManagementDirect link to heading(cloud-and-ai-cost-management)

These resource types apply to Harness CACM, including AutoStopping and Cloud Asset Governance.

`CCM_OVERVIEW`

overview

`CCM_PERSPECTIVE`

perspective

`CCM_FOLDER`

folder

`CCM_BUDGET`

budget

`CCM_COSTCATEGORY`

costCategory

`CCM_UNIT_COST`

unitCost

`CCM_AUTOSTOPPINGRULE`

autoStoppingRule

`CCM_LOADBALANCER`

loadBalancer

`CCM_CURRENCYPREFERENCE`

currencyPreference

`CCM_CLOUD_ASSET_GOVERNANCE_RULE`

cloudAssetGovernanceRule

`CCM_CLOUD_ASSET_GOVERNANCE_RULE_SET`

cloudAssetGovernanceRuleSet

`CCM_CLOUD_ASSET_GOVERNANCE_RULE_ENFORCEMENT`

cloudAssetGovernanceEnforcement

`CCM_CLOUD_ASSET_GOVERNANCE_OVERVIEW`

cloudAssetGovernanceOverview

`CCM_CLOUD_ASSET_GOVERNANCE_ALERT`

cloudAssetGovernanceAlert

`CCM_DATA_SCOPE`

dataScope

`CCM_CLUSTER_ORCHESTRATOR`

clusterOrchestrator

`CCM_ANOMALIES`

anomalies

`CCM_RECOMMENDATIONS`

recommendations

`CCM_COMMITMENT_ORCHESTRATOR`

commitmentOrchestrator

`CCM_ANOMALIES_WHITELIST_RULE`

anomaliesWhitelistRule

#### Service Reliability ManagementDirect link to heading(service-reliability-management)

These resource types apply to Harness SRM.

`MONITOREDSERVICE`

`SLO`

`DOWNTIME`

`MONITORING_AGENT`

`METRIC_SOURCE`

#### Incident ResponseDirect link to heading(incident-response)

These resource types apply to Harness Incident Response.

`IRO_MANAGER`

`IRO_ALERT`

alert

`IRO_ALERT_RULE`

alertrule

`IRO_INCIDENT`

incident

`IRO_CONNECT_WORKSPACE`

iroworkspace

`IRO_RUNBOOK`

runbook

`IRO_SERVICE_DIRECTORY`

servicedirectory

`IRO_THIRD_PARTY_INTEGRATIONS`

thirdpartyintegrations

`IRO_ESCALATION_POLICY`

`IRO_SCHEDULE`

`IRO_SCHEDULE_OVERRIDE`

#### Resilience TestingDirect link to heading(resilience-testing)

These resource types apply to Harness Resilience Testing.

`CHAOS_HUB`

`CHAOS_INFRASTRUCTURE`

`CHAOS_EXPERIMENT`

`CHAOS_GAMEDAY`

`CHAOS_PROBE`

`CHAOS_FAULT`

`CHAOS_ACTION`

`CHAOS_IMAGE_REGISTRY`

`CHAOS_SECURITY_GOVERNANCE`

#### Continuous Error TrackingDirect link to heading(continuous-error-tracking)

These resource types apply to Harness CET.

`CET_AGENT`

agents

`CET_TOKEN`

token

`CET_CRITICAL_EVENT`

criticalevent

#### Internal Developer PortalDirect link to heading(internal-developer-portal)

These resource types apply to Harness IDP.

`IDP_CATALOG`

catalog

`IDP_ENVIRONMENT`

`IDP_ENVIRONMENT_BLUEPRINT`

environmentblueprint

`IDP_WORKFLOW`

workflow

`IDP_PLUGIN`

plugin

`IDP_SCORECARD`

scorecard

`IDP_LAYOUT`

layout

`IDP_CATALOG_ACCESS_POLICY`

catalogaccesspolicy

`IDP_INTEGRATION`

integration

`IDP_ADVANCED_CONFIGURATION`

advancedconfiguration

`IDP_AGGREGATION_RULE`

aggregationrule

#### Infrastructure as Code ManagementDirect link to heading(infrastructure-as-code-management)

These resource types apply to Harness IaCM.

`IAC_WORKSPACE`

workspace

`IAC_REGISTRY`

registry

`IAC_PROVIDER_REGISTRY`

providerregistry

`IAC_VARIABLE_SET`

variableset

#### AI DLC Insights and Software Engineering InsightsDirect link to heading(ai-dlc-insights-and-software-engineering-insights)

Every resource type in this group uses the `SEI_` identifier prefix and the `sei` permission key prefix, because AI DLC Insights \(AIDI\) evolved from Software Engineering Insights \(SEI\). The prefix does not tell you which capability a resource type belongs to, so the following tables separate them.

Note that an identifier does not always match the label you see in the product. For example, `SEI_CANVAS` controls Studio.

**AI DLC Insights**

These resource types apply to Harness AIDI. Go to [Harness RBAC for AI DLC Insights](../../../ai-dlc-insights/new-to-ai-dlc-insights/get-started/rbac.md) to review the scopes and out-of-the-box roles that use them.

Product label

`SEI_CANVAS`

Studio

`SEI_INSIGHTS_CATEGORY`

Insights Categories

`SEI_TEAMS`

Teams

`SEI_DATA_SETTINGS`

Data Settings

`SEI_DEVELOPERS`

Data Settings, developer records

`SEI_INTEGRATIONS`

Data Settings, integrations

`SEI_PROFILES`

Profiles

**Software Engineering Insights**

These resource types apply to Harness SEI 1.0. Go to [SEI roles and permissions](../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/access-control/sei-roles-and-permissions.md) to review the roles that use them.

`SEI_COLLECTIONS`

Collections

`SEI_INSIGHTS`

Insights

`SEI_CONFIGURATION_SETTINGS`

Configuration Settings

The `SEI_PANORAMA` \(seipanorama\) and `SEI_GOALS` \(seigoals\) resource types also exist in this namespace.

#### Database DevOpsDirect link to heading(database-devops)

These resource types apply to Harness Database DevOps.

`DB_SCHEMA`

schema

`DB_INSTANCE`

instance

#### Cloud Development EnvironmentsDirect link to heading(cloud-development-environments)

These resource types apply to Harness CDE Gitspaces.

`CDE_GITSPACE`

gitspace

`CDE_INFRAPROVIDER`

infraprovider

### Related articlesDirect link to heading(next-steps)
- [Permissions reference](../../../harness-ai/use-harness-platform/platform-access-control/permissions-reference.md): Permissions available for each resource type.

| [Previous Permissions reference](../../../harness-ai/use-harness-platform/platform-access-control/permissions-reference.md) | [Next Delegates](../../../harness-ai/use-harness-platform/delegates.md) |

Last updated 8 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic lists resource types relevant to [RBAC in Harness](../../../harness-ai/use-harness-platform/platform-access-control.md). Each resource type has an identifier used in APIs and YAML, and a permission key used to construct permission strings such as `core_pipeline_view`.