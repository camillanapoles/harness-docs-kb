---
title: "google-cloud-functions-rollback"
path: /continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-rollback.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **A Google Cloud Functions service:** Go to [Google Cloud Functions services](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-services.md) to set up a service with a manifest and artifact source.
- **A Google Cloud Functions infrastructure definition:** Go to [Google Cloud Functions infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-infrastructure.md) to connect a Google Cloud account and configure authentication.
* * *

### How the rollback step worksDirect link to heading(how-the-rollback-step-works)

When the step runs, Harness executes the following actions in order:
1. Authenticates with Google Cloud using the connector configured on the infrastructure definition.
2. Reads **Cloud Function Name** and **Previous Traffic Split** from the rollback data saved by the deploy step.
3. For subsequent deployments, restores the previous serving traffic split on the backing Cloud Run service.

**First-deployment rollback behavior is unconfirmed**

For a function's first deployment, there is no previous revision to restore traffic to. The exact outcome, such as whether Harness leaves the new revision in place, routes it to zero traffic, or deletes it, has not been verified against a real execution log. Verify this against your own environment before relying on it.
* * *

### Rollback fieldsDirect link to heading(rollback-fields)

The following fields configure which function the rollback step restores traffic for.

Field

Default

Description

**Cloud Function Manifest Path**

`${{runtime.manifestPath}}`

The rendered Cloud Function manifest path, used to identify the function configuration during rollback.

**Cloud Function Name**

`${{rollback.data.FUNCTION_NAME}}`

The function to roll back. Auto-resolved from the deploy step's rollback data.

**Previous Traffic Split**

`${{rollback.data.ACTIVE_CLOUD_RUN_REVISIONS}}`

The revision and traffic percentage that were active before the deployment. Auto-resolved from the deploy step's rollback data.

**GCP Connector**

—

The Google Cloud connector used to authenticate and roll back. Required.

**GCP Region**

`${{infra.region}}`

The Google Cloud region of the function. Auto-resolved from the infrastructure definition.

**GCP Project**

`${{infra.project}}`

The Google Cloud project of the function. Auto-resolved from the infrastructure definition.

**Command Timeout**

`10m`

Maximum time for the step to complete.

**Log Level**

`info`

Log verbosity for the step execution.

**Advanced section**

The step template also has a collapsible **Advanced** section for additional overrides not covered above.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Google Cloud Functions step library](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library.md) for the full list of available steps.
- Go to [Basic](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/basic.md) to use this step in a managed strategy.

| [Previous Google Cloud Functions Traffic Shift](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-traffic-shift.md) | [Next AWS Lambda](../../../../../continuous-delivery/new-experience/use-deployments/aws-lambda-deployments.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The rollback step restores the previous serving traffic split on a Google Cloud Function's backing Cloud Run service. It reads rollback data saved by the deploy step, so it must run in the stage's rollback steps, after a deploy step has run in the same stage.

**Step Template ID:** `googleCloudFunctionRollbackStep`

**Step YAML**

Minimal form:

```
- name: Google Cloud Function Rollback
 id: googleCloudFunctionRollbackStep
 deploy:
  uses: googleCloudFunctionRollbackStep
  with:
   function_name: ${{rollback.data.FUNCTION_NAME}}
   active_cloud_run_revisions: ${{rollback.data.ACTIVE_CLOUD_RUN_REVISIONS}}
```
With explicit overrides:

```
- name: Google Cloud Function Rollback
 id: googleCloudFunctionRollbackStep
 deploy:
  uses: googleCloudFunctionRollbackStep
  with:
   function_name: ${{rollback.data.FUNCTION_NAME}}
   active_cloud_run_revisions: ${{rollback.data.ACTIVE_CLOUD_RUN_REVISIONS}}
   command_timeout: 15m
   log_level: debug
```