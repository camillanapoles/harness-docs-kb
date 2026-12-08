---
title: "serverless-deploy"
path: /continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package/serverless-deploy.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)
- The parameters available on the Serverless Deploy step.
- How the Deploy step captures rollback state and runs `serverless deploy`.
- Serverless V4 authentication requirements.
* * *

### Before you beginDirect link to heading(before-you-begin)

Ensure the following are in place before adding this step to your stage:
- A configured [Serverless service](../../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-services.md) with a manifest and artifact source.
- A configured [Serverless infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-infrastructure.md) with an AWS connector, region, and stage.
- The Serverless Package step must have run first to produce the packaged artifact.
- The stage runtime environment configured with a Kubernetes cluster connector. Go to [Serverless deployment](../../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-deployment.md) for setup details.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Serverless Deploy step.

Parameter

Required

Description

**Name**

Yes

Display name for this step in the stage canvas. Default: `Serverless Aws Lambda Deploy V2`.

**Container Registry**

A Harness Docker Registry connector pointing to the registry that hosts the step image.

**Image**

The `harness/serverless-plugin` image and tag to use. Use the same image as the Package step.

**Command Options**

No

Additional flags passed to `serverless deploy`, for example `--aws-s3-accelerate` or `--verbose`. Appended after `--stage` and `--region`.

**Pre-Execute Command**

Shell command that runs before the step logic.

**Environment Variables**

Key-value pairs injected into the container. For Serverless V4, add `SERVERLESS_ACCESS_KEY` here.
* * *

### How the step worksDirect link to heading(how-it-works)

The Deploy step runs two sub-steps:
1. **Download Artifact Action:** Downloads the primary artifact to `/harness/artifacts/primary/<filename>`. This step runs independently from the Package step's download because each step runs in its own container.
2. **Serverless Deploy Action:** Performs the full deployment sequence:
a. **Fetch current stack state \(Prepare Rollback\):** Runs `serverless print --format json` to read the service name from the manifest, then calls the AWS CloudFormation `DescribeStacks` API to capture the full stack state: template body, parameters, policy, tags, capabilities, rollback configuration, and role ARN. This state is saved automatically as a rollback property and passed to the Rollback step without any additional wiring. On a first deployment, `DescribeStacks` returns no stacks; the step logs `This is first time deployment` and proceeds. The Rollback step will exit without action if it is triggered for a first-time deployment.
b. **Run**`serverless deploy`**:** Executes `serverless deploy --stage <stage> --region <region>` in the manifest directory, appending any Command Options. The Serverless CLI creates or updates the CloudFormation stack and activates the new Lambda function versions.
c. **Record deployment results:** After a successful deploy, fetches the updated CloudFormation template to extract function names, ARNs, and API Gateway endpoints. These are logged and saved as step outputs.

The CloudFormation stack is named `<service>-<stage>`, where `<service>` is the `service:` field in `serverless.yaml` and `<stage>` is from the infrastructure definition.
* * *

### First deploymentDirect link to heading(first-deployment)

On a first deployment, no prior CloudFormation stack exists. The step detects this automatically and proceeds without rollback state. If the deployment fails, the Rollback step exits without action. Delete the incomplete stack from the AWS CloudFormation console before retrying.
* * *

### Serverless V4 authenticationDirect link to heading(v4-auth)

Serverless Framework V4 requires CLI authentication. Add a `SERVERLESS_ACCESS_KEY` environment variable to this step with a Harness secret that holds your Serverless access key.

**Breaking change in V4**

Upgrading from V3 to V4 requires adding `SERVERLESS_ACCESS_KEY` to the Package, Deploy, and Rollback steps. Existing V3 deployments should be tested before switching to V4 images.
* * *

### Serverless config file pathDirect link to heading(config-file)

If your manifest uses a non-default filename, set the **Serverless Config File Path** in the manifest's **Advanced** settings \(in the service configuration\). By default, Harness searches for `serverless.yml`, `serverless.yaml`, `serverless.json`, or `serverlessDefaultStack.yml`. The custom path is passed as `--config` to the CLI and applies to both the Package and Deploy steps.

**V4 and custom config files**

When using Serverless V4 with a custom config file path, remove any default `serverless.yml` from the same directory. V4 reads the default filename even when `--config` is set, and fails if the default file is invalid.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Serverless Rollback](../../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package/serverless-rollback.md) to review how rollback works when this step fails

| [Previous Step Library](../../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package.md) | [Next Serverless Rollback](../../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package/serverless-rollback.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Serverless Deploy step creates or updates the AWS CloudFormation stack for your Serverless service, registers the new Lambda function versions, and activates them. It runs after the Serverless Package step and is added automatically when you select the **Serverless Deployment With Rollback Strategy**.

**Step Template ID:** `serverlessDeployStep`

**Step YAML**

```bash
- name: Serverless Deploy
 id: serverlessDeployStep
 deploy:
  uses: serverlessDeployStep
  with:
   pre_exec_cmd: cd "$(echo ${PLUGIN_WORK_DIR} | tr -d '"' | sed 's:/*$::')" && npm install
   cmd_opts: --aws-s3-accelerate
```