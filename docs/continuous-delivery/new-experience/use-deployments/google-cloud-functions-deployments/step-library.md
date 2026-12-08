---
title: "step-library"
path: /continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library.md
depth: 4
in_degree: 5
out_degree: 4
images_b64: 0
---
### Common step fieldsDirect link to heading(common-step-fields)

The following fields appear on every step:

Field

**Command Timeout**

Maximum time the step is allowed to run. Default is `10m`.

**Log Level**

Log verbosity. Default is `info`.
* * *

### Step placementDirect link to heading(step-placement)

The deploy and traffic shift steps belong in the stage's main **Execution** steps list, in the order the function should be deployed and traffic shifted. The rollback step belongs in the stage's **Rollback** steps list, typically inside a step group so it only runs when the stage fails.

In a managed strategy such as **Basic**, **Canary**, or **Blue-green**, Harness adds and wires these steps automatically, including the rollback step group and the expressions that pass data between steps. In a **Blank canvas** stage, no steps are added by default. Add the deploy, traffic shift, and rollback steps manually from this step library, and wire the expressions between them yourself.
* * *

### Plugin image referenceDirect link to heading(plugin-image-reference)

Each step runs a dedicated plugin image. The image is embedded in the step template and is not user-configurable.

Plugin image

Deploy

`harnessdev/google-cloud-function-deploy:0.0.2`

Traffic shift

`harnessdev/google-cloud-function-traffic-shift:0.0.2`

Rollback

`harnessdev/google-cloud-function-rollback:0.0.2`

| [Previous Blank canvas deployment](../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/blank-canvas.md) | [Next Google Cloud Functions Deploy](../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-deploy.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Each Google Cloud Functions step runs as a plugin that authenticates to Google Cloud using the infrastructure definition's connector, then calls the Google Cloud Functions and Cloud Run APIs to deploy, shift traffic, or roll back a function. Use these steps directly in a blank canvas stage, or let a managed strategy add and wire them automatically.

The following steps are available:

Step

Template ID

Description

[Google Cloud Functions deploy](../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-deploy.md)

`googleCloudFunctionDeployStep`

Creates or updates a Google Cloud Function \(Gen 2\) from a manifest and artifact source.

[Google Cloud Functions traffic shift](../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-traffic-shift.md)

`googleCloudFunctionTrafficShiftStep`

Shifts a percentage of traffic between revisions on the function's backing Cloud Run service.

[Google Cloud Functions rollback](../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-rollback.md)

`googleCloudFunctionRollbackStep`

Restores the function's previous serving traffic split on rollback.