---
title: "import-agents"
path: /continuous-delivery/use-continuous-delivery/ai-agents-deployment/import-agents.md
depth: 3
in_degree: 1
out_degree: 7
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **Harness account with agent deployments enabled:** When the feature is enabled, **Agent Services** appears in the left navigation of the **Continuous Delivery & GitOps** module. Contact your account administrator or [Harness Support](mailto:support@harness.io) to enable `CDS_AGENT_RUNTIME_DEPLOYMENT`.
- **A connector with access to your cloud platform:** You need a connector already configured in Harness Settings. For AWS Agent Core, you need an AWS connector. For Google Agent Runtime, you need a GCP connector. Go to [AWS connector settings reference](../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector/aws-connector-settings-reference.md) or [Google Cloud connector settings reference](../../../harness-platform/use-harness-platform/connectors/cloud-providers/connect-to-google-cloud-platform-gcp.md) to create one.
- **Agents already deployed on the target runtime:** The agents must already exist on Google Agent Runtime or AWS Agent Core. Harness reads their configuration from the runtime at import time.
* * *

### Import an agentDirect link to heading(import-an-agent)
1. In the **Continuous Delivery & GitOps** module, select **Agent Services** in the left navigation.
2. Select **Import an Agent** in the top right of the listing page. The **Import an Agent** panel opens.
3. Under **Platform**, select the runtime where your agent is deployed:
  - **AWS Agent Core** — Bedrock AgentCore runtime
  - **Google Agent Runtime** — Vertex Agent Engine
4. Under **Connector**, select the connector for your cloud account. To add or manage connectors, go to **Settings**. The panel shows a note that connectors are configured in Settings.
5. Under **Scope**, provide the location details for your deployed agent. The fields differ by platform:
  - **AWS Agent Core:** Select the **Region** where the agent is deployed, for example `US East (N. Virginia)`.
  - **Google Agent Runtime:** Select the **Project** and then the **Location** where the agent is deployed.
6. In the **Agent** dropdown, select the agent you want to import. The dropdown lists all agents discovered in the selected scope, showing each agent's name and its platform identifier. If you do not see your agent, verify that the connector has the correct permissions for that scope.
7. In **Agent name**, review or edit the name that Harness will use for the imported Agent Service. Harness pre-fills this from the agent's name on the runtime. You can also edit the **Id** before importing. If you change the name from the discovered default, Harness records the mapping so that reconciliation during future redeployments correctly identifies the agent on the runtime.
8. Select **Import an agent**.

Harness creates the Agent Service and opens its **Summary** tab. The **About** section shows the agent description and artifact \(the container image URI\). The **Deployments** section is empty until you run a Harness-managed deployment for this agent.
* * *

### After importDirect link to heading(after-import)

Once an agent is imported, it appears in the **Agent Services** listing like any agent you registered from scratch. From the **Configuration** tab you can:
- Edit the image URI, execution role ARN, config variables, or AgentConfig manifest. Any changes take effect on the next deployment.
- Add or update the manifest. Go to for details on the manifest option for AWS Agent Core.

To manage the agent through a pipeline, create a pipeline with a Deploy stage that references the imported Agent Service, then set up an environment with an infrastructure definition that targets the same runtime. Go to [Google Agent Runtime: Canary deployment](../../../continuous-delivery/use-continuous-delivery/ai-agents-deployment/google-agent-runtime/canary-deployment.md) or [AWS Agent Core: Canary deployment](../../../continuous-delivery/use-continuous-delivery/ai-agents-deployment/aws-agent-core/canary-deployment.md) to set up the pipeline.

Importing an agent does not affect the running agent. Harness reads the configuration at import time, but the agent continues to run on the runtime until you trigger a Harness pipeline that deploys to the same infrastructure.
* * *

### Next stepsDirect link to heading(next-steps)

After importing an agent, configure an environment and pipeline to manage its deployments through Harness.
- [Google Agent Runtime: Environment](../../../continuous-delivery/use-continuous-delivery/ai-agents-deployment/google-agent-runtime/environment.md)
- [AWS Agent Core: Environment](../../../continuous-delivery/use-continuous-delivery/ai-agents-deployment/aws-agent-core/environment.md)

| [Previous Overview](../../../continuous-delivery/use-continuous-delivery/ai-agents-deployment/overview.md) | [Next Google Agent Runtime](../../../continuous-delivery/use-continuous-delivery/ai-agents-deployment/google-agent-runtime.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If your team already has AI agents running on Google Agent Runtime or AWS Agent Core, you do not need to redeploy them to bring them under Harness governance. The **Import an Agent** flow discovers agents already deployed on either runtime, registers them as Agent Services in Harness, and then lets you manage, promote, and roll back those agents through Harness pipelines going forward.

Agent deployments are behind the feature flag `CDS_AGENT_RUNTIME_DEPLOYMENT`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.