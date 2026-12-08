---
title: "resource-types"
path: /harness-platform/use-harness-ai/connect-with-ai/index/resource-types.md
depth: 4
in_degree: 4
out_degree: 5
images_b64: 0
---
### PlatformDirect link to heading(platform)

Resource Type

List

Get

Create

Update

Delete

Execute Actions

`organization`

x

`project`
* * *

### Agent PipelinesDirect link to heading(agent-pipelines)

`agent`

`agent_run`
* * *

### PipelinesDirect link to heading(pipelines)

`pipeline`

`run`, `retry`

`execution`

`interrupt`

`trigger`

`pipeline_summary`

`input_set`

`runtime_input_template`

`approval_instance`

`approve`, `reject`
* * *

### ServicesDirect link to heading(services)

`service`
* * *

### EnvironmentsDirect link to heading(environments)

`environment`

`move_configs`
* * *

### ConnectorsDirect link to heading(connectors)

`connector`

`test_connection`

`connector_catalogue`
* * *

### InfrastructureDirect link to heading(infrastructure)

`infrastructure`
* * *

### SecretsDirect link to heading(secrets)

`secret`

Secret values are never returned. Go to [Approvals and safety](../../../../harness-platform/use-harness-ai/connect-with-ai/index/approvals-and-safety.md) to review the full safeguard list.
* * *

### Execution logsDirect link to heading(execution-logs)

`execution_log`
* * *

### Audit trailDirect link to heading(audit-trail)

`audit_event`
* * *

### DelegatesDirect link to heading(delegates)

`delegate`

`delegate_token`

`revoke`, `get_delegates`
* * *

### Code repositoriesDirect link to heading(code-repositories)

`repository`

`branch`

`commit`

`diff`, `diff_stats`

`file_content`

`blame`

`tag`

`repo_rule`

`space_rule`
* * *

### Artifact registriesDirect link to heading(artifact-registries)

`registry`

`artifact`

`artifact_version`

`artifact_file`
* * *

### TemplatesDirect link to heading(templates)

`template`
* * *

### DashboardsDirect link to heading(dashboards)

`dashboard`

`dashboard_data`
* * *

### Internal Developer Portal \(IDP\)Direct link to heading(internal-developer-portal-idp)

`idp_entity`

`scorecard`

`scorecard_check`

`scorecard_stats`

`scorecard_check_stats`

`idp_score`

`idp_workflow`

`execute`

`idp_tech_doc`
* * *

### Pull requestsDirect link to heading(pull-requests)

`pull_request`

`merge`

`pr_reviewer`

`submit_review`

`pr_comment`

`pr_check`

`pr_activity`
* * *

### Feature Management & Experimentation \(FME\)Direct link to heading(feature-management-and-experimentation-fme)

`fme_workspace`

`fme_environment`

`fme_feature_flag`

`kill`, `restore`, `archive`, `unarchive`

`fme_feature_flag_definition`

`fme_rollout_status`

`fme_rule_based_segment`

`fme_rule_based_segment_definition`

`enable`, `disable`, `change_request`

`feature_flag`

`toggle`
* * *

### GitOpsDirect link to heading(gitops)

`gitops_agent`

`gitops_application`

`sync`

`gitops_cluster`

`gitops_repository`

`gitops_applicationset`

`gitops_repo_credential`

`gitops_app_event`

`gitops_pod_log`

`gitops_managed_resource`

`gitops_resource_action`

`gitops_dashboard`

`gitops_app_resource_tree`

`gitops_argo_project`

`gitops_app_project_mapping`

`import`

`gitops_autocreate_log`
* * *

### Chaos EngineeringDirect link to heading(chaos-engineering)

`chaos_experiment`

`run`

`chaos_probe`

`enable`, `verify`

`chaos_experiment_template`

`create_from_template`

`chaos_infrastructure`

`chaos_experiment_variable`

`chaos_experiment_run`

`chaos_loadtest`

`run`, `stop`

`chaos_k8s_infrastructure`

`check_health`

`chaos_hub`

`chaos_fault`

`chaos_network_map`

`chaos_guard_condition`

`chaos_guard_rule`

`chaos_recommendation`

`chaos_risk`
* * *

### Cloud Cost Management \(CCM\)Direct link to heading(cloud-cost-management-ccm)

`cost_perspective`

`cost_breakdown`

`cost_timeseries`

`cost_summary`

`cost_recommendation`

`update_state`, `override_savings`, `create_jira_ticket`, `create_snow_ticket`

`cost_anomaly`

`cost_anomaly_summary`

`cost_category`

`cost_account_overview`

`cost_filter_value`

`cost_recommendation_stats`

`cost_recommendation_detail`

`cost_commitment`
* * *

### AI DLC Insights \(AIDI\)Direct link to heading(ai-dlc-insights-aidi)

`sei_metric`

`sei_productivity_metric`

`sei_dora_metric`

Pass `metric`: deployment\_frequency, change\_failure\_rate, mttr, lead\_time

`sei_team`

`sei_team_detail`

Pass `aspect`: integrations, developers, integration\_filters

`sei_org_tree`

`sei_org_tree_detail`

Pass `aspect`: efficiency\_profile, productivity\_profile, business\_alignment\_profile, integrations, teams

`sei_business_alignment`

`sei_ai_usage`

Pass `aspect`: metrics, breakdown, summary, top\_languages

`sei_ai_adoption`

Pass `aspect`: metrics, breakdown, summary

`sei_ai_impact`

Pass `aspect`: pr\_velocity, rework

`sei_ai_raw_metric`
* * *

### Software Supply Chain Assurance \(SCS\)Direct link to heading(software-supply-chain-assurance-scs)

`scs_artifact_source`

`artifact_security`

`scs_artifact_component`

`scs_artifact_remediation`

`scs_chain_of_custody`

`scs_compliance_result`

`code_repo_security`

`scs_sbom`
* * *

### Security Testing Orchestration \(STO\)Direct link to heading(security-testing-orchestration-sto)

`security_issue`

`security_issue_filter`

`security_exemption`

`approve`, `reject`, `promote`
* * *

### Access controlDirect link to heading(access-control)

`user`

`user_group`

`service_account`

`role`

`role_assignment`

`resource_group`

`permission`
* * *

### GovernanceDirect link to heading(governance)

`policy`

`policy_set`

`policy_evaluation`
* * *

### Deployment freezeDirect link to heading(deployment-freeze)

`freeze_window`

`toggle_status`

`global_freeze`

`manage`
* * *

### Service overridesDirect link to heading(service-overrides)

`service_override`
* * *

### SettingsDirect link to heading(settings)

`setting`
* * *

### Infrastructure as Code Management \(IaCM\)Direct link to heading(infrastructure-as-code-management)

`iacm_workspace`

`iacm_resource`

`iacm_variable_set`

`iacm_module`

`iacm_provider`

`iacm_resource` is read-only and lists Terraform/OpenTofu-managed resources and outputs for a workspace. `iacm_workspace` supports creation from scratch and from workspace templates. `iacm_provider` update uses the provider version API. Delete is not supported for any IaCM resource type. Go to [Harness MCP Server for IaCM](../../../../infrastructure-as-code-management/platform/platform-integrations/iacm-mcp.md) for example prompts and required RBAC permissions.
* * *

### VisualizationsDirect link to heading(visualizations)

Inline PNG chart visualizations rendered from Harness data. Use `include_visual=true` on supported tools to generate charts.

Description

How to generate

`visual_timeline`

Gantt chart of pipeline stage execution

`harness_diagnose` with `visual_type: "timeline"`

`visual_stage_flow`

DAG flowchart of pipeline stages and steps

`harness_diagnose` with `visual_type: "flow"`

`visual_health_dashboard`

Project health overview with status indicators

`harness_status` with `include_visual: true`

`visual_pie_chart`

Donut chart of execution status breakdown

`harness_list` with `visual_type: "pie"`

`visual_bar_chart`

Bar chart of execution counts by pipeline

`harness_list` with `visual_type: "bar"`

`visual_timeseries`

Daily execution trend over 30 days

`harness_list` with `visual_type: "timeseries"`

`visual_architecture`

Pipeline YAML architecture diagram

`harness_diagnose` with `visual_type: "architecture"`
* * *

### Related articlesDirect link to heading(related-articles)
- [Tools reference](../../../../harness-platform/use-harness-ai/connect-with-ai/index/tools-reference.md): Review the tools that operate on these resource types.
- [Environment variables](../../../../harness-platform/use-harness-ai/connect-with-ai/index/environment-variables.md): Filter which toolsets load at startup.
- [Prompt templates](../../../../harness-platform/use-harness-ai/connect-with-ai/index/prompt-templates.md): Use pre-built workflows that combine several resource types.

| [Previous Prompt Templates](../../../../harness-platform/use-harness-ai/connect-with-ai/index/prompt-templates.md) | [Next Approvals and Safety](../../../../harness-platform/use-harness-ai/connect-with-ai/index/approvals-and-safety.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness MCP Server organizes 142 resource types across 30 toolsets. Every resource type supports a subset of CRUD operations, and some also support execute actions. You can pass the resource type name to any tool through the `resource_type` parameter, and call `harness_describe` at runtime to confirm what a specific deployment exposes.

Go to to limit which of these load at startup.