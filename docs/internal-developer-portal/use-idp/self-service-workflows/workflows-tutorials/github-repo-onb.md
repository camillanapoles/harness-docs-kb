---
title: "github-repo-onb"
path: /internal-developer-portal/use-idp/self-service-workflows/workflows-tutorials/github-repo-onb.md
depth: 4
in_degree: 4
out_degree: 6
images_b64: 1
---
## Getting Started
Add your project documentation here.

## Development
1. Clone the repository
2. Switch to the feature branch: \`git checkout <+pipeline.variables.repo_branch_name>\`
3. Start developing your project

## Contributing
1. Create a feature branch
2. Make your changes
3. Submit a pull request
EOF

```bash
#!/bin/bash
set -e
REPO_NAME=<+pipeline.variables.repo_name>

echo "📝 Creating project files for $REPO_NAME"
```
## Getting Started

Add your project documentation here.

## Development

## Contributing

```bash
- step:
  type: Run
  name: Generate Project Files
  identifier: generate_files
  spec:
   connectorRef: account.harnessImage
   image: node:18
   shell: Bash
   command: |-
    #!/bin/bash
    set -e

```
- step:
type: DirectPush
name: Push Files to Repository
identifier: push_files
spec:
connectorType: Github
forcePush: false
connectorRef: account.your_github_connector
organization: <+pipeline.variables.org_name>
repository: <+pipeline.variables.repo_name>
codeDirectory: <+pipeline.variables.repo_name>
branch: <+pipeline.variables.repo_branch_name>
```
```bash
#!/bin/bash
set -e
set +x

RESPONSE=$(curl -s -w "HTTP_CODE:%{http_code}" -X POST \

-H "Authorization: Bearer $TOKEN" \

-H "Accept: application/vnd.github+json" \

-H "X-GitHub-Api-Version: 2022-11-28" \

"https://api.github.com/repos/$OWNER/$REPO/rulesets" \

HTTP_CODE=$(echo "$RESPONSE" | grep -o "HTTP_CODE:[0-9]*" | cut -d: -f2)

```
- step:
  type: Run
  name: Configure Repository Ruleset
  identifier: repository_ruleset
  spec:
   connectorRef: account.harnessImage
   image: node:18
   shell: Bash
   command: |-
    #!/bin/bash
    set -e
    set +x

```bash
- step:
type: Run
name: Configure Branch Protection
identifier: branch_protection
spec:
connectorRef: account.harnessImage
image: node:18
shell: Bash
command: |-
#!/bin/bash
set -e
set +x

DEFAULT_BRANCH=$(curl -s \

RESPONSE=$(curl -s -w "HTTP_CODE:%{http_code}" -X PUT \

"https://api.github.com/repos/$OWNER/$REPO/branches/$DEFAULT_BRANCH/protection" \

-d '{
"required_status_checks": null,
"enforce_admins": true,
"required_pull_request_reviews": {
"dismiss_stale_reviews": true,
"require_code_owner_reviews": true,
"required_approving_review_count": 1
},
"restrictions": null,
"required_conversation_resolution": true,
"allow_force_pushes": false,
"allow_deletions": false
}')

if [ "$HTTP_CODE" = "200" ]; then
echo "Branch protection configured successfully."
else
echo "Failed to configure branch protection (HTTP $HTTP_CODE)."
echo "Response: $(echo "$RESPONSE" | sed 's/HTTP_CODE:[0-9]*$//')"
exit 1
fi
```
 "https://api.github.com/repos/$OWNER/$REPO/hooks" \

echo "✅ Repository verified"
```
```bash
- step:
  type: Run
  name: Setup Webhook
  identifier: setup_webhook
  spec:
   connectorRef: account.harnessImage
   image: node:18
   shell: Bash
   command: |-
    #!/bin/bash
    set -e
    set +x

     exit 1
    fi
```
```bash
pipeline:
 name: GitHub Repository Onboarding
 identifier: github_repo_onboarding
 projectIdentifier: <YOUR_PROJECT_ID>
 orgIdentifier: <YOUR_ORG_ID>
 tags: {}
 stages:
  - stage:
    name: Repository Setup
    identifier: repository_setup
    description: "Automated GitHub repository creation and configuration"
    type: IDP
    spec:
     execution:
      steps:
       # Step 1: Create Repository
       - step:
         type: CreateRepo
         name: Create Repository
         identifier: create_repo
         spec:
          connectorType: Github
          connectorRef: <YOUR_GITHUB_CONNECTOR>
          organization: <+pipeline.variables.org_name>
          repository: <+pipeline.variables.repo_name>
          repoType: public
          description: <+pipeline.variables.repo_desc>
          defaultBranch: main

       # Step 2: Generate GitHub App Token
       - step:
         type: Plugin
         name: Generate GitHub App Token
         identifier: generate_github_token
         spec:
          connectorRef: <YOUR_CONTAINER_REGISTRY_CONNECTOR>
          image: plugins/github-app-token:latest
          settings:
           app_id: <+pipeline.variables.github_app_id>
           private_key: <+secrets.getValue("account.github-app-private-key")>
           owner: <+pipeline.variables.org_name>
           repositories: <+pipeline.variables.repo_name>

       # Step 3: Create Feature Branch
       - step:
         type: Run
         name: Create Feature Branch
         identifier: create_branch
         spec:
          connectorRef: <YOUR_CONTAINER_REGISTRY_CONNECTOR>
          image: node:18
          shell: Bash
          command: |-
           #!/bin/bash
           set -e
           set +x

           BRANCH_NAME=<+pipeline.variables.repo_branch_name>
           OWNER=<+pipeline.variables.org_name>
           REPO=<+pipeline.variables.repo_name>
           TOKEN=<+execution.steps.generate_github_token.output.outputVariables.GITHUB_APP_TOKEN>

           if [ -z "$BRANCH_NAME" ] || [ -z "$OWNER" ] || [ -z "$REPO" ] || [ -z "$TOKEN" ]; then
            echo "Usage: $0 <branch_name> <owner> <repo> <github_token>"
            exit 1
           fi

           # Get the default branch (main/master)
           BASE_BRANCH=$(curl -s -H "Authorization: Bearer $TOKEN" \

           # Get SHA of default branch
           SHA=$(curl -s -H "Authorization: Bearer $TOKEN" \

           # Create the new branch
           curl -s -X POST -H "Authorization: Bearer $TOKEN" \

       # Step 4: Create Directory
       - step:
         type: Run
         name: Create Directory
         identifier: create_directory
         spec:
          connectorRef: <YOUR_CONTAINER_REGISTRY_CONNECTOR>
          image: node:18
          shell: Sh
          command: |-
           mkdir -p <+pipeline.variables.repo_name>
           ls -la
           echo "📁 Directory '<+pipeline.variables.repo_name>' created successfully"

       # Step 5: Generate Project Files
       - step:
         type: Run
         name: Generate Project Files
         identifier: generate_files
         spec:
          connectorRef: <YOUR_CONTAINER_REGISTRY_CONNECTOR>
          image: node:18
          shell: Bash
          command: |-
           #!/bin/bash
           set -e

           # Create README.md
           cat > $REPO_NAME/README.md << EOF
           # $REPO_NAME

           1. Clone the repository
           2. Switch to the feature branch: \`git checkout <+pipeline.variables.repo_branch_name>\`
           3. Start developing your project

           1. Create a feature branch
           2. Make your changes
           3. Submit a pull request
           EOF

           # Create demo.yaml
           cat > $REPO_NAME/demo.yaml << EOF
           # Demo configuration file
           project:
            name: $REPO_NAME
            version: "1.0.0"
            created_by: "Harness IDP Workflow"
            created_date: "$(date -u +%Y-%m-%dT%H:%M:%SZ)"

           settings:
            environment: "development"
            debug: true

           features:
            - name: "automated_setup"
             enabled: true
            - name: "branch_protection"
             enabled: true
            - name: "webhook_integration"
             enabled: true
           EOF

           # Create .gitignore
           cat > $REPO_NAME/.gitignore << EOF
           # Dependencies
           node_modules/
           vendor/

           # Build outputs
           dist/
           build/
           target/
           out/

           # Environment files
           .env
           .env.local
           .env.production
           .env.staging

           # IDE files
           .vscode/
           .idea/
           *.swp
           *.swo
           *~

           # OS files
           .DS_Store
           Thumbs.db
           desktop.ini

           # Logs
           *.log
           logs/
           npm-debug.log*
           yarn-debug.log*
           yarn-error.log*

           # Runtime data
           pids
           *.pid
           *.seed
           *.pid.lock

           # Coverage directory used by tools like istanbul
           coverage/
           .nyc_output

           # Dependency directories
           jspm_packages/

           # Optional npm cache directory
           .npm

           # Optional REPL history
           .node_repl_history

           # Output of 'npm pack'
           *.tgz

           # Yarn Integrity file
           .yarn-integrity
           EOF

           echo "✅ Project files created successfully!"
           echo "📋 Files created:"
           ls -la $REPO_NAME/

       # Step 6: Push Files to Repository
       - step:
         type: DirectPush
         name: Push Files to Repository
         identifier: push_files
         spec:
          connectorType: Github
          connectorRef: <YOUR_GITHUB_CONNECTOR>
          organization: <+pipeline.variables.org_name>
          repository: <+pipeline.variables.repo_name>
          codeDirectory: <+pipeline.variables.repo_name>
          branch: <+pipeline.variables.repo_branch_name>

       # Step 7: Configure Repository Ruleset
       - step:
         type: Run
         name: Configure Repository Ruleset
         identifier: repository_ruleset
         spec:
          connectorRef: <YOUR_CONTAINER_REGISTRY_CONNECTOR>
          image: node:18
          shell: Bash
          command: |-
           #!/bin/bash
           set -e
           set +x

           OWNER=<+pipeline.variables.org_name>
           REPO=<+pipeline.variables.repo_name>
           TOKEN=<+execution.steps.generate_github_token.output.outputVariables.GITHUB_APP_TOKEN>

            -d '{
             "name": "Default branch protection",
             "target": "branch",
             "enforcement": "active",
             "conditions": {
              "ref_name": {
               "include": ["~DEFAULT_BRANCH"],
               "exclude": []
              }
             },
             "rules": [
              {"type": "deletion"},
              {"type": "non_fast_forward"},
              {
               "type": "pull_request",
               "parameters": {
                "allowed_merge_methods": ["merge", "squash", "rebase"],
                "dismiss_stale_reviews_on_push": true,
                "require_code_owner_review": true,
                "require_last_push_approval": true,
                "required_approving_review_count": 1,
                "required_review_thread_resolution": true
               }
              }
             ]
            }')

           if [ "$HTTP_CODE" = "201" ]; then
            echo "Repository ruleset configured successfully."
           else
            echo "Failed to configure the repository ruleset (HTTP $HTTP_CODE)."
            echo "Response: $(echo "$RESPONSE" | sed 's/HTTP_CODE:[0-9]*$//')"
            exit 1
           fi

       # Step 8: Setup Webhook
       - step:
         type: Run
         name: Setup Webhook
         identifier: setup_webhook
         spec:
          connectorRef: <YOUR_CONTAINER_REGISTRY_CONNECTOR>
          image: node:18
          shell: Bash
          command: |-
           #!/bin/bash
           set -e
           set +x

           OWNER=<+pipeline.variables.org_name>
           REPO=<+pipeline.variables.repo_name>
           TOKEN=<+execution.steps.generate_github_token.output.outputVariables.GITHUB_APP_TOKEN>
           WEBHOOK_URL=<+pipeline.variables.webhook_url>

           echo "🔗 Setting up webhook for $OWNER/$REPO"
           echo "📡 Webhook URL: $WEBHOOK_URL"

           # Verify repository exists first
           echo "🔍 Verifying repository exists..."
           REPO_CHECK=$(curl -s -H "Authorization: Bearer $TOKEN" \

           if echo "$REPO_CHECK" | grep -q '"message": "Not Found"'; then
            echo "❌ Repository not found!"
            exit 1
           fi

           # Add delay to ensure repo is ready
           echo "⏳ Waiting for repository to be fully ready..."
           sleep 5

           # Create webhook with comprehensive error handling
           echo "🚀 Creating webhook..."
           WEBHOOK_RESPONSE=$(curl -s -w "HTTP_CODE:%{http_code}" -X POST \

            -d "{
             \"name\": \"web\",
             \"active\": true,
             \"events\": [\"push\", \"pull_request\", \"release\"],
             \"config\": {
              \"url\": \"$WEBHOOK_URL\",
              \"content_type\": \"json\",
              \"insecure_ssl\": \"0\"
             }
            }")

           # Extract HTTP status code and response body
           HTTP_CODE=$(echo "$WEBHOOK_RESPONSE" | grep -o "HTTP_CODE:[0-9]*" | cut -d: -f2)
           RESPONSE_BODY=$(echo "$WEBHOOK_RESPONSE" | sed 's/HTTP_CODE:[0-9]*$//')

           if [ "$HTTP_CODE" = "201" ]; then
            WEBHOOK_ID=$(echo "$RESPONSE_BODY" | grep '"id":' | head -n 1 | sed -E 's/.*"id": ([0-9]+).*/\1/')
            echo "✅ Webhook #$WEBHOOK_ID created successfully!"
            echo "🎯 Configured events:"
            echo "  - push (all branches)"
            echo "  - pull_request (opened, synchronized, closed)"
            echo "  - release (published, edited)"
            echo "🔒 Security: SSL verification enabled"
            echo "📦 Content type: JSON"
           else
            echo "❌ Failed to create webhook (HTTP $HTTP_CODE)"
            echo "📝 Response details:"
            echo "$RESPONSE_BODY" | head -10

            # Provide troubleshooting hints
            if [ "$HTTP_CODE" = "422" ]; then
             echo "💡 Troubleshooting: Check if webhook URL is valid and accessible"
            elif [ "$HTTP_CODE" = "404" ]; then
             echo "💡 Troubleshooting: Verify repository exists and token has correct permissions"
            elif [ "$HTTP_CODE" = "403" ]; then
             echo "💡 Troubleshooting: The GitHub App installation may lack Webhooks: Read and write permission"
            fi

            exit 1
           fi
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: <YOUR_K8S_CONNECTOR>
       namespace: <YOUR_NAMESPACE>
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
 variables:
  - name: repo_name
   type: String
   description: "Name of the repository to create"
   required: true
   value: <+input>
  - name: org_name
   type: String
   description: "GitHub organization name"
   required: true
   value: <+input>
  - name: repo_desc
   type: String
   description: "Repository description"
   required: true
   value: <+input>
  - name: repo_branch_name
   type: String
   description: "Feature branch name"
   required: true
   value: <+input>
  - name: github_app_id
   type: String
   description: "Numeric GitHub App ID"
   required: true
   value: <YOUR_GITHUB_APP_ID>
  - name: webhook_url
   type: String
   description: "Webhook URL for CI/CD integration"
   required: true
   value: <YOUR_WEBHOOK_URL>
```
```typescript
apiVersion: harness.io/v1
kind: Workflow
name: GitHub Repository Onboarding
identifier: GitHub_Repository_Onboarding
type: workflow
owner: khushi
metadata: {}
spec:
 output:
  links:
   - title: Pipeline Details
    url: ${{ steps.trigger.output.PipelineUrl }}
 lifecycle: production
 parameters:
  - title: Repository Details
   required:
    - orgName
    - repoName
    - branchName
   properties:
    token:
     title: Harness Token
     type: string
     ui:widget: password
     ui:field: HarnessAuthToken
    orgName:
     title: GitHub Organization (Owner)
     type: string
     description: Mention the owner username
    repoName:
     title: Repository Name
     type: string
     description: Mention the repository name to be created
    repoDesc:
     title: Repository Description
     type: string
     description: Mention the repository description
    branchName:
     title: Branch Name
     type: string
     description: Mention the branch name to be created
 steps:
  - id: trigger
   name: Creating your new repository
   action: trigger:harness-custom-pipeline
   input:
    url: <PIPELINE-URL>
    inputset:
     org_name: ${{ parameters.orgName }}
     repo_name: ${{ parameters.repoName }}
     repo_desc: ${{ parameters.repoDesc }}
     repo_branch_name: ${{ parameters.branchName }}
    apikey: ${{ parameters.token }}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This tutorial shows you how to create a self-service GitHub repository onboarding workflow using Harness IDP. The workflow allows developers to create and configure new GitHub repositories automatically through a simple UI form interface. This eliminates manual repository setup and ensures consistency across all projects.

### Goals of the workflowDirect link to heading(goals-of-the-workflow)

By the end of this tutorial, you will have a working workflow that delivers:
- **Automated Repository Creation**: New GitHub repositories are created instantly with proper configuration
- **Automated Creation of Branch and Files**: New branches and files are created and pushed to the repository automatically without any manual intervention.
- **Security Best Practices**: Repository rulesets are automatically applied to enforce code reviews
- **CI/CD Integration**: Webhooks are configured to trigger automated pipelines on specific changes
- **Self-Service Experience**: Developers can create repositories without platform team intervention

### Workflow componentsDirect link to heading(workflow-components)

The GitHub repository onboarding workflow consists of two main components that work together:

#### 1. Harness pipelineDirect link to heading(id-1-harness-pipeline)

This orchestration pipeline contains all the automation logic and executes the actual repository creation steps. This Harness IDP pipeline serves as the **orchestration backend** for our GitHub repository onboarding workflow. Think of it as the engine that powers the automation - when a developer fills out the workflow form \(the UI part\), this pipeline executes all the technical steps needed to create and configure a GitHub repository.

#### 2. Harness IDP workflowDirect link to heading(id-2-harness-idp-workflow)

The Workflow provides a user-friendly interface where developers input the following details and can create a repository without any intervention and runs the above orchestration pipeline in backend to execute the final actions of the Workflow. The Workflow includes validation to ensure proper input format and triggers the above pipeline execution to ensure all the steps are executed successfully.

The following input details are required for the Workflow:
- Repository name and description
- GitHub organization
- Feature branch name

### Before you beginDirect link to heading(before-you-begin)

Make sure you have the following in place:
- **Harness IDP enabled for your Account**: Ensure you have access to Harness with the Internal Developer Portal \(IDP\) module enabled.
- **GitHub App connector**: Configure an account-level GitHub connector with GitHub App authentication. The `CreateRepo` and `DirectPush` steps use this connector directly. Install the App for the organization and grant it access to all repositories so it can access repositories created by the workflow. Go to [Use a GitHub App in a GitHub connector](../../../../harness-platform/use-harness-platform/connectors/code-repositories/git-hub-app-support.md) to configure the connector and convert the App private key to PKCS\#8 format.
- **GitHub App permissions**: Grant the App organization administration permission to create repositories and repository permissions for **Contents: Read and write**, **Administration: Read and write**, and **Webhooks: Read and write**. Approve permission changes on the App installation before you run the pipeline.
- **GitHub App private key**: Store the converted PKCS\#8 private key as a Harness encrypted file secret. The GitHub connector and token-generation Plugin step can reference the same secret.
- **Container registry connector**: Configure a connector that can pull `plugins/github-app-token:latest` from Docker Hub.
- **Workflow YAML & Harness IDP Pipeline configuration**: Basic familiarity with Workflow YAML syntax and Harness pipeline configuration is recommended. Understanding YAML structure helps in configuring pipeline variables and step parameters correctly. Go to [Workflow YAML](../../../../internal-developer-portal/use-idp/self-service-workflows/workflowyaml.md) and [Harness IDP Pipeline](../../../../internal-developer-portal/use-idp/self-service-workflows/create-workflow/harness-pipeline.md) to review both configurations.

**Personal access token fallback**

GitHub personal access tokens remain supported, but this tutorial uses short-lived GitHub App installation tokens for custom API calls. Go to [Using GitHub App tokens securely in Harness CI pipelines](../../../../continuous-integration/use-harness-ci/secure-harness-ci/github-app-token-in-harness.md) to review the token-generation Plugin settings and outputs.

### Create the GitHub repository onboarding pipelineDirect link to heading(create-the-github-repository-onboarding-pipeline)

This Harness IDP pipeline serves as the **orchestration backend** for our GitHub repository onboarding workflow. In this section, we will go through all the steps required to develop this orchestration pipeline for this Workflow.

#### Pipeline designDirect link to heading(pipeline-design)

**Steps involved in this Pipeline:**

The following steps will be executed in this pipeline:
- **Step 1**: Create a new GitHub repository with proper configuration
- **Step 2**: Generate a short-lived GitHub App installation token
- **Step 3**: Set up a feature branch for development
- **Step 4**: Create a directory
- **Step 5**: Create standard project files
- **Step 6**: Push the files to the feature branch
- **Step 7**: Configure a repository ruleset for security
- **Step 8**: Set up webhooks for CI/CD integration

**Pipeline Execution:**

The pipeline is triggered automatically when a developer submits the IDP workflow form. The workflow acts as the user interface, collecting input parameters, while this pipeline handles the backend automation. For more detailed information about Harness IDP pipelines, refer to the [Harness IDP Pipeline Documentation](../../../../internal-developer-portal/use-idp/self-service-workflows/create-workflow/harness-pipeline.md).

#### Get startedDirect link to heading(get-started)

Let us walk through setting up this pipeline step by step:

**Step 1: Create a new pipeline**
1. Navigate to your Harness project.
2. Go to **Pipelines** in the left sidebar from Harness IDP.
3. Click **\+ Create a Pipeline**
4. Choose **Inline** pipeline creation
5. Enter the following details:
  - **Name**: `GitHub Repository Onboarding`
  - **Description**: `Automated GitHub repository creation and configuration pipeline`

Create a New Pipeline
* * *

**Step 2: Add a developer portal stage**

Once you are inside the pipeline editor:
- Click **\+ Add Stage**.
- Select **Developer Portal** as the stage type.
This opens a stage configuration screen with four tabs: **Overview**, **Infrastructure**, **Execution**, and **Advanced**.

Here’s what you’ll do in each tab:

**1. Overview**

Give your stage a name \(for example, `GitHub Repo Onboarding`\).
You can also add a brief description to explain what this stage handles, such as generating code and registering the service.

**2. Infrastructure**

Next, choose where the pipeline should run.
- If you want a simple setup, go with **Harness Cloud Infrastructure**.
- If you prefer running the scripts in your own environment \(like Kubernetes or a Docker runner\), choose a **custom delegate**.

**3. Execution**

This is where you will define the main orchestration logic for the pipeline. You can add execution steps directly in this section.

You don’t need to configure this yet; we’ll walk through each of these steps in the next section.

**Advanced \(optional\)**

You can leave this tab as-is unless you need to configure timeouts or failure handling. This is optional.

Set Up Developer Portal Stage in Harness Developer Portal
* * *

**Step 3: Configure pipeline variables**

Pipeline variables are essential components that make your pipeline reusable and dynamic. These variables serve as inputs to the onboarding pipeline; some will come from the developer via the workflow form, while others are fixed or derived values used internally by the pipeline.

**Pipeline Variables:**

These variables are used in the GitHub Repository Onboarding pipeline for our Workflow:

Variable Name

Type

Source

Description

Example Value

`repo_name`

String

User Input

Name of the repository to create

`my-awesome-project`

`org_name`

GitHub organization name

`my-organization`

`repo_branch_name`

Feature branch name for initial development

`feature/initial-setup`

`github_app_id`

Fixed

Numeric GitHub App ID

`123456`

`webhook_url`

Webhook URL for CI/CD integration

`https://app.harness.io/gateway/...`

`repo_desc` \(Optional\)

Repository description

`A new project created via IDP`

**Pipeline Variables Input Types**:

In Harness pipelines, every variable is assigned one of the following types, based on how its value is provided or resolved during execution:
1. **Fixed** - These values are hardcoded in the pipeline definition and remain constant for every run.
2. **Runtime Input** - These values are left as `<+input>` and are filled in by the developer through the IDP Workflow form when the onboarding process is triggered.
3. **Expression** - These values are computed dynamically during pipeline execution using expressions. They may reference other variables, pipeline context, or system values.

These variables will be referenced in your pipeline steps using the `<+pipeline.variables.variable_name>` syntax, and they ensure flexibility while keeping your pipeline reusable across multiple onboarding requests. Go to [Variables & Expressions](../../../../harness-platform/use-harness-platform/variables-and-expressions/runtime-inputs.md) to configure runtime inputs.

**Runtime Inputs in our Workflow:**

In our GitHub Repository Onboarding workflow, most of the pipeline variables are configured as **runtime inputs** \(`<+input>`\) because they originate from **user inputs** collected through the **IDP workflow** form.

When a developer executes the workflow, they provide details such as the repository name, organization name, branch name, and repository description. The workflow passes these values to the pipeline as runtime inputs. The GitHub App ID and webhook URL remain fixed values. The Plugin step reads the GitHub App private key from Harness Secrets Manager.

**Configuring Pipeline Variables:**

Follow these steps to add the required pipeline variables:
1. Navigate to the **Variables** tab in your pipeline editor.
2. For each variable, set the **Type** and **Description**
3. In the **Value** field, enter `<+input>` for user-provided values
4. Configure the GitHub App ID and webhook URL as fixed values.
5. Mark variables as **Required** if they are essential for pipeline execution

**FIXED VALUES**

Configure `github_app_id` and `webhook_url` as fixed values because they are preconfigured for the pipeline. Configure the private key secret directly in the token-generation Plugin step.

Add Variables and Secrets in Harness

#### Step 1: Create repositoryDirect link to heading(step-1-create-repository)

**Purpose**: This pipeline step **creates a new GitHub repository** in the specified organization with the provided repository name and description.

This step will do the following:
- Create a new GitHub repository in the specified organization
- Set up the repository with the provided name and description

**Prerequisites for this Step:**
- **GitHub connector** configured in Harness with proper authentication. Go to [GitHub Connector](../../../../harness-platform/use-harness-platform/connectors/code-repositories/ref-source-repo-provider/git-hub-connector-settings-reference.md) to configure the connector.
- **GitHub organization access** with repository creation permissions.
- Pipeline variables configured \(`repo_name`, `org_name`, `repo_desc`\)

**Step Creation Instructions:**
1. In the IDP stage, click **\+ Add Step**.
2. Select **CreateRepo** from the step library. A **CreateRepo** step is used to create a repository with the preferred Git provider. Go to to configure this step.
3. Configure the step:
  - **Step Name**: `Create Repository`
  - **Identifier**: `create_repo`
  - **Description**: `Creates a new GitHub repository with specified configuration`
4. **Configure Repository Settings:**
  - **Git Provider**: Select `Third-party Git Provider`
  - **Connector Type**: Select `Github`
  - **Repository Type**: Select `public` \(or `private` based on your requirements\)
  - **Codebase Repo Connector**: Choose your configured GitHub connector \(e.g., `account.your_github_connector`\)
  - **Organization**: `<+pipeline.variables.org_name>` \(since this is a user input, simply paste the variable reference here to pass the Workflow input here as a variable\)
  - **Repository**: `<+pipeline.variables.repo_name>` \(since this is a user input, simply paste the variable reference here to pass the Workflow input here as a variable\)
  - **Description**: `<+pipeline.variables.repo_desc>`
  - **Default Branch**: `main`
5. **Advanced Settings \(Optional\):**
  - **Initialize with README**: Leave unchecked \(we will create our own\)
  - **Add .gitignore**: Leave unchecked \(we will create a custom one\)
  - **Add License**: Leave unchecked

Configure CreateRepo Step in Harness Pipeline
* * *

#### Step 2: Generate a GitHub App tokenDirect link to heading(step-2-generate-a-github-app-token)

**Purpose**: This step generates a short-lived GitHub App installation token for subsequent `Run` steps that call GitHub APIs. The `CreateRepo` and `DirectPush` steps continue to authenticate through the GitHub connector.
- Repository created in Step 1
- GitHub App installed for the organization with access to the new repository
- GitHub App ID and converted PKCS\#8 private key configured
- Container registry connector with Docker Hub access
1. Click **\+ Add Step** after the `CreateRepo` step.
2. Select **Plugin** from the step library.
3. Configure the step:
  - **Step Name**: `Generate GitHub App Token`
  - **Identifier**: `generate_github_token`
  - **Container Registry**: Select your container registry connector.
  - **Image**: `plugins/github-app-token:latest`
4. Add these settings:
  - `app_id`: `<+pipeline.variables.github_app_id>`
  - `private_key`: `<+secrets.getValue("account.github-app-private-key")>`
  - `owner`: `<+pipeline.variables.org_name>`
  - `repositories`: `<+pipeline.variables.repo_name>`

The `owner` and `repositories` settings are required because an IDP onboarding pipeline does not have a source repository context from which the Plugin can infer them.

**Optional token permission scope**

If you omit `permission_*` settings, the generated token inherits the permissions approved for the App installation. You can restrict the token further with settings such as `permission_contents`, `permission_administration`, and `permission_repository_hooks`. Each requested permission must be granted to the App installation. GitHub returns HTTP 422 if a requested permission exceeds the installation grant.

The Plugin exposes the generated token to subsequent steps through this expression:

Go to [Using GitHub App tokens securely in Harness CI pipelines](../../../../continuous-integration/use-harness-ci/secure-harness-ci/github-app-token-in-harness.md) to review all Plugin settings and output variables.
* * *

#### Step 3: Create feature branchDirect link to heading(step-3-create-feature-branch)

**Purpose**: This step creates a feature branch from the main branch for initial development work and it runs a custom script to do the following:
- Retrieves the default branch information from the repository
- Gets the SHA \(commit hash\) of the default branch
- Creates a new feature branch pointing to the same commit
- Provides a dedicated branch for initial file commits
- Previous steps completed successfully
- GitHub App installation with **Contents: Read and write** permission
- Pipeline variables configured \(`repo_branch_name`, `org_name`, `repo_name`\)
1. **Add the Step:**
  - Click **\+ Add Step** after the `Generate GitHub App Token` step
  - Select **Run** from the step library. A **Run** step is used here run scripts in a Pipeline. Go to to configure the Run step.
2. **Configure Basic Settings:**
  - **Step Name**: `Create Feature Branch`
  - **Identifier**: `create_branch`
  - **Description**: `Creates a feature branch for initial development`
3. **Configure Container Settings:** Container Registry and Image ensure that the build environment has the binaries necessary to execute the commands that you want to run in this step. Go to to configure the container settings.
  - **Container Registry**: Select your container registry connector \(e.g., `account.harnessImage`\)
  - **Image**: `node:18` \(provides `curl` and `bash` utilities\)
  - **Shell**: `Bash`
4. **Configure the Script:** This script automates the creation of a feature branch from the `main` branch using GitHub's REST API. Here is what it does:
  - **Validates inputs**: Ensures all required variables \(branch name, owner, repo, token\) are provided
  - **Retrieves default branch**: Gets the repository's default branch name \(main/master\)
  - **Gets branch SHA**: Fetches the commit hash of the default branch
  - **Creates new branch**: Uses GitHub API to create a new branch pointing to the same commit
  - **Provides feedback**: Confirms successful branch creation

Feature Branch Creation Script

Create the feature branch step configuration
* * *

#### Step 4: Create directoryDirect link to heading(step-4-create-directory)

**Purpose**: This step creates a project directory structure for organizing files before pushing to the repository.
- Creates a directory with the repository name
- Provides a workspace for file generation
- Prepares the structure for the `DirectPush` step
- Previous steps completed successfully
- Pipeline variables configured \(`repo_name`\)
1. **Add the Step:**
  - Click **\+ Add Step** after the Create Feature Branch step
  - Select **Run** from the step library
2. **Configure Basic Settings:**
  - **Step Name**: `Create Directory`
  - **Identifier**: `create_directory`
  - **Description**: `Creates project directory structure`
3. **Configure Container Settings:**
  - **Container Registry**: Select your container registry connector
  - **Image**: `node:18`
  - **Shell**: `Sh` \(simple shell commands\)
4. **Configure the Script:**

Create a directory step configuration
* * *

#### Step 5: Generate project filesDirect link to heading(step-5-generate-project-files)

**Purpose**: This step creates standard project files to provide a consistent starting point for all repositories, it runs a custom script to do the following:
- Creates a comprehensive `README.md` with project information
- Generates a `demo.yaml` configuration file with project metadata
- Creates a thorough `.gitignore` file covering common development artifacts
- Provides a consistent starting point for all repositories
- Directory created \(Step 3 completed\)
- Pipeline variables configured \(`repo_name`, `repo_branch_name`\)
1. **Add the Step:**
  - Click **\+ Add Step** after the Create Directory step
  - Select **Run** from the step library
2. **Configure Basic Settings:**
  - **Step Name**: `Generate Project Files`
  - **Identifier**: `generate_files`
  - **Description**: `Creates standard project files (README, .gitignore, demo.yaml)`
3. **Configure Container Settings:**
  - **Container Registry**: Select your container registry connector
  - **Image**: `node:18`
  - **Shell**: `Bash`
4. **Configure the Script:**

This script creates three essential project files that provide a standardized foundation for every repository. Here is what each part does:

**Script Overview:**
- **Sets up error handling** with `set -e` to exit on any command failure
- **Creates README.md** with project documentation template
- **Generates demo.yaml** with project metadata and feature flags
- **Creates comprehensive .gitignore** covering multiple development environments
- **Provides feedback** on successful file creation

Complete Project Files Generation Script

**Script Breakdown:**

**1. Environment Setup & Variables:**
- Sets bash error handling to exit on failures
- Gets repository name from pipeline variables

**2. README.md Creation:**
- Creates a comprehensive README with project name
- Includes getting started instructions

README.md Creation Script

**3. Demo Configuration File:**
- Creates a YAML configuration file with project metadata
- Includes timestamp of creation
- Documents the automated features enabled

Demo Configuration Creation Script

**4. Comprehensive .gitignore:**
- Covers common dependency directories \(Node.js, PHP, etc.\)
- Excludes build artifacts and compiled outputs
- Ignores environment and configuration files
- Excludes IDE-specific files and temporary files
- Handles OS-specific files \(macOS, Windows\)
- Covers logging and runtime data
- Includes coverage reports and package manager files

.gitignore Creation Script

**5. Success Confirmation:**

Configure Generate Project Files Step in Harness Pipeline
* * *

#### Step 6: Push files to repositoryDirect link to heading(step-6-push-files-to-repository)

**Purpose**: This step commits and pushes the generated files to the **feature branch** in the GitHub repository.
- Commits all generated files to the feature branch
- Pushes the initial project structure to GitHub
- Makes the files available in the repository for development
- Preserves the `main` branch for ruleset configuration
- Project files generated \(Step 4 completed\)
- **GitHub connector** with `push` permissions. Go to [GitHub Connector](../../../../harness-platform/use-harness-platform/connectors/code-repositories/ref-source-repo-provider/git-hub-connector-settings-reference.md) to configure the connector.
- Pipeline variables configured \(`org_name`, `repo_name`, `repo_branch_name`\)
1. **Add the Step:**
  - Click **\+ Add Step** after the Generate Project Files step
  - Select **DirectPush** from the step library under "Git Repository Setup". This step will push all the generated files to the new feature branch. Go to to configure this step.
2. **Configure Basic Settings:**
  - **Step Name**: `Push Files to Repository`
  - **Identifier**: `push_files`
  - **Description**: `Commits and pushes generated files to the feature branch`
3. **Configure Push Settings:**
  - **Connector Type**: Select `Github`
  - **Connector Reference**: Choose your GitHub connector
  - **Organization**: `<+pipeline.variables.org_name>`
  - **Repository**: `<+pipeline.variables.repo_name>`
  - **Code Directory**: `<+pipeline.variables.repo_name>` \(the directory containing the files\)
  - **Branch**: `<+pipeline.variables.repo_branch_name>` \(push to `feature branch`, not `main`\)
4. **Advanced Settings:**
  - **Force Push**: Leave unchecked \(false\)
  - **Commit Message**: You can customize or leave default

Configure Direct Push step
* * *

#### Step 7: Configure a repository rulesetDirect link to heading(step-7-configure-a-repository-ruleset)

**Purpose**: This step creates a ruleset for the default branch. The ruleset prevents branch deletion and force pushes, and requires pull requests with one approval.
- Repository created with files pushed in Steps 1 through 6
- GitHub App installation with **Administration: Read and write** permission
- Pipeline variables configured \(`org_name`, `repo_name`\)

**GitHub ruleset availability**

Ruleset availability for private repositories depends on your GitHub plan. GitHub Free supports rulesets for public repositories. If GitHub returns HTTP 403, use a public repository, upgrade the GitHub plan, or use a branch protection rule as a fallback. Go to [About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) to review availability and behavior.
1. Click **\+ Add Step** after the Push Files step, then select **Run**.
2. Configure the step:
  - **Step Name**: `Configure Repository Ruleset`
  - **Identifier**: `repository_ruleset`
  - **Description**: `Creates security rules for the default branch`
  - **Container Registry**: Select your container registry connector.
  - **Image**: `node:18`
  - **Shell**: `Bash`
3. Add the following script:

Go to [Create a repository ruleset](https://docs.github.com/en/rest/repos/rules?apiVersion=2022-11-28#create-a-repository-ruleset) for the GitHub REST API reference.

**Branch protection fallback**

If rulesets are unavailable for the repository, replace the ruleset step with the following Run step. It protects the default branch from force pushes and deletion, and requires one approving pull request review.

Go to [Update branch protection](https://docs.github.com/en/rest/branches/branch-protection?apiVersion=2022-11-28#update-branch-protection) for the GitHub REST API reference.
* * *

#### Step 8: Set up a webhookDirect link to heading(step-8-set-up-a-webhook)

**Purpose**: This step configures a webhook to trigger CI/CD pipelines when code changes occur in the repository.
- Verifies the repository is accessible and ready
- Creates a webhook with comprehensive event coverage
- Configures secure JSON payload delivery
- Enables automatic CI/CD pipeline triggering
- Repository fully configured in Steps 1 through 7
- GitHub App installation with **Webhooks: Read and write** permission
- Pipeline variables configured \(`org_name`, `repo_name`, `webhook_url`\)
- Valid webhook URL endpoint

Ensure that the `webhook_url` variable is configured as a **fixed value** in the pipeline variables definition.
1. **Add the Step:**
  - Click **\+ Add Step** after the Configure Repository Ruleset step
  - Select **Run** from the step library
2. **Configure Basic Settings:**
  - **Step Name**: `Setup Webhook`
  - **Identifier**: `setup_webhook`
  - **Description**: `Configures webhook for CI/CD pipeline integration`
3. **Configure Container Settings:**
  - **Container Registry**: Select your container registry connector
  - **Image**: `node:18`
  - **Shell**: `Bash`
4. **Configure the Script:** This script configures a webhook to automatically trigger CI/CD pipelines when code changes occur in the repository. Here is what each part does:

**Complete Script:**

Complete Webhook Setup Script
- Sets bash error handling to exit on failures
- Gets all required variables from pipeline configuration

**2. Repository Verification:**
- Queries GitHub API to confirm repository exists
- Exits with error if repository is not found
- Ensures webhook creation will not fail due to missing repository

**3. Webhook Creation:** **Webhook Configuration Details:**
- **Events Monitored**: `push`, `pull_request`, `release`
- **Content Type**: JSON for structured payload delivery
- **Security**: SSL verification enabled \(`insecure_ssl: "0"`\)
- **Status**: Active webhook ready to trigger immediately

Webhook Configuration API Call

**4. Response Validation & Feedback:**
- **Success \(201\)**: Extracts webhook ID and confirms configuration
- **Failure \(non-201\)**: Provides specific troubleshooting guidance based on HTTP status code
- **Error Codes**:
 - `422`: Invalid webhook URL or configuration
 - `404`: Repository not found or insufficient permissions
 - `403`: Token lacks required webhook permissions

Response Handling ScriptWebhook Setup Pipeline Step YAML
* * *

#### Pipeline YAML configurationDirect link to heading(pipeline-yaml-configuration)

Below is the complete pipeline YAML configuration that you can copy and paste directly into your Harness pipeline. Make sure to replace the placeholder values with your specific configuration details.

Pipeline YAML Configuration
* * *

#### Pipeline completionDirect link to heading(pipeline-completion)

After completing all 8 steps, your pipeline will:
1. ✅ **Create Repository** - New GitHub repo with proper configuration
2. ✅ **Generate GitHub App Token** - Short-lived token available to custom Run steps
3. ✅ **Create Feature Branch** - Dedicated branch for initial development
4. ✅ **Create Directory** - Organized workspace structure
5. ✅ **Generate Project Files** - Standard README, .gitignore, and demo files
6. ✅ **Push Files** - Initial project structure committed to feature branch
7. ✅ **Configure Repository Ruleset** - Security rules enforced on the default branch
8. ✅ **Setup Webhook** - CI/CD integration enabled
* * *
* * *

### Build the Harness IDP workflowDirect link to heading(build-the-harness-idp-workflow)

Now that we have created the pipeline, we need to create the IDP Workflow that will serve as the user interface. This workflow will collect input from developers and trigger our GitHub Repository Onboarding pipeline.

#### Before you beginDirect link to heading(before-you-begin-1)

Before creating the workflow, ensure you have:
- **Pipeline Created**: The GitHub Repository Onboarding pipeline must be created and saved.
- **Pipeline URL**: Note down your **pipeline URL** for the workflow configuration.
- **Harness Account Access**: Permissions to create workflows in your Harness project.
- **Project Details**: Your account ID, organization ID, and project ID.

#### Workflow overviewDirect link to heading(workflow-overview)

**🔤 Inputs Required:**
- **Repository Information**: Organization name, repository name, and description
- **Branch Configuration**: Feature branch name for initial development
- **Authentication**: Secure token handling for all Workflow requests \(automatically generated\)

**⚡ Actions Performed:**
- **Pipeline Triggering**: Initiates the GitHub Repository Onboarding pipeline with user inputs
- **Parameter Mapping**: Converts form inputs to pipeline variables seamlessly

**📊 Outputs Provided:**
- **Execution Tracking**: Direct link to monitor pipeline progress in real-time
- **Status Updates**: Immediate feedback on workflow submission and pipeline initiation

#### Create the workflowDirect link to heading(create-the-workflow)

**Step 1: Navigate to IDP workflows**
1. **Go to Harness IDP** in your Harness account
2. **Navigate to Workflows** in the left sidebar
3. **Click "Create Workflow"** to start creating a new workflow

**Step 2: Configure basic workflow settings**
1. **Workflow Name**: `GitHub Repository Onboarding`
2. **Identifier**: `GitHub_Repository_Onboarding`
3. **Description**: `Self-service workflow for creating GitHub repositories with automated setup`
4. **Owner**: Set to your username or team

![][img-1]

**Step 3: Configure the workflow YAML**

Use the following YAML configuration for your workflow:

#### Understand the workflow configurationDirect link to heading(understand-the-workflow-configuration)

**1️⃣ Input parameters section**

The `parameters` section in the Workflow YAML defines the form fields that developers will fill out:

**Required Fields:**
- **orgName**: GitHub organization where the repository will be created.
- **repoName**: Name of the new repository.
- **branchName**: Initial feature branch name.

**Optional Fields:**
- **repoDesc**: Description for the repository

**Authentication:**
- **token**: Harness API token for pipeline execution \(automatically handled\)

**2️⃣ Steps section**

The Workflow contains one main step:

**trigger Step:**
- **Purpose**: Triggers the GitHub Repository Onboarding pipeline
- **Action**: `trigger:harness-custom-pipeline`
- **Input Mapping**: Maps input form parameters to pipeline variables

**3️⃣ Output section**

**Pipeline Details Link:**
- Provides a direct link to view the pipeline execution

#### Workflow YAML configurationDirect link to heading(workflow-yaml-configuration)

Workflow YAML Configuration
* * *
* * *

### Tutorial outcomeDirect link to heading(tutorial-outcome)

This tutorial creates a complete **self-service GitHub repository onboarding system**. Here is what happens when a developer uses your workflow:

**🚀 Developer experience \(in a nutshell\)**
1. **Developer Action**: Fills out a simple form in Harness IDP with repository details
2. **Workflow Execution**: Submits the form and receives immediate confirmation
3. **Pipeline Automation**: 8-step pipeline executes automatically in the background
4. **Repository Ready**: Fully configured repository appears in your GitHub organization

**Automated outcomes in your GitHub organization**

When the pipeline completes successfully, the following will be automatically created and configured in your GitHub organization:

**Repository Structure:**
- ✅ **New GitHub repository** with the specified name and description
- ✅ **Feature branch** created for initial development work
- ✅ **Standard project files** generated and committed:
 - `README.md` with project documentation template
 - `demo.yaml` with project metadata and configuration
 - `.gitignore` with comprehensive exclusion rules

**Security Configuration:**
- ✅ **Repository ruleset** applied to the default branch:
 - Requires pull request reviews \(1 approval minimum\)
 - Dismisses stale reviews when new commits are added
 - Requires code owner reviews when applicable
 - Prevents branch deletion and force pushes

**CI/CD Integration:**
- ✅ **Webhook configured** for automated pipeline triggering:
 - Monitors `push`, `pull_request` and `release` events
 - Sends JSON payloads to your specified webhook URL

**End result**

Developers can now create production-ready repositories in minutes instead of hours, with all security and CI/CD configurations applied automatically. The platform team maintains control over standards while enabling developer self-service at scale.

| [Previous Use HarnessEntitySelector to Populate Dropdowns](../../../../internal-developer-portal/use-idp/self-service-workflows/workflows-tutorials/harness-entity-selector.md) | [Next Get User Group with Backend Proxy](../../../../internal-developer-portal/use-idp/self-service-workflows/workflows-tutorials/user-group-dynamic-picker.md) |

Last updated 2 months ago

Was this helpful?
```
pipeline:
 name: github-repo-onb
 identifier: githubrepoonb
 projectIdentifier: idpprojectsc
 orgIdentifier: neworg
 tags: {}
 stages:
  - stage:
    name: github-repo
    identifier: githubrepo
    description: ""
    type: IDP
    spec:
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
    tags: {}
```
```
variables:
 - name: repo_name
  type: String
  description: "Name of the repository to create"
  required: true
  value: <+input>
 - name: org_name
  type: String
  description: "GitHub organization name"
  required: true
  value: <+input>
 - name: repo_desc
  type: String
  description: "Repository description"
  required: true
  value: <+input>
 - name: repo_branch_name
  type: String
  description: "Feature branch name"
  required: true
  value: <+input>
 - name: github_app_id
  type: String
  description: "Numeric GitHub App ID"
  required: true
  value: <YOUR_GITHUB_APP_ID>
 - name: webhook_url
  type: String
  description: "Webhook URL for CI/CD integration"
  required: true
  value: <+input>
```
```
- step:
  type: CreateRepo
  name: Create Repository
  identifier: create_repo
  spec:
   connectorType: Github
   connectorRef: account.your_github_connector
   organization: <+pipeline.variables.org_name>
   repository: <+pipeline.variables.repo_name>
   repoType: public
   description: <+pipeline.variables.repo_desc>
   defaultBranch: main
```
```
<+execution.steps.generate_github_token.output.outputVariables.GITHUB_APP_TOKEN>
```
```
- step:
  type: Plugin
  name: Generate GitHub App Token
  identifier: generate_github_token
  spec:
   connectorRef: <YOUR_CONTAINER_REGISTRY_CONNECTOR>
   image: plugins/github-app-token:latest
   settings:
    app_id: <+pipeline.variables.github_app_id>
    private_key: <+secrets.getValue("account.github-app-private-key")>
    owner: <+pipeline.variables.org_name>
    repositories: <+pipeline.variables.repo_name>
```
```php
set -e
set +x

 "https://api.github.com/repos/$OWNER/$REPO" | grep '"default_branch":' | sed -E 's/.*"([^"]+)".*/\1/')

 "https://api.github.com/repos/$OWNER/$REPO/git/ref/heads/$BASE_BRANCH" | grep '"sha":' | head -n 1 | sed -E 's/.*"([^"]+)".*/\1/')

 -d "{\"ref\":\"refs/heads/$BRANCH_NAME\",\"sha\":\"$SHA\"}" \

 "https://api.github.com/repos/$OWNER/$REPO/git/refs"

echo "✅ Branch '$BRANCH_NAME' created in $OWNER/$REPO"
```
```php
- step:
  type: Run
  name: Create Feature Branch
  identifier: create_branch
  spec:
   connectorRef: account.harnessImage
   image: node:18
   shell: Bash
   command: |-
    #!/bin/bash
    set -e
    set +x

    echo "🌿 Creating branch '$BRANCH_NAME' in $OWNER/$REPO"

    # Get the default branch SHA
    BASE_BRANCH=$(curl -s -H "Authorization: Bearer $TOKEN" \

     "https://api.github.com/repos/$OWNER/$REPO" | \

     grep '"default_branch":' | sed -E 's/.*"([^"]+)".*/\1/')

     "https://api.github.com/repos/$OWNER/$REPO/git/ref/heads/$BASE_BRANCH" | \

     grep '"sha":' | head -n 1 | sed -E 's/.*"([^"]+)".*/\1/')

    echo "✅ Branch '$BRANCH_NAME' created successfully!"
```
```bash
mkdir <+pipeline.variables.repo_name>
ls -la
echo "📁 Directory '<+pipeline.variables.repo_name>' created successfully"
```
```bash
- step:
  type: Run
  name: Create Directory
  identifier: create_directory
  spec:
   connectorRef: account.harnessImage
   image: node:18
   shell: Sh
   command: |-
    mkdir -p <+pipeline.variables.repo_name>
    ls -la
    echo "📁 Directory '<+pipeline.variables.repo_name>' created successfully"
```
```
#!/bin/bash
set -e

REPO_NAME=<+pipeline.variables.repo_name>

This repository was created using Harness IDP workflow.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
