---
title: "integrations-faqs"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/integrations/integrations-faqs.md
depth: 4
in_degree: 1
out_degree: 9
images_b64: 0
---
## Git and OAuthDirect link to heading(git-and-oauth)

What is PIE\_GITX\_OAUTH, and how does it relate to OAuth with Git in Harness?

`PIE_GITX_OAUTH` is a feature flag that enables OAuth integration with Git in Harness. When it is enabled, OAuth credentials are used for interactions with Git repositories.

Can I switch between OAuth and connector credentials for Git operations in Harness?

Yes, you can switch between OAuth and connector credentials. If OAuth is set and you want to use connector credentials, delete the OAuth configuration. Harness then prompts you to use the connector credentials when performing Git actions.

Go to [Git Experience OAuth integration](../../../../harness-platform/use-harness-platform/git-experience/oauth-integration.md) for more details.
* * *

## ServiceNowDirect link to heading(servicenow)

What could cause a failure to create a ServiceNow ticket from a template?

Check the following possibilities:
- The Harness app may not be installed in the ServiceNow instance used by the connector. Go to to verify the installation.
- The integrated user may not have the `x_harne_harness_ap.integration_user_role` permission. Go to [Create ServiceNow tickets in CD stages](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/create-service-now-tickets-in-cd-stages.md) to review the required permissions.
* * *

## TerraformDirect link to heading(terraform)

How many versions of Terraform does Harness support?

Harness supports the following Terraform versions: `v1.3.5`, `v1.1.9`, `v1.0.0`, `v0.15.5`, `v0.15.0`, and `v0.14.0`.

Go to [CD integrations](../../../../continuous-delivery/new-to-continuous-delivery/cd-integrations.md) to review the full version support list.
* * *

## Cloud provider integrationsDirect link to heading(cloud-provider-integrations)

Can I connect to a Databricks cluster?

Harness does not have a native Databricks integration. If you are using Terraform, define the access block by following the [Terraform Databricks provider authentication documentation](https://registry.terraform.io/providers/databricks/databricks/0.2.4/docs#authentication). The delegate hosting environment must have network access to communicate with Databricks.

Does Harness support OIDC for connecting to AWS and GCP?

Yes, Harness supports OIDC integration for and . Go to those connector references to configure OIDC authentication.
* * *

## Testing and CI integrationsDirect link to heading(testing-and-ci-integrations)

How do I integrate Docker Compose for integration testing into a CI pipeline?

Run services for integration in the background using a `docker-compose.yaml` file, then connect to those services via their listening ports. Running `docker-compose up` in CI with an existing `docker-compose.yaml` is possible, but it complicates the workflow and limits pipeline control, including the ability to execute each step, gather feedback, and implement failure strategies.

Does Harness support coverage testing in Python alongside split testing?

Yes, Harness supports code coverage testing alongside split testing in Python.

Go to [Code coverage in Harness CI](../../../../docs/continuous-integration/use-ci/run-tests/code-coverage.md) and [Split tests \(parallelism\) in Harness CI](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) for more details.
* * *

## Notifications and alertingDirect link to heading(notifications-and-alerting)

How do I use the Opsgenie plugin and integration with Harness to create alerts based on test case health?

Harness provides built-in notification mechanisms including Slack, email, Microsoft Teams, PagerDuty, and custom webhooks. To integrate Opsgenie, create a shell script step in your pipeline and call the [Opsgenie Alert API](https://docs.opsgenie.com/docs/alert-api) to create alerts based on the relevant test case health status.

Is there a way to create a GitHub repository tag in Harness?

You can use `curl` commands in a shell script step to create tags via the GitHub API. Go to the [GitHub tags API documentation](https://docs.github.com/en/rest/repos/tags?apiVersion=2022-11-28) to review the available endpoints.
* * *

## Approvals and workflowDirect link to heading(approvals-and-workflow)

Does Harness support using a JIRA ticket and its status as an approval gate for pipeline deployments?

Yes, you can use a JIRA ticket as an approval gate for all environments in a Harness pipeline. The ticket status or an update to a specific field can control whether Harness allows the deployment to proceed to the next environment.

Go to [Adding Jira approval stages and steps](../../../../harness-platform/use-harness-platform/approvals/adding-jira-approval-stages.md) for more details.

How do I implement conditional approval gates based on pipeline scan results?

Use conditional execution on an approval stage. Apply a JEXL expression to check the scan results, for example `<+scanResults.criticals> != 0`. For high severity issues, route the approval to both the team and higher-level approvers. For low severity issues, route it to the team only. This enables dynamic approval processes based on scan results.

Go to [Stage and step conditional execution settings](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/executions/step-and-stage-conditional-execution-settings.md) for more details.
* * *

## Service mesh integrationsDirect link to heading(service-mesh-integrations)

How does Harness integrate with Tetrate or Gloo for deployments?

Harness supports traffic shifting with any SMI-compliant service mesh, including Tetrate \(built on Istio\) and Gloo. Configure traffic routing steps in your pipelines using Harness to ensure smooth deployment workflows.
* * *

## Connectors and delegatesDirect link to heading(connectors-and-delegates)

Does Harness CD support platform connectivity for connectors without a delegate?

No, Harness CD does not support platform connectivity for connectors such as Artifactory, Docker, or AWS without a delegate. A delegate is required to facilitate the connection between Harness and these platforms. The delegate acts as a bridge, handling communication and ensuring secure, reliable interactions with external services.
* * *

## LogsDirect link to heading(logs)

What does exit status 1 mean in a Harness pipeline?

Exit status 1 typically signifies an error during execution. Common causes include build or compilation failures, test errors, deployment issues, or integration problems. Review the pipeline logs and error messages to diagnose the specific issue.

Does Harness truncate logs?

Yes, Harness truncates logs. Go to [Deployment logs and limitations](../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-logs-and-limitations.md) for more details.

| [Previous Integrations](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/integrations/cd-integrations.md) | [Next Provision infrastructure](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic answers common questions about integrations enabled by Harness Continuous Delivery and GitOps.