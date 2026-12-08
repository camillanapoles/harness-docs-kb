---
title: "step-3-create-self-service-workflows-get-started"
path: /internal-developer-portal/new-to-idp/get-started/step-3-create-self-service-workflows-get-started.md
depth: 3
in_degree: 1
out_degree: 7
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before getting started with **Workflows** in IDP 2.0, ensure you have the following prerequisites:
- **IDP 2.0** is enabled behind the `IDP_2_0` Feature Flag. Contact [**Harness Support**](https://support.harness.io/) to enable it on your account.
- You should have a clear understanding of [**Managing Workflows**](../../../internal-developer-portal/use-idp/self-service-workflows/manage-workflow-2o.md) and [**Workflow YAML**](../../../internal-developer-portal/use-idp/self-service-workflows/workflowyaml.md) to effectively configure and use the components of a Workflow.
- It is recommended to have a **Harness Pipeline** in place, which acts as the orchestrator for Self-Service Workflows. Go to [Setting Up the Backend with IDP Pipeline](../../../internal-developer-portal/use-idp/self-service-workflows/create-workflow/harness-pipeline.md) to set up a Harness IDP Pipeline.
* * *

### Create a workflowDirect link to heading(create-a-workflow)

In this guide, you will create a **"Hello World" Workflow** that:
- **Input**: Collects developer information through a simple form
- **Process**: Triggers a **Harness Pipeline** to process the information
- **Output**: Generates a personalized welcome message

This example showcases the fundamental workflow pattern: **Input → Process → Output** that can be applied to any automation use case.
* * *

#### Step 1: Understand workflow componentsDirect link to heading(step-1-understanding-workflow-components)

Before creating your workflow, it is important to understand the key components that make up a Self-Service Workflow. A Workflow is defined through a **YAML configuration file** that contains all the Workflow's metadata and logic. Go to [Workflow YAML](../../../internal-developer-portal/use-idp/self-service-workflows/workflowyaml.md) to review the full YAML structure.

This YAML has **three main components** that work together to facilitate Workflow automation:

**1. Workflow frontend \(parameters\)**

The **Workflow Frontend** serves as the entry point where users fill in necessary details to execute the Workflow. This component configures the **input fields** required for the Workflow. This includes form fields, validation rules, and user interface elements that collect information from users.

**In our example**: We will create a form to collect developer information with validation and default values. The `spec.parameters` field defines the input form structure, with each parameter representing a form page or section.

Go to to configure input fields and validation rules.

Example: Workflow Frontend YAML

**2. Workflow backend \(steps\)**

The **Workflow Backend** is the "brain" of your Workflow - it takes user inputs from the frontend and performs the desired automation tasks. This component configures the **actions** to be triggered and the **orchestration pipelines** to be executed. This includes the core execution units that define the Workflow logic.

**In our example**: We will trigger a Harness Pipeline that processes the developer information and generates a welcome message. The `steps` field defines the automation actions, with each step having an `id`, `name`, `action`, and `input` configuration.

Go to to configure the actions that run when a user executes the Workflow.

Example: Workflow Backend YAML

**3. Workflow outputs**

**Workflow Outputs** configure **output variables** to be used after backend execution. This includes links to created resources, status messages, and feedback for users.

**In our example**: We will display a success message and provide a link to view the pipeline execution. The `output` field defines what users see after completion, with `links` for navigation and `text` for messages.

Go to to configure the links and text a user receives after execution.

Example: Workflow Outputs YAML

**Workflow metadata**

**Workflow Metadata** provides **information** about the Workflow itself, including name, description, tags, and ownership details for catalog discovery.

**In our example**: We will define basic metadata to make our workflow discoverable and understandable. The `metadata` section contains the workflow's identity, while the `spec` section defines ownership and type.

Go to [Workflow YAML Structure](../../../internal-developer-portal/use-idp/self-service-workflows/workflowyaml.md) to review every field in the Workflow YAML.

**Note:** When creating Workflows through the Harness IDP UI, this metadata can be automatically generated based on the information you provide in the creation form.

Example: Workflow Metadata YAMLExample Workflow YAML

#### Step 2: Create the supporting Harness IDP pipelineDirect link to heading(step-2-create-the-supporting-harness-idp-pipeline)

Harness IDP Workflows can trigger Harness Pipelines to perform the actual automation. This is used to handle the backend orchestration of the Workflow. First, create a simple pipeline that will process your workflow inputs.

Example Pipeline YAML

Create the supporting Harness IDP Pipeline
1. Navigate to **Pipelines** in your Harness IDP project.
2. Click **Create a Pipeline**.
3. Add a **Developer Portal Stage** with a **Run** step. This step will execute the given shell script that will generate the welcome message.
1. Configure the pipeline with these **variables**:
  - `developer_name` \(String, Runtime Input\)
  - `team_name` \(String, Runtime Input\)
  - `favorite_language` \(String, Runtime Input\)
2. **Save** the pipeline and copy its **execution URL**. This URL will be used in the Workflow YAML to trigger the pipeline.
* * *

#### Step 3: Create the workflowDirect link to heading(step-3-create-the-workflow)

Now create the workflow that will collect user inputs and trigger your pipeline.

Create Workflow in Harness IDP
1. Navigate to **IDP** and click **Create** in the sidebar.
2. Select **Workflow** from the entity types.
3. **Fill in basic details**:
  - **Name**: `Hello World Workflow`
  - **Description**: `A simple workflow to demonstrate self-service automation`
  - **Tags**: `getting-started`, `demo`
4. **Define the scope**: Choose Account, Org, or Project level scope access.
5. **Review the YAML**: Switch to the YAML view and paste your Workflow YAML here. Replace `YOUR_PIPELINE_URL_HERE` with your actual pipeline URL.
6. **Save** the Workflow and navigate to the Catalog to find your "Hello World Workflow".
* * *

#### Step 4: Execute your workflowDirect link to heading(step-4-execute-your-workflow)

Once created, execute your workflow to ensure it works correctly.
1. **Navigate to the Catalog** and find your "Hello World Workflow".
2. **Click on the workflow** to open its details page.
3. **Click Launch** to start the workflow execution.
4. **Fill out the form** with your information:
  - Enter your name
  - Specify your team
  - Select your favorite programming language
5. **Submit the form** and watch the pipeline execute.
6. **View the results** in the pipeline execution logs.
* * *

### Next stepsDirect link to heading(next-steps)

Now that you have learned how to create and manage a Workflow, here is what to explore next:
1. Deep dive into the [Workflow YAML](../../../internal-developer-portal/use-idp/self-service-workflows/workflowyaml.md)
2. Learn how to configure [Inputs](../../../internal-developer-portal/use-idp/self-service-workflows/create-workflow/flows-input.md), [Actions](../../../internal-developer-portal/use-idp/self-service-workflows/create-workflow/custom-actions.md) and [Outputs](../../../internal-developer-portal/use-idp/self-service-workflows/create-workflow/outputs.md) in a Workflow.
3. Explore how to [setup a Harness IDP Pipeline](../../../internal-developer-portal/use-idp/self-service-workflows/create-workflow/harness-pipeline.md).
4. Learn how to [configure RBAC](../../../internal-developer-portal/admin-and-customization/rbac/workflow-rbac.md) for Workflows.

Last updated 1 month ago

Was this helpful?
```typescript
spec:
 parameters:
  - title: Developer Information
   description: Tell us about yourself
   type: object
   required:
    - developer_name
    - team_name
   properties:
    developer_name:
     title: Your Name
     type: string
     description: Enter your full name
    team_name:
     title: Your Team
     type: string
     description: Which team do you belong to?
    favorite_language:
     title: Favorite Programming Language
     type: string
     enum:
      - JavaScript
      - Python
      - Java
      - Go
      - Other
     default: JavaScript
```
```
steps:
 - id: trigger-pipeline
  name: Trigger Welcome Pipeline
  action: trigger:harness-custom-pipeline
  input:
   url: "YOUR_PIPELINE_URL_HERE"
   inputset:
    developer_name: ${{ parameters.developer_name }}
    team_name: ${{ parameters.team_name }}
    favorite_language: ${{ parameters.favorite_language }}
   apikey: ${{ parameters.token }}
```
```
output:
 links:
  - title: View Pipeline Execution
   url: ${{ steps.trigger.output.PipelineUrl }}
 text:
  - title: Success!
   content: |
    Welcome! Your workflow completed successfully.

    This demonstrates how Self-Service Workflows can:
    - Collect input from developers
    - Process that input automatically
    - Provide immediate feedback
```
```
apiVersion: harness.io/v1
kind: Workflow
type: service
identifier: helloworldworkflow
name: Hello World Workflow
owner: platform-team
metadata:
 description: A simple workflow to demonstrate self-service automation
 tags:
  - getting-started
  - demo
```
```typescript
apiVersion: harness.io/v1
kind: Workflow
type: service
identifier: helloworldworkflow
name: Hello World Workflow
owner: platform-team
spec:
 output:
  links:
   - title: View Pipeline Execution
    url: ${{ steps.trigger.output.PipelineUrl }}
  text:
   - title: Success!
    content: |
     Welcome! Your workflow completed successfully.

     This demonstrates how Self-Service Workflows can:
     - Collect input from developers
     - Process that input automatically
     - Provide immediate feedback
 parameters:
  - title: Developer Information
   description: Tell us about yourself
   type: object
   required:
    - developer_name
    - team_name
   properties:
    developer_name:
     title: Your Name
     type: string
     description: Enter your full name
    team_name:
     title: Your Team
     type: string
     description: Which team do you belong to?
    favorite_language:
     title: Favorite Programming Language
     type: string
     enum:
      - JavaScript
      - Python
      - Java
      - Go
      - Other
     default: JavaScript
    token:
     title: Harness Token
     type: string
     ui:widget: password
     ui:field: HarnessAuthToken
 steps:
  - id: trigger
   name: Trigger Welcome Pipeline
   action: trigger:harness-custom-pipeline
   input:
    url: YOUR_PIPELINE_URL_HERE
    inputset:
     developer_name: ${{ parameters.developer_name }}
     team_name: ${{ parameters.team_name }}
     favorite_language: ${{ parameters.favorite_language }}
    apikey: ${{ parameters.token }}
metadata:
 description: A simple workflow to demonstrate self-service automation
 tags:
  - getting-started
  - demo
```
```bash
pipeline:
 name: hello-world-pipeline
 identifier: helloworldpipeline
 projectIdentifier: <PROJECT-IDENTIFIER>
 orgIdentifier: <ORG-IDENTIFIER>
 tags: {}
 stages:
  - stage:
    name: idp-hello-world
    identifier: idphelloworld
    type: IDP
    spec:
     execution:
      steps:
       - step:
         type: Run
         name: Hello-World
         identifier: HelloWorld
         spec:
          connectorRef: account.harnessImage
          image: node:18
          shell: Sh
          command: |-
           echo "Welcome to Harness IDP, <+pipeline.variables.developer_name>!"
           echo "Team: <+pipeline.variables.team_name>"
           echo "Favorite Language: <+pipeline.variables.favorite_language>"
           echo "Workflow completed successfully!"
     platform:
      os: Linux
      arch: Arm64
     runtime:
      type: Cloud
      spec: {}
    tags: {}
 variables:
  - name: developer_name
   type: String
   required: true
   value: <+input>
  - name: team_name
   type: String
   required: true
   value: <+input>
  - name: favorite_language
   type: String
   required: true
   value: <+input>
```
```bash
echo "Welcome to Harness IDP, <+pipeline.variables.developer_name>!"
echo "Team: <+pipeline.variables.team_name>"
echo "Favorite Language: <+pipeline.variables.favorite_language>"
echo "Workflow completed successfully!"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Service and Infrastructure onboarding** in today's world is slow, manual and tedious. Developers often spend days, or even weeks, setting up new software and completing Day-2 operations. This inefficiency arises from either waiting for ticket resolutions \(TicketOps\) or manually handling repetitive tasks, which results in a poor developer experience and decreased productivity.

Harness IDP addresses these challenges with **Self-Service Workflows**.

Workflows enable developer self-service by automating manual tasks and processes. Using Workflows, platform engineering teams can:
- Automate new service onboarding.
- Simplify Day 2 operations for developers.
- Provide developers with **golden paths** to production that include guardrails and best practices.

This guide will take you through the journey of creating, configuring and executing a starter sample Workflow.

**Want a working Workflow faster?** Install one from the **Workflow Library**, a catalog of out-of-the-box Workflows maintained by Harness. Installing creates the Workflow and its backing Pipeline in your account in a few seconds, and the Pipelines run on Harness Cloud, so there is no infrastructure to set up first. Go to [Workflow Library Overview](../../../internal-developer-portal/use-idp/self-service-workflows/workflow-library/overview.md) to browse what is available.