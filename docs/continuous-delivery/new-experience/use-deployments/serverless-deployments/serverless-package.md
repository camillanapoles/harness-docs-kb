---
title: "serverless-package"
path: /continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package.md
depth: 4
in_degree: 2
out_degree: 4
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)
- The parameters available on the Serverless Package step.
- How the Package step downloads the artifact and runs `serverless package`.
* * *

### Before you beginDirect link to heading(before-you-begin)

Ensure the following are in place before adding this step to your stage:
- A configured [Serverless service](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-services.md) with a manifest and artifact source.
- A configured [Serverless infrastructure](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-infrastructure.md) with an AWS connector, region, and stage.
- The stage runtime environment configured with a Kubernetes cluster connector. Go to [Serverless deployment](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-deployment.md) for setup details.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Serverless Package step.

Parameter

Required

Description

**Name**

Yes

Display name for this step in the stage canvas. Default: `Serverless Aws Lambda Package V2`.

**Container Registry**

A Harness Docker Registry connector pointing to the registry that hosts the step image.

**Image**

The `harness/serverless-plugin` image and tag to use, for example `harness/serverless-plugin:nodejs20.x-3.39.0-1.1.0-beta-linux-amd64`.

**Command Options**

No

Additional flags passed to `serverless package`, for example `--verbose`. Appended after `--stage` and `--region`.

**Pre-Execute Command**

Shell command that runs before the step logic. Use this to install dependencies or change directory.

**Environment Variables**

Key-value pairs injected into the container.
* * *

### How the step worksDirect link to heading(how-it-works)

By the time the Package step runs, the platform has already fetched and rendered the manifest. Harness Manifest Rendering copies the manifest files into the container at `/harness/<manifest-id>/<folder-path>/`, and Harness Manifest Templating resolves all Go template expressions \(including the artifact path\) in place.

The Package step runs two sub-steps:
1. **Download Artifact Action:** Downloads the primary artifact \(ZIP file or Docker image\) from the configured artifact source to `/harness/artifacts/primary/<filename>`. The download path is also available as the `ARTIFACT_DOWNLOAD_PATH` environment variable for use in subsequent steps.
2. **Serverless Package Action:** Runs `serverless package --stage <stage> --region <region>` in the manifest directory. The manifest at this point already contains the resolved artifact path, for example:

After packaging completes, the `.serverless/` directory contains the packaged artifacts and CloudFormation template, ready for the Deploy step.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Serverless Deploy](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package/serverless-deploy.md) to review the deployment step

| [Previous Serverless deployment](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-deployment.md) | [Next Serverless Deploy](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package/serverless-deploy.md) |

Last updated 2 months ago

Was this helpful?
```
package:
 artifact: /harness/artifacts/primary/handler1.zip
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Serverless Package step bundles your Lambda functions and prepares the CloudFormation template for upload to S3. It runs before the Serverless Deploy step and is added automatically when you select the **Serverless Deployment With Rollback Strategy**.

**Step Template ID:** `serverlessPackageStep`

**Step YAML**

```bash
- name: Serverless Package
 id: serverlessPackageStep
 deploy:
  uses: serverlessPackageStep
  with:
   pre_exec_cmd: cd "$(echo ${PLUGIN_WORK_DIR} | tr -d '"' | sed 's:/*$::')" && npm install
```