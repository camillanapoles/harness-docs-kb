---
title: "... build steps ..."
path: /ai-sre/ai-sre-for-administrators/set-up-change-management/sources/github-actions.md
depth: 4
in_degree: 4
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **Deploy Change Investigator setup:** Create build and deploy webhook integrations in AI SRE. Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to set up the webhook endpoints.
- **GitHub repository access:** Permission to edit workflows and add secrets.
- **Webhook URLs:** Copy the build and deploy webhook URLs from your AI SRE integrations.
* * *

### Store webhook URLs as secretsDirect link to heading(store-webhook-urls-as-secrets)

Store webhook URLs securely in GitHub:
1. In your repository, go to **Settings** > **Secrets and variables** > **Actions**.
2. Click **New repository secret**.
3. Create two secrets:
  - **Name:** `AISRE_BUILD_WEBHOOK_URL`
  - **Value:** Your build webhook URL from AI SRE
4. Click **Add secret**.
5. Repeat for deploy webhook:
  - **Name:** `AISRE_DEPLOY_WEBHOOK_URL`
  - **Value:** Your deploy webhook URL from AI SRE
* * *

### Configure build webhooksDirect link to heading(configure-build-webhooks)

Add a webhook step to your build workflow **after** the artifact is published.

#### Example: Docker build workflowDirect link to heading(example-docker-build-workflow)

#### GitHub context variablesDirect link to heading(github-context-variables)

GitHub Actions provides these context variables automatically:

Variable

Description

Example

`github.sha`

Full commit SHA

`ffac537e6cbbf934b08745a378932722df287a53`

`github.ref_name`

Branch or tag name

`main`

`github.repository`

Repository name

`org/repo`

`github.server_url`

`https://github.com`

`github.run_id`

Unique workflow run ID

`1234567890`

`github.actor`

User who triggered the workflow

`username`

`github.event.repository.name`

Repository name without org

`repo`
* * *

### Configure deploy webhooksDirect link to heading(configure-deploy-webhooks)

Add a webhook step to your deployment workflow **after** the deployment completes.

#### Example: Kubernetes deployment workflowDirect link to heading(example-kubernetes-deployment-workflow)

**DEPLOY STATUS IS RECORDED AS SUCCESS**

The stock Harness Deployment template records every deploy activity as `success`. Sending `"status": "FAILURE"` is accepted but does not create a failed-deployment record. Keep the failure webhook if you want the deploy event captured, but do not rely on the status value to distinguish failed deploys.

#### Multi-service deploymentsDirect link to heading(multi-service-deployments)

For workflows that deploy multiple services:
* * *

### Use semantic versionsDirect link to heading(use-semantic-versions)

If you use semantic versioning instead of commit SHAs:

#### With Docker metadata actionDirect link to heading(with-docker-metadata-action)
* * *

### Critical mapping requirementsDirect link to heading(critical-mapping-requirements)

The Deploy Change Investigator requires exact matches between build and deploy data:

Build webhook field

Deploy webhook field

Must match

`service.name`

`services[].service`

Yes

`artifact.version` or `service.version`

`services[].version`

**COMMON MISTAKES**
- **Version mismatch:** Build sends commit SHA, deploy sends semantic version, so there is no match.
- **Service name mismatch:** Build sends full repository name `org/repo`, deploy sends just `repo`, so there is no match.
- Use `${{ github.sha }}` in **both** build and deploy webhooks for consistency.
* * *

### Test webhooksDirect link to heading(test-webhooks)

#### Test build webhookDirect link to heading(test-build-webhook)

Trigger a build and confirm the webhook reaches AI SRE:
1. Push a commit or create a PR to trigger your build workflow.
2. Check the workflow run logs for the webhook curl command.
3. In the AI SRE left navigation, go to **Integrations**.
4. Click the **More** icon \(**...**\) on the BUILD integration.
5. Select **Debug** to view received webhook events.

#### Test deploy webhookDirect link to heading(test-deploy-webhook)

Trigger a deployment and confirm the webhook reaches AI SRE:
1. Trigger a deployment workflow.
2. Check the workflow logs for webhook execution.
3. In the AI SRE left navigation, go to **Integrations** > DEPLOY > **Debug**.
4. Verify the deploy webhook appears with correct payload.

#### Verify the connectionDirect link to heading(verify-the-connection)

After sending both build and deploy webhooks:
1. In the AI SRE left navigation, go to **Change Management**.
2. You should see deployment records linked to builds.
3. Click into a deployment to see:
  - Artifact versions
  - Commit SHAs
  - Linked PRs
* * *

### Reusable workflow exampleDirect link to heading(reusable-workflow-example)

Create a reusable workflow to standardize webhook notifications across repositories:

#### .github/workflows/notify-aisre.ymlDirect link to heading(githubworkflowsnotify-aisreyml)

#### Call the reusable workflowDirect link to heading(call-the-reusable-workflow)
* * *

### TroubleshootingDirect link to heading(troubleshooting)

GitHub Actions build webhook not received in AI SRE

Confirm the webhook URL secret is configured correctly in repository settings, verify the curl command runs in the workflow logs, ensure GitHub Actions runners allow outbound HTTPS, and check the JSON payload for syntax errors.

GitHub Actions deploy webhook received but changes not showing in AI SRE

Make sure services\[\].service in the deploy webhook exactly matches service.name in the build webhook, and services\[\].version exactly matches artifact.version or service.version. Confirm both webhooks were sent by checking the Debug view for both integrations.

GitHub Actions workflow fails at the AI SRE webhook step

Check that the secret is configured and spelled correctly, fix any JSON syntax error in the curl payload, and confirm the date command is available using date -u \+%Y-%m-%dT%H:%M:%SZ.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) for the complete setup guide.
- Go to [AI Agent RCA](../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/rca-change-agent.md) to learn how change detection works during incidents.
- Go to [Configure Jenkins](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jenkins.md) for webhook setup in Jenkins pipelines.

| [Previous GitHub](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/github.md) | [Next GitLab CI](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/gitlab-ci.md) |

Last updated 7 days ago

Was this helpful?
```perl
name: Build and Push

on:
 push:
  branches: [main, develop]
 pull_request:
  branches: [main]

env:
 REGISTRY: ghcr.io
 IMAGE_NAME: ${{ github.repository }}

jobs:
 build:
  runs-on: ubuntu-latest
  permissions:
   contents: read
   packages: write

  steps:
   - name: Checkout code
    uses: actions/checkout@v4
   - name: Set up Docker Buildx
    uses: docker/setup-buildx-action@v3
   - name: Log in to GitHub Container Registry
    uses: docker/login-action@v3
    with:
     registry: ${{ env.REGISTRY }}
     username: ${{ github.actor }}
     password: ${{ secrets.GITHUB_TOKEN }}
   - name: Extract metadata
    id: meta
    uses: docker/metadata-action@v5
    with:
     images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
     tags: |
      type=ref,event=branch
      type=ref,event=pr
      type=semver,pattern={{version}}
      type=sha,prefix={{branch}}-

   - name: Build and push Docker image
    uses: docker/build-push-action@v5
    with:
     context: .
     push: true
     tags: ${{ steps.meta.outputs.tags }}
     labels: ${{ steps.meta.outputs.labels }}
   - name: Send build webhook to AI SRE
    if: success()
    run: |
     curl "${{ secrets.AISRE_BUILD_WEBHOOK_URL }}" \

      -s \

      -H "Content-Type: application/json" \

      -d '{
       "artifact": {
        "name": "${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}",
        "version": "${{ github.sha }}"
       },
       "source": {
        "commitSha": "${{ github.sha }}",
        "kind": "branch",
        "value": "${{ github.ref_name }}",
        "repository_url": "${{ github.server_url }}/${{ github.repository }}"
       },
       "service": {
        "name": "${{ github.event.repository.name }}",
        "version": "${{ github.sha }}"
       },
       "buildId": "${{ github.run_id }}"
      }'
```
```bash
name: Deploy to Production

on:
 workflow_run:
  workflows: ["Build and Push"]
  types: [completed]
  branches: [main]

env:
 KUBE_NAMESPACE: production
 SERVICE_NAME: myapp

jobs:
 deploy:
  runs-on: ubuntu-latest
  if: ${{ github.event.workflow_run.conclusion == 'success' }}
   - name: Configure kubectl
    uses: azure/k8s-set-context@v3
    with:
     method: kubeconfig
     kubeconfig: ${{ secrets.KUBE_CONFIG }}
   - name: Deploy to Kubernetes
    run: |
     kubectl set image deployment/${{ env.SERVICE_NAME }} \

      ${{ env.SERVICE_NAME }}=ghcr.io/${{ github.repository }}:${{ github.sha }} \

     kubectl rollout status deployment/${{ env.SERVICE_NAME }} \

      -n ${{ env.KUBE_NAMESPACE }} \

      --timeout=5m

   - name: Send deploy webhook to AI SRE
    if: success()
    run: |
     curl "${{ secrets.AISRE_DEPLOY_WEBHOOK_URL }}" \

      -d '{
       "services": [{
        "service": "${{ env.SERVICE_NAME }}",
        "version": "${{ github.sha }}"
       }],
       "environments": ["production"],
       "changeId": "${{ github.run_id }}",
       "status": "SUCCESS",
       "deployedBy": "${{ github.actor }}",
       "deployTimestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"
      }'

   - name: Send failure webhook to AI SRE
    if: failure()
    run: |
     curl "${{ secrets.AISRE_DEPLOY_WEBHOOK_URL }}" \

      -d '{
       "services": [{
        "service": "${{ env.SERVICE_NAME }}",
        "version": "${{ github.sha }}"
       }],
       "environments": ["production"],
       "changeId": "${{ github.run_id }}",
       "status": "FAILURE",
       "deployedBy": "${{ github.actor }}",
       "deployTimestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"
      }'
```
-d '{
"services": [
{
"service": "frontend",
"version": "${{ needs.build-frontend.outputs.version }}"
},
{
"service": "backend",
"version": "${{ needs.build-backend.outputs.version }}"
},
{
"service": "worker",
"version": "${{ needs.build-worker.outputs.version }}"
}
],
"environments": ["production"],
"changeId": "${{ github.run_id }}",
"status": "SUCCESS",
"deployedBy": "${{ github.actor }}",
"deployTimestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"
}'
```
```php
- name: Extract metadata
id: meta
uses: docker/metadata-action@v5
with:
images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
tags: |
type=semver,pattern={{version}}
type=semver,pattern={{major}}.{{minor}}

- name: Send build webhook to AI SRE
if: success()
env:
VERSION: ${{ steps.meta.outputs.version }}
run: |
curl "${{ secrets.AISRE_BUILD_WEBHOOK_URL }}" \

-d '{
"artifact": {
"name": "${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}",
"version": "'$VERSION'"
},
"source": {
"commitSha": "${{ github.sha }}",
"kind": "tag",
"value": "${{ github.ref_name }}",
"repository_url": "${{ github.server_url }}/${{ github.repository }}"
},
"service": {
"name": "${{ github.event.repository.name }}",
"version": "'$VERSION'"
},
"buildId": "${{ github.run_id }}"
}'
```
```typescript
name: Notify AI SRE

on:
workflow_call:
inputs:
webhook_type:
required: true
type: string
description: 'build or deploy'
service_name:
required: true
type: string
service_version:
required: true
type: string
environment:
required: false
type: string
default: 'production'
secrets:
WEBHOOK_URL:
required: true

jobs:
notify:
runs-on: ubuntu-latest
steps:
   - name: Send build webhook
if: inputs.webhook_type == 'build'
run: |
curl "${{ secrets.WEBHOOK_URL }}" \

-d '{
"artifact": {
"name": "ghcr.io/${{ github.repository }}",
"version": "${{ inputs.service_version }}"
},
"source": {
"commitSha": "${{ github.sha }}",
"kind": "branch",
"value": "${{ github.ref_name }}",
"repository_url": "${{ github.server_url }}/${{ github.repository }}"
},
"service": {
"name": "${{ inputs.service_name }}",
"version": "${{ inputs.service_version }}"
},
"buildId": "${{ github.run_id }}"
}'

   - name: Send deploy webhook
if: inputs.webhook_type == 'deploy'
run: |
curl "${{ secrets.WEBHOOK_URL }}" \

-d '{
"services": [{
"service": "${{ inputs.service_name }}",
"version": "${{ inputs.service_version }}"
}],
"environments": ["${{ inputs.environment }}"],
"changeId": "${{ github.run_id }}",
"status": "SUCCESS",
"deployedBy": "${{ github.actor }}",
"deployTimestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"
}'
```
```
jobs:
build:
# ... build steps ...

notify-build:
needs: build
uses: ./.github/workflows/notify-aisre.yml
with:
webhook_type: build
service_name: myapp
service_version: ${{ github.sha }}
secrets:
WEBHOOK_URL: ${{ secrets.AISRE_BUILD_WEBHOOK_URL }}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure GitHub Actions workflows to send build and deployment data to the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md).