---
title: "api-quickstart"
path: /harness-platform/new-experience/harness-platform-resources/automation/api/api-quickstart.md
depth: 5
in_degree: 2
out_degree: 10
images_b64: 0
---
### RequirementsDirect link to heading(requirements)

To use Harness API to manage a resource, you must have the necessary [permissions](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/api-permissions-reference.md) to view, create/edit, or delete that resource. You need one of the following default roles or an equivalent [custom role](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/add-manage-roles.md): Account Administrator, Organization Admin, Project Admin.

You need an understanding of Harness, [RBAC in Harness](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control.md), sending API requests, and mechanisms for sending requests, such as `curl`.

### Create a Harness API key and tokenDirect link to heading(create-a-harness-api-key-and-token)

You need to use API keys to authenticate requests. Create an API key in your Harness user profile, add tokens to the key, and then use the token in your API requests. Go to [Manage API keys](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md) for details.
- **Service accounts:** You can use service account tokens instead of personal API keys and tokens. Go to [Manage service accounts](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/add-and-manage-service-account.md) for details.
- **CORS:** Harness API supports cross-origin resource sharing \(CORS\). This allows interactions between resources from different origins, and it is normally prohibited to prevent malicious behavior. Each API request must provide authentication credentials, either a personal access token or a service account token.
1. Go to your user profile in Harness.
2. Under **My API Keys**, select **API Key**.
3. Enter a **Name** for the API key. **Description** and **Tags** are optional.
4. Select **Save** to create your API key.
5. Select **Token** under your new API key.
6. Enter a **Name** for the token. **Description** and **Tags** are optional.
7. Select **Set Expiration Date** and enter an expiration date in `mm/dd/yyyy` format.
8. Select **Generate Token** and copy the token.
The token is only displayed once. Store the token somewhere secure that you can access when you make API requests.
Your API keys carry many privileges. Do not store them in publicly-accessible areas.
After make sure you always use the new token.

### Get your account IDDirect link to heading(get-your-account-id)

To send API requests, you need your Harness account ID.

You can find your account ID in any Harness URL, for example:

### Use the APIDirect link to heading(use-the-api)

Once you have a token and your account ID, you can start sending requests.

The following examples demonstrate how to create a project, connector, and pipeline using `curl` and the Harness APIs. Although these examples use `curl`, the Harness APIs support many languages, such as Go, Java, and Node.js. You can find examples for other supported languages in the [Harness API reference documentation](https://apidocs.harness.io/).

**RATE LIMITING**

Harness uses rate limiting to control traffic and ensure the stability of the platform. For platform rate limit information, go to [Rate limits](../../../../../harness-platform/new-experience/harness-platform-resources/rate-limits.md).

#### Example: Create a project through APIDirect link to heading(example-create-a-project-through-api)

A Harness [project](../../../../../harness-platform/new-experience/in-harness-new-experience/overview.md) is a group of Harness modules and their pipelines and other resources.

The following `curl` command creates a Harness project called `APISample` in the `default` Harness organization. To use this command replace `ACCOUNT_ID` with your , and replace `API_KEY_TOKEN` with your . If you want to create a project under a different organization, replace `default` in the command with the desired organization ID.

A successful response includes the `project` data from the request, as well as creation timestamps, metadata \(which may be `null`\), and a correlation ID. For example:

If the response is successful, go to your **Projects** in Harness to find your APISample project.

#### Example: Create a connector through APIDirect link to heading(example-create-a-connector-through-api)

Harness connectors contain information necessary to integrate and communicate with third-party tools, such as Docker registries, cloud providers, a source control repositories.

The following `curl` command creates a [Docker registry connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md) called `dockerhub` that connects to Docker Hub anonymously. The connector is created in the `default` Harness organization under the .

To use this command replace `ACCOUNT_ID` with your , and replace `API_KEY_TOKEN` with your .

If you want to create your connector under a different organization, replace `default` in the command with the desired organization ID. If you want to create your connector under a different project, replace `apisample` with the desired project ID.

You can create all types of connectors with this endpoint. For this endpoint's specifications, go to the [Harness API reference documentation](https://apidocs.harness.io/tag/Connectors#operation/createConnector).

A successful response includes the `connector` data from the request, as well as creation timestamps, various metadata and settings, and a correlation ID. For example:

If the response is successful, you can find your new connector in Harness in your APISample project's **Connectors**.

#### Example: Create a pipeline through APIDirect link to heading(example-create-a-pipeline-through-api)

A pipelines are end-to-end workflows. There are several types of pipelines across the Harness modules.

The following `curl` command creates a simple CD pipeline that contains a `hello world` shell script. The pipeline uses [Runtime Inputs](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-inputs.md) \(`<+input>`\) for most settings. The pipeline is created in the `default` Harness organization under the .

If you want to create the pipeline under a different organization, replace `default` in the command with the desired organization ID. If you want to create the pipeline under a different project, replace `apisample` with the desired project ID.

Go to the [Harness API reference documentation](https://apidocs.harness.io/tag/Pipeline#operation/postPipelineV2) for details about this endpoint.

A successful response includes the `pipeline` data from the request, as well as the pipeline ID, various metadata, and a correlation ID. For example:

If the response is successful, you can find your new pipeline in Harness in your APISample project's **Pipelines**.

### Reference documentationDirect link to heading(reference-documentation)

### TroubleshootingDirect link to heading(error-responses)

Harness uses conventional HTTP response codes to indicate the success or failure of an API request.

HTTPS Status Code

Summary

200 - OK

The request has been processed successfully on the server.

400 - Bad Request

The request was not processed successfully due to incorrect syntax or missing parameters.

401 - Unauthorized

The request was unauthorized due to an invalid API Key.

402 - Request Failed

The request cannot be processed.

403 - Forbidden

The API Key does not have permission to perform the request.

404 - Not Found

The requested resource does not exist.

429 - Server Errors

The rate limit is exceeded.

500, 502, 503, 504 - Server Errors

The Harness server encountered an unexpected error.

| [Previous API](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api.md) | [Next Manage API keys](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md) |

Last updated 5 days ago

Was this helpful?
```
https://app.harness.io/ng/#/account/ACCOUNT_ID/home/get-started
```
```bash
curl -i -X POST \

 'https://app.harness.io/ng/api/projects?accountIdentifier=ACCOUNT_ID&orgIdentifier=default' \

 -H 'Content-Type: application/json' \

 -H 'x-api-key: API_KEY_TOKEN' \

 -d '{
  "project": {
   "orgIdentifier": "default",
   "identifier": "apisample",
   "name": "APISample",
   "color": "#0063F7",
   "modules": [],
   "description": "",
   "tags": {}
  }
 }'
```
```
{
"status": "SUCCESS",
"data": {
"project": {},
"createdAt": 0,
"lastModifiedAt": 0,
"isFavorite": true
},
"metaData": { },
"correlationId": "string"
}
```
'https://app.harness.io/ng/api/connectors?accountIdentifier=ACCOUNT_ID' \

-d '{
"connector": {
"name": "dockerhub",
"identifier": "dockerhub",
"description": "",
"accountIdentifier": "ACCOUNT_ID",
"orgIdentifier": "default",
"projectIdentifier": "apisample",
"tags": {},
"type": "DockerRegistry",
"spec": {
"connectorType": "DockerConnector",
"dockerRegistryUrl": "https://index.docker.io/v2/",
"providerType": "DockerHub",
"auth":
"type": "Anonymous"
}
}
}'
```
```
{
"status": "SUCCESS",
"data": {
"connector": {},
"createdAt": 0,
"lastModifiedAt": 0,
"status": {},
"activityDetails": {},
"harnessManaged": true,
"gitDetails": {},
"entityValidityDetails": {},
"governanceMetadata": {},
"isFavorite": true
},
"metaData": { },
"correlationId": "string"
}
```
 'https://app.harness.io/pipeline/api/pipelines/v2?accountIdentifier=ACCOUNT_IT&orgIdentifier=default&projectIdentifier=apisample' \

 -H 'Content-Type: application/yaml' \

 -d 'pipeline:
   name: api example
   identifier: api_example
   allowStageExecutions: false
   projectIdentifier: apisample
   orgIdentifier: default
   tags: {}
   stages:
     - stage:
        name: Sample Deploy Stage
        identifier: Sample_Deploy_Stage
        description: ""
        type: Deployment
        spec:
          serviceConfig:
            serviceRef: <+input>
            serviceDefinition:
              spec:
                variables: []
              type: Kubernetes
          infrastructure:
            environmentRef: <+input>
            infrastructureDefinition:
              type: KubernetesDirect
              spec:
                connectorRef: <+input>
                namespace: <+input>
                releaseName: release-<+INFRA_KEY_SHORT_ID>
            allowSimultaneousDeployments: false
          execution:
            steps:
              - step:
                 name: shell
                 identifier: shell
                 type: ShellScript
                 spec:
                   shell: Bash
                   onDelegate: true
                   source:
                     type: Inline
                     spec:
                       script: echo "hello world!"
                   environmentVariables: []
                   outputVariables: []
                   executionTarget: {}
                 timeout: 10m
            rollbackSteps: []
        tags: {}
        failureStrategies:
          - onFailure:
             errors:
               - AllErrors
             action:
               type: StageRollback
 '
```
```
{
"status": "SUCCESS",
"data": {
"identifier": "string",
"governanceMetadata": {}
},
"metaData": { },
"correlationId": "string"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness REST API provides programmatic access to Harness resources, allowing you to automate configuration, and manage the platform at scale.

Any resource you can create in Harness, you can also create with the Harness REST API.

**API REFERENCE DOCUMENTATION**

For detailed documentation of endpoints and other Harness API reference information, go to the [Harness API reference documentation](https://apidocs.harness.io/).