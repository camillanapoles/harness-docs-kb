---
title: "jenkins"
path: /ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jenkins.md
depth: 4
in_degree: 6
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **Deploy Change Investigator setup:** Create build and deploy webhook integrations in AI SRE. Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to set up the integrations.
- **Jenkins pipeline access:** Permission to edit the Jenkinsfile or add build steps.
- **Webhook URLs:** Copy the build and deploy webhook URLs from your AI SRE integrations.
- **Git plugin:** Make sure the Jenkins Git plugin is installed for commit SHA access.

**WHY JENKINS NEEDS SCRIPTS**

Jenkins does not have native webhook notification support like GitHub Actions or GitLab CI. Use shell scripts with `curl` to send webhook POST requests at the end of build and deploy stages.
* * *

### Configure build webhooksDirect link to heading(configure-build-webhooks)

Add a shell script step to your Jenkins build pipeline that runs **after** the artifact is published.

#### Declarative pipelineDirect link to heading(declarative-pipeline)

Add this step to your `post` section or as the last step in your build stage:

```bash
pipeline {
  agent any

  environment {
    BUILD_WEBHOOK_URL = credentials('aisre-build-webhook-url')
    ARTIFACT_REGISTRY = 'docker.example.com'
    SERVICE_NAME = 'myapp'
  }

  stages {
    stage('Build') {
      steps {
        // Your build steps here
        sh 'docker build -t ${ARTIFACT_REGISTRY}/${SERVICE_NAME}:${BUILD_NUMBER} .'
        sh 'docker push ${ARTIFACT_REGISTRY}/${SERVICE_NAME}:${BUILD_NUMBER}'
      }
    }
  }

  post {
    success {
      script {
        sh '''#!/bin/bash
          json_payload="{\

          \\"artifact\\": {\\"name\\": \\"${ARTIFACT_REGISTRY}/${SERVICE_NAME}\\", \\"version\\": \\"${BUILD_NUMBER}\\"},\

          \\"source\\": {\

          \\"commitSha\\": \\"${GIT_COMMIT}\\",\

          \\"kind\\": \\"branch\\",\

          \\"value\\": \\"${GIT_BRANCH}\\",\

          \\"repository_url\\": \\"${GIT_URL}\\"},\

          \\"service\\": {\\"name\\": \\"${SERVICE_NAME}\\", \\"version\\": \\"${BUILD_NUMBER}\\"},\

          \\"buildId\\": \\"${BUILD_ID}\\"}"

          curl "${BUILD_WEBHOOK_URL}" \\

           -s \\

           -H "Content-Type: application/json" \\

           -d "${json_payload}"
        '''
      }
    }
  }
}
```
#### Scripted pipelineDirect link to heading(scripted-pipeline)

#### Environment variables referenceDirect link to heading(environment-variables-reference)

Jenkins provides these environment variables automatically:
- **GIT\_COMMIT:** Full SHA of the commit being built.
- **GIT\_BRANCH:** Branch name \(for example, `origin/main`\).
- **GIT\_URL:** Git repository URL.
- **BUILD\_ID:** Unique Jenkins build ID.
- **BUILD\_NUMBER:** Sequential build number.

**Custom variables to set:**
- **BUILD\_WEBHOOK\_URL:** Store as a Jenkins credential \(Secret text\).
- **ARTIFACT\_REGISTRY:** Your Docker or artifact registry URL.
- **SERVICE\_NAME:** Service identifier.
* * *

### Configure deploy webhooksDirect link to heading(configure-deploy-webhooks)

Add a shell script step to your Jenkins deployment pipeline that runs **after** the deployment completes.

#### Declarative pipelineDirect link to heading(declarative-pipeline-1)

**DEPLOY STATUS IS RECORDED AS SUCCESS**

The stock Harness Deployment template records every deploy activity as `success`. Sending a `FAILURE` status is accepted but does not create a failed-deployment record. Keep the failure webhook if you want the deploy event captured, but do not rely on the status value to distinguish failed deploys.

#### Multi-service deploymentsDirect link to heading(multi-service-deployments)

For deployments that update multiple services:
* * *

### Store webhook URLs as credentialsDirect link to heading(store-webhook-urls-as-credentials)

Store webhook URLs securely in Jenkins:
1. Navigate to **Manage Jenkins**, then select **Credentials**.
2. Select the appropriate domain \(usually `(global)`\).
3. Click **Add Credentials**.
4. Configure the following:
  - **Kind:** Secret text
  - **Secret:** Paste your build or deploy webhook URL
  - **ID:** `aisre-build-webhook-url` or `aisre-deploy-webhook-url`
  - **Description:** "AI SRE Build Webhook URL" or "AI SRE Deploy Webhook URL"
5. Click **OK**.

Reference credentials in Jenkinsfile:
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
- **Version mismatch:** Build sends `1.2.3`, deploy sends `v1.2.3`, so there is no match.
- **Service name mismatch:** Build sends `myapp`, deploy sends `my-app`, so there is no match.
- **Using different identifiers:** Make sure the BUILD\_NUMBER or version tag is consistent across both webhooks.
* * *

### Testing webhooksDirect link to heading(testing-webhooks)

#### Test build webhookDirect link to heading(test-build-webhook)

Trigger a build and confirm the webhook reaches AI SRE:
1. Trigger a Jenkins build that includes the webhook script.
2. Check the Jenkins console output for curl command execution.
3. Navigate to **AI SRE**, then select **Integrations**.
4. Click the **More** icon on the BUILD integration.
5. Select **Debug** to view received webhook events.

#### Test deploy webhookDirect link to heading(test-deploy-webhook)

Trigger a deployment and confirm the webhook reaches AI SRE:
1. Trigger a deployment pipeline.
2. Verify the curl command runs in the console output.
3. Navigate to **AI SRE**, select **Integrations**, then select **Debug** on the DEPLOY integration.

#### Verify the connectionDirect link to heading(verify-the-connection)

After sending both build and deploy webhooks:
1. Navigate to **AI SRE**, then select **Change Management**.
2. You should see deployment records linked to builds.
3. Click into a deployment to see the following:
  - Artifact versions
  - Commit SHAs
  - Linked PRs
* * *

### TroubleshootingDirect link to heading(troubleshooting)

Jenkins build webhook not received in AI SRE

Confirm the curl command runs in the Jenkins console log, verify the webhook URL credential is correct, ensure Jenkins agents allow outbound HTTPS, and check the JSON payload for syntax errors using the -v flag on curl.

Jenkins deploy webhook received but changes not showing in AI SRE

Make sure services\[\].service in the deploy webhook exactly matches service.name in the build webhook, and services\[\].version exactly matches artifact.version or service.version. Confirm both webhooks were sent by checking the Debug view for both integrations.

Getting the BUILD\_USER variable in Jenkins for AI SRE deploy webhooks

Jenkins does not provide BUILD\_USER by default. Install the Build User Vars Plugin to expose BUILD\_USER, BUILD\_USER\_EMAIL, and BUILD\_USER\_ID, or use $\{BUILD\_CAUSE\} or hardcode a service account name.
* * *

### Example complete Jenkins pipelineDirect link to heading(example-complete-jenkins-pipeline)

The following is a complete example with both build and deploy webhooks:
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to complete the setup.
- Go to [AI Agent RCA](../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/rca-change-agent.md) to understand how change detection works during incidents.
- Go to [Configure GitHub Actions](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/github-actions.md) to set up webhooks in GitHub Actions workflows.

| [Previous Harness Code](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/harness-code.md) | [Next Jira](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jira.md) |

Last updated 7 days ago

Was this helpful?
```bash
node {
  def artifactRegistry = 'docker.example.com'
  def serviceName = 'myapp'
  def buildWebhookUrl = env.BUILD_WEBHOOK_URL

  stage('Build') {
    // Your build steps
    sh "docker build -t ${artifactRegistry}/${serviceName}:${BUILD_NUMBER} ."
    sh "docker push ${artifactRegistry}/${serviceName}:${BUILD_NUMBER}"
  }

  stage('Notify Build Complete') {
    sh """#!/bin/bash
      json_payload="{\

  environment {
    DEPLOY_WEBHOOK_URL = credentials('aisre-deploy-webhook-url')
    SERVICE_NAME = 'myapp'
    SERVICE_VERSION = '1.2.3' // Pass from build job
    DEPLOY_ENV = 'production'
  }

  stages {
    stage('Deploy') {
      steps {
        // Your deployment steps here
        sh 'kubectl set image deployment/${SERVICE_NAME} ${SERVICE_NAME}=${ARTIFACT_REGISTRY}/${SERVICE_NAME}:${SERVICE_VERSION}'
      }
    }
  }

          \\"services\\": [{\\"service\\": \\"${SERVICE_NAME}\\", \\"version\\": \\"${SERVICE_VERSION}\\"}],\

          \\"environments\\": [\\"${DEPLOY_ENV}\\"],\

          \\"changeId\\": \\"${BUILD_ID}\\",\

          \\"status\\": \\"SUCCESS\\",\

          \\"deployedBy\\": \\"${BUILD_USER}\\",\

          curl "${DEPLOY_WEBHOOK_URL}" \\

           -d "${json_payload}"
        '''
      }
    }
    failure {
      script {
        sh '''#!/bin/bash
          json_payload="{\

          \\"status\\": \\"FAILURE\\",\

        \\"services\\": [\

        {\\"service\\": \\"frontend\\", \\"version\\": \\"${FRONTEND_VERSION}\\"},\

        {\\"service\\": \\"backend\\", \\"version\\": \\"${BACKEND_VERSION}\\"},\

        {\\"service\\": \\"worker\\", \\"version\\": \\"${WORKER_VERSION}\\"}\

        ],\

```
environment {
BUILD_WEBHOOK_URL = credentials('aisre-build-webhook-url')
DEPLOY_WEBHOOK_URL = credentials('aisre-deploy-webhook-url')
}
```bash
  environment {
    BUILD_WEBHOOK_URL = credentials('aisre-build-webhook-url')
    DEPLOY_WEBHOOK_URL = credentials('aisre-deploy-webhook-url')
    ARTIFACT_REGISTRY = 'docker.example.com'
    SERVICE_NAME = 'myapp'
  }

  stages {
    stage('Build') {
      steps {
        sh 'docker build -t ${ARTIFACT_REGISTRY}/${SERVICE_NAME}:${BUILD_NUMBER} .'
        sh 'docker push ${ARTIFACT_REGISTRY}/${SERVICE_NAME}:${BUILD_NUMBER}'
      }
      post {
        success {
          sh '''#!/bin/bash
            json_payload="{\

            curl "${BUILD_WEBHOOK_URL}" -s -H "Content-Type: application/json" -d "${json_payload}"
          '''
        }
      }
    }

    stage('Deploy to Production') {
      when {
        branch 'main'
      }
      steps {
        sh 'kubectl set image deployment/${SERVICE_NAME} ${SERVICE_NAME}=${ARTIFACT_REGISTRY}/${SERVICE_NAME}:${BUILD_NUMBER}'
      }
      post {
        always {
          script {
            def status = currentBuild.currentResult == 'SUCCESS' ? 'SUCCESS' : 'FAILURE'
            sh """#!/bin/bash
              json_payload="{\

              \\"services\\": [{\\"service\\": \\"${SERVICE_NAME}\\", \\"version\\": \\"${BUILD_NUMBER}\\"}],\

              \\"environments\\": [\\"production\\"],\

              \\"status\\": \\"${status}\\",\

              \\"deployedBy\\": \\"jenkins\\",\

              \\"deployTimestamp\\": \\"\$(date -u +%Y-%m-%dT%H:%M:%SZ)\\"}"

              curl "${DEPLOY_WEBHOOK_URL}" -s -H "Content-Type: application/json" -d "\${json_payload}"
            """
          }
        }
      }
    }
  }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Jenkins pipelines to send build and deployment data to the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) using shell scripts.