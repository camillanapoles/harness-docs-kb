---
title: "blank-canvas"
path: /continuous-delivery/new-experience/use-deployments/google-cloud-run-deployments/basic/blank-canvas.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)
- When to use the blank canvas approach instead of the managed Basic or Canary strategies.
- Which Google Cloud Run steps are available for manual composition and what each does.
- How to deploy a Cloud Run Job using the blank canvas approach.
* * *

### Before you beginDirect link to heading(before-you-begin)
- **A Google Cloud Run service:** Go to [Google Cloud Run services](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-run-deployments/google-cloud-run-services.md) to set up a service with a manifest and artifact source.
- **A Google Cloud Run infrastructure:** Go to [Google Cloud Run infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-run-deployments/google-cloud-run-infrastructure.md) to connect a GCP project and region.
* * *

### When to use the blank canvas approachDirect link to heading(when-to-use-the-blank-canvas-approach)
- You need a custom step order not covered by Basic or Canary.
- You are deploying a Cloud Run Job.
- You want to add approvals, tests, or conditional steps between deployment actions.
* * *

### Set up a blank canvas stageDirect link to heading(set-up-a-blank-canvas-stage)
1. In your pipeline, add a **Deploy** stage with **Deployment Target** set to **Google Cloud Run**.
2. On the **Execution** tab, select **Blank Canvas** when prompted to choose a deployment strategy.
3. Click **\+ Add Step** to add individual steps in the order you need.

The following Google Cloud Run steps are available:

Step

Description

**Google Cloud Run Deploy**

Applies the service manifest using `gcloud run services replace`, optionally shifts all traffic, and saves rollback data internally.

**Google Cloud Run Traffic Shift**

Routes traffic to a specific revision using `gcloud run services update-traffic`. Configure the target distribution as a JSON object.

**Google Cloud Run Rollback**

Reverts to the pre-deployment revision configuration using rollback data saved by the Deploy step. Add this to the stage's rollback phase.

**Google Cloud Run Job**

Deploys or executes a Cloud Run Job using `gcloud run jobs replace` and `gcloud run jobs execute`.

**No Prepare Rollback step**

There is no Prepare Rollback step in the blank canvas step library. The Deploy step saves rollback data automatically. Add the Rollback step only to the stage's rollback phase, not to the main execution flow.
* * *

### Deploy a Cloud Run JobDirect link to heading(deploy-a-cloud-run-job)

Cloud Run Job deployments use the blank canvas approach. The Google Cloud Run Job step supports two modes:
- **Execute only:** set **Job Name** to run `gcloud run jobs execute` against an existing job definition.
- **Replace and execute:** leave **Job Name** empty to replace the job definition from the service manifest using `gcloud run jobs replace`, then execute the updated job.

Configure the following fields:

Field

**Job Name**

The name of the Cloud Run job to execute. When set, the step runs execute only. Leave empty to replace the job definition from the service manifest first.

**Replace Command Options**

Additional flags passed to `gcloud run jobs replace` \(for example, `--async --verbosity=debug`\). Only applies when **Job Name** is empty. Does not trigger replace on its own.

**Execute Command Options**

Additional flags passed to `gcloud run jobs execute` \(for example, `--update-env-vars=key1=value1`\).

GCP Connector, GCP Region, and GCP Project are available under **\+ More options**.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Google Cloud Run basic deployment](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-run-deployments/basic.md) for a managed single-revision deploy.
- Go to [Google Cloud Run canary deployment](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-run-deployments/basic/canary.md) for managed gradual traffic shifting.
- Go to [Step library](https://github.com/harness/harness-developer-hub/tree/main/3k-docs/delivery/continuous-delivery/use-deployments/google-cloud/google-cloud-run/step-library/README.md) for field references on individual steps.

| [Previous Canary deployment](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-run-deployments/basic/canary.md) | [Next Step Library](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-run-deployments/gcr-deploy.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The managed deployment strategies \(Basic and Canary\) add opinionated step sequences and automatic rollback tracking to your stage. The blank canvas approach lets you compose only the steps you need in the order that fits your workflow.

**Stage YAML**

The following example is a blank canvas stage that deploys a Cloud Run Job using the Google Cloud Run Job step:

```bash
- name: Deploy Google Cloud Run Job
 id: Deploy_Google_Cloud_Run_Job
 service:
  type: google-cloud-run
  items:
  - <service-id>
 environment:
  items:
  - id: <environment-id>
   deploy-to: all
 steps:
 - name: Google Cloud Run Job
  id: googleCloudRunJobStep
  deploy:
   uses: googleCloudRunJobStep
   with:
    replace_command_options: "--async --verbosity=debug"
    execute_command_options: "--update-env-vars=key1=value1"
 on-failure:
  errors: all
  action: stage-rollback
```