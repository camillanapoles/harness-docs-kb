---
title: "Deployment steps here"
path: /ai-sre/ai-sre-for-administrators/set-up-change-management/sources/circleci.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **Deploy Change Investigator setup:** Build and deploy webhook integrations created in AI SRE. Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to create webhook endpoints.
- **CircleCI project access:** Permission to edit `.circleci/config.yml` and manage environment variables.
- **Webhook URLs:** Build and deploy webhook URLs from the AI SRE integrations page.
* * *

### Store webhook URLs as environment variablesDirect link to heading(store-webhook-urls-as-environment-variables)

Store webhook URLs securely in CircleCI project settings:
1. Navigate to your project in the CircleCI dashboard.
2. Click **Project Settings**.
3. Select **Environment Variables**.
4. Click **Add Environment Variable**.
5. Create build webhook variable:
  - **Name:** `AISRE_BUILD_WEBHOOK_URL`
  - **Value:** Build webhook URL from AI SRE
6. Click **Add Environment Variable**.
7. Create deploy webhook variable:
  - **Name:** `AISRE_DEPLOY_WEBHOOK_URL`
  - **Value:** Deploy webhook URL from AI SRE
* * *

### Configure build webhooksDirect link to heading(configure-build-webhooks)

Add a webhook step to your build job after artifacts are published.

#### Docker build workflowDirect link to heading(docker-build-workflow)
* * *

### CircleCI environment variablesDirect link to heading(circleci-environment-variables)

CircleCI provides these environment variables automatically:

Variable

Description

Example

`CIRCLE_SHA1`

Full commit SHA

`ffac537e6cbbf934b08745a378932722df287a53`

`CIRCLE_BRANCH`

Branch name

`main`

`CIRCLE_PROJECT_REPONAME`

Repository name

`myapp`

`CIRCLE_PROJECT_USERNAME`

GitHub or Bitbucket username

`myorg`

`CIRCLE_REPOSITORY_URL`

Git repository URL

`https://github.com/myorg/myapp`

`CIRCLE_WORKFLOW_ID`

Unique workflow identifier

`abc123-def456-ghi789`

`CIRCLE_BUILD_NUM`

Build number

`1234`

`CIRCLE_USERNAME`

User who triggered build

`username`

Access variables using shell syntax: `$CIRCLE_SHA1`
* * *

### Configure deploy webhooksDirect link to heading(configure-deploy-webhooks)

Add webhook steps to deployment jobs after deployment completes.

#### Kubernetes deployment workflowDirect link to heading(kubernetes-deployment-workflow)

**DEPLOY STATUS IS RECORDED AS SUCCESS**

The stock Harness Deployment template records every deploy activity as `success`. Sending a `FAILURE` status is accepted but does not create a failed-deployment record. Keep the failure webhook if you want the deploy event captured, but do not rely on the status value to distinguish failed deploys.
* * *

### Step execution conditionsDirect link to heading(step-execution-conditions)

Control when steps execute using `when` attribute:

Condition

When it runs

`when: on_success`

Previous steps succeeded

`when: on_fail`

Previous steps failed

`when: always`

Runs regardless of status

Example with conditions:
* * *

### Multi-service deploymentsDirect link to heading(multi-service-deployments)

For workflows that deploy multiple services, send all services in one webhook:
* * *

### Reusable commandsDirect link to heading(reusable-commands)

Create reusable commands to standardize webhook notifications:
* * *

### Workflow filtersDirect link to heading(workflow-filters)

Control which branches trigger jobs using filters:
* * *

### Map services and versionsDirect link to heading(map-services-and-versions)

The Deploy Change Investigator requires exact matches between build and deploy webhooks:

Build webhook

Deploy webhook

Must match

`service.name`

`services[].service`

Required

`artifact.version` or `service.version`

`services[].version`

Use the same variable \(`$CIRCLE_SHA1`\) in both build and deploy webhooks to ensure versions match.
* * *

### Testing webhooksDirect link to heading(testing-webhooks)

#### Test build webhookDirect link to heading(test-build-webhook)

Trigger a build and confirm the build webhook reaches AI SRE:
1. Push a commit to trigger a build.
2. Check build logs for the webhook step.
3. Verify the curl command executed successfully.
4. Navigate to **AI SRE**, then select **Integrations**.
5. Click the **More** icon on the BUILD integration.
6. Select **Debug**.
7. Verify the webhook appears with the correct payload.

#### Test deploy webhookDirect link to heading(test-deploy-webhook)

Run a deployment and confirm the deploy webhook reaches AI SRE:
1. Trigger the deployment workflow.
2. Check the deployment job logs.
3. Navigate to **AI SRE**, then select **Integrations**.
4. Click the **More** icon on the DEPLOY integration.
5. Select **Debug**.
6. Verify the webhook appears.

#### Verify correlationDirect link to heading(verify-correlation)

After sending both webhooks:
1. Navigate to **AI SRE**, then select **Change Management**.
2. Deployments should appear linked to builds.
3. Click a deployment to see artifact versions and commit information.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

CircleCI webhook not received in AI SRE

Confirm the environment variable AISRE\_BUILD\_WEBHOOK\_URL or AISRE\_DEPLOY\_WEBHOOK\_URL is configured, verify the curl command runs in the job logs, ensure CircleCI executors allow outbound HTTPS, and check the JSON payload for syntax errors. Test manually with curl -v -X POST against the webhook URL.

CircleCI deployments not linked to builds in AI SRE

Make sure services\[\].service in the deploy webhook exactly matches service.name in the build webhook, and services\[\].version exactly matches the build webhook version. Confirm both webhooks were sent successfully by checking the Debug view.

CircleCI shell variable interpolation issues in webhook JSON

Shell variables may not expand in JSON. Use the quote pattern \\"'\\"$VARIABLE\\"'\\" for proper JSON escaping, for example \\"service\\": \\"'\\"$CIRCLE\_PROJECT\_REPONAME\\"'\\".
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to complete the setup.
- Go to [AI Agent RCA](../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/rca-change-agent.md) to understand how the AI agent uses change detection during incidents.
- Go to [Configure Jenkins](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jenkins.md) to set up webhooks in Jenkins pipelines.

| [Previous Bitbucket](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/bitbucket.md) | [Next GitHub](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/github.md) |

Last updated 7 days ago

Was this helpful?
```php
version: 2.1

orbs:
 docker: circleci/docker@2.4.0

jobs:
 build:
  docker:
   - image: cimg/base:stable
  steps:
   - checkout
   - setup_remote_docker:
     docker_layer_caching: true
   - run:
     name: Build Docker image
     command: |
      docker build -t registry.example.com/myapp:$CIRCLE_SHA1 .

   - run:
     name: Push Docker image
     command: |
      echo $DOCKER_PASSWORD | docker login -u $DOCKER_USERNAME --password-stdin registry.example.com
      docker push registry.example.com/myapp:$CIRCLE_SHA1

   - run:
     name: Send build webhook to AI SRE
     when: on_success
     command: |
      curl -X POST "$AISRE_BUILD_WEBHOOK_URL" \

       -H "Content-Type: application/json" \

       -d '{
        "artifact": {
         "name": "registry.example.com/myapp",
         "version": "'"$CIRCLE_SHA1"'"
        },
        "source": {
         "commitSha": "'"$CIRCLE_SHA1"'",
         "kind": "branch",
         "value": "'"$CIRCLE_BRANCH"'",
         "repository_url": "'"$CIRCLE_REPOSITORY_URL"'"
        },
        "service": {
         "name": "'"$CIRCLE_PROJECT_REPONAME"'",
         "version": "'"$CIRCLE_SHA1"'"
        },
        "buildId": "'"$CIRCLE_WORKFLOW_ID"'"
       }'

workflows:
 version: 2
 build-and-deploy:
  jobs:
   - build:
     filters:
      branches:
       only:
        - main
        - develop
```
orbs:
kubernetes: circleci/kubernetes@1.3.1

jobs:
deploy:
docker:
   - image: cimg/base:stable
parameters:
environment:
type: string
default: production
steps:
   - checkout
   - kubernetes/install-kubectl
   - run:
name: Configure kubectl
command: |
echo $KUBE_CONFIG | base64 -d > kubeconfig.yaml
export KUBECONFIG=kubeconfig.yaml

   - run:
name: Deploy to Kubernetes
command: |
kubectl set image deployment/$CIRCLE_PROJECT_REPONAME \

$CIRCLE_PROJECT_REPONAME=registry.example.com/$CIRCLE_PROJECT_REPONAME:$CIRCLE_SHA1 \

-n << parameters.environment >>
kubectl rollout status deployment/$CIRCLE_PROJECT_REPONAME \

-n << parameters.environment >> \

--timeout=5m

   - run:
name: Send deploy webhook to AI SRE
when: on_success
command: |
curl -X POST "$AISRE_DEPLOY_WEBHOOK_URL" \

-d '{
"services": [{
"service": "'"$CIRCLE_PROJECT_REPONAME"'",
"version": "'"$CIRCLE_SHA1"'"
}],
"environments": ["<< parameters.environment >>"],
"changeId": "'"$CIRCLE_WORKFLOW_ID"'",
"status": "SUCCESS",
"deployedBy": "'"$CIRCLE_USERNAME"'",
"deployTimestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"
}'

   - run:
name: Send failure webhook to AI SRE
when: on_fail
command: |
curl -X POST "$AISRE_DEPLOY_WEBHOOK_URL" \

-d '{
"services": [{
"service": "'"$CIRCLE_PROJECT_REPONAME"'",
"version": "'"$CIRCLE_SHA1"'"
}],
"environments": ["<< parameters.environment >>"],
"changeId": "'"$CIRCLE_WORKFLOW_ID"'",
"status": "FAILURE",
"deployedBy": "'"$CIRCLE_USERNAME"'",
"deployTimestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"
}'
```
```
workflows:
version: 2
build-and-deploy:
jobs:
   - build:
filters:
branches:
only: main
   - deploy:
environment: production
requires:
      - build
filters:
branches:
only: main
```
```bash
- run:
name: Notify always
when: always
command: echo "Job finished"
- run:
name: Notify on success
when: on_success
command: curl -X POST $WEBHOOK_URL -d '{"status": "SUCCESS"}'
- run:
name: Notify on failure
when: on_fail
command: curl -X POST $WEBHOOK_URL -d '{"status": "FAILURE"}'
```
    -d '{
     "services": [
      {"service": "frontend", "version": "'"$FRONTEND_VERSION"'"},
      {"service": "backend", "version": "'"$BACKEND_VERSION"'"},
      {"service": "worker", "version": "'"$WORKER_VERSION"'"}
     ],
     "environments": ["production"],
     "changeId": "'"$CIRCLE_WORKFLOW_ID"'",
     "status": "SUCCESS",
     "deployedBy": "'"$CIRCLE_USERNAME"'",
     "deployTimestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"
    }'
```php
commands:
notify-build:
parameters:
service:
type: string
version:
type: string
steps:
   - run:
name: Send build webhook to AI SRE
command: |
curl -X POST "$AISRE_BUILD_WEBHOOK_URL" \

-d '{
"artifact": {
"name": "registry.example.com/<< parameters.service >>",
"version": "<< parameters.version >>"
},
"source": {
"commitSha": "'"$CIRCLE_SHA1"'",
"kind": "branch",
"value": "'"$CIRCLE_BRANCH"'",
"repository_url": "'"$CIRCLE_REPOSITORY_URL"'"
},
"service": {
"name": "<< parameters.service >>",
"version": "<< parameters.version >>"
},
"buildId": "'"$CIRCLE_WORKFLOW_ID"'"
}'

notify-deploy:
parameters:
service:
type: string
version:
type: string
environment:
type: string
steps:
   - run:
name: Send deploy webhook to AI SRE
when: on_success
command: |
curl -X POST "$AISRE_DEPLOY_WEBHOOK_URL" \

-d '{
"services": [{
"service": "<< parameters.service >>",
"version": "<< parameters.version >>"
}],
"environments": ["<< parameters.environment >>"],
"changeId": "'"$CIRCLE_WORKFLOW_ID"'",
"status": "SUCCESS",
"deployedBy": "'"$CIRCLE_USERNAME"'",
"deployTimestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"
}'

jobs:
build:
docker:
   - image: cimg/base:stable
steps:
   - checkout
   - run: docker build -t registry.example.com/myapp:$CIRCLE_SHA1 .
   - run: docker push registry.example.com/myapp:$CIRCLE_SHA1
   - notify-build:
service: myapp
version: $CIRCLE_SHA1

deploy:
docker:
   - image: cimg/base:stable
steps:
   - checkout
# Deployment steps here
   - notify-deploy:
service: myapp
version: $CIRCLE_SHA1
environment: production
```
   - deploy-staging:
     requires:
      - build
     filters:
      branches:
       only: develop

   - deploy-production:
     requires:
      - build
     filters:
      branches:
       only: main
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Send build and deployment data from CircleCI workflows to the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) using webhook steps.