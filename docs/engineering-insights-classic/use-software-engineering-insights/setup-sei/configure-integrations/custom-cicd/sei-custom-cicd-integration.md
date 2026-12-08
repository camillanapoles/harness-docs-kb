---
title: "sei-custom-cicd-integration"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/custom-cicd/sei-custom-cicd-integration.md
depth: 5
in_degree: 5
out_degree: 4
images_b64: 0
---
### API specificationDirect link to heading(api-specification)
- **Method:** `POST`
- **Base URL \(Environment: PROD2\):** `https://app.harness.io/gratis/sei/api/v1/`
- **Base URL \(Environment: PROD1\):** `https://app.harness.io/prod1/sei/api/v1/`
- **Base URL \(Environment: PROD3\):** `https://app3.harness.io/sei/api/v1/`
- **Base URL \(Environment: EU\):** `https://accounts.eu.harness.io/sei/api/v1/`
- **Header:** Requires Harness SEI ApiKey authorization. The content type is `application/json`.
- **Body:** Contains a data object with `request_type` and `payload`.

Send CI/CD data to SEI

**Parameters**

**Header**
- Authorization: ApiKey `<HARNESS_SEI_API_KEY>`
- Content-Type: `application/json`

**Body**
- Data:

```
{
 "pipeline": "<PIPELINE_NAME>",
 "user_id": "<TRIGGER_USER_ID>",
 "repo_url": "<REPO_URL>",
 "start_time": <EPOCH_START_TIME_IN_MS>,
 "result": "<BUILD_RESULT>",
 "duration": <DURATION_IN_MS>,
 "build_number": <BUILD_NUMBER>,
 "instance_guid": "<INSTANCE_GUID>",
 "instance_name": "<INSTANCE_NAME>",
 "instance_url": "<INSTANCE_URL>",
 "job_run": {
  "stages": [
   {
    "displayName": "<STAGE_NAME>",
    "displayDescription": "<STAGE_DESCRIPTION>",
    "result": "<STAGE_RESULT>",
    "state": "<STAGE_STATE>",
    "durationInMillis": <STAGE_DURATION>,
    "steps": [
     {
      "displayName": "<STEP_NAME>",
      "displayDescription": "<STEP_DESCRIPTION>",
      "result": "<STEP_RESULT>",
      "state": "<STEP_STATE>",
      "durationInMillis": <STEP_DURATION>
     }
    ]
   }
  ]
 },
 "job_full_name": "<JOB_FULL_NAME>",
 "qualified_name": "<QUALIFIED_JOB_NAME>",
 "branch_name": "<BRANCH_NAME>",
 "module_name": "<MODULE_NAME_OR_NULL>",
 "scm_commit_ids": ["<COMMIT_ID_1>", "<COMMIT_ID_2>"],
 "job_run_params": [
  {
   "type": "<PARAM_TYPE>",
   "name": "<PARAM_NAME>",
   "value": "<PARAM_VALUE>"
  }
 ],
 "ci": <BOOLEAN_CI>,
 "cd": <BOOLEAN_CD>,
 "artifacts": [
  {
   "input": <BOOLEAN_IS_INPUT>,
   "output": <BOOLEAN_IS_OUTPUT>,
   "type": "<ARTIFACT_TYPE>",
   "location": "<ARTIFACT_LOCATION_URL>",
   "name": "<ARTIFACT_NAME>",
   "qualifier": "<ARTIFACT_QUALIFIER>"
  }
 ],
 "trigger_chain": [
  {
   "id": "<TRIGGER_ID>",
   "type": "<TRIGGER_TYPE>"
  }
 ]
}
```
Here is an example of a request on the PROD2 environment:

The base URL is relative to the environment you are using. You will need to replace it with the actual URL that is specific to your environment.

#### Payload fieldsDirect link to heading(payload-fields)

The payload is an object with required and optional fields.

**Required Fields**

Field

Data Type

Description

`pipeline`

string

The name of the CI/CD job.

`job_full_name`

A human-readable identifier for the job, often the same as the pipeline name.

`qualified_name`

A qualified name for the job, typically the same as the pipeline name.

`instance_name`

The identifier for the CI/CD instance \(not the UUID\).

`instance_guid`

UUID \(Universally Unique Identifier\) for the CI/CD instance. To generate a UUID for the integration, you can use the `https://app.harness.io/gateway/sei/api/v1/custom-cicd` API.

`start_time`

integer

Job start time in epoch milliseconds.

`duration`

Job duration in milliseconds.

`result`

The result of the job, either `SUCCESS` or `FAILURE`.

`build_number`

The build number associated with the job.

**Optional Fields**

`user_id`

User identifier in string.

`job_run_params`

array

An array of parameters associated with the job run.

`scm_commit_ids`

array of strings

An array of commit IDs related to the execution.

`repo_url`

The URL of the repository related to the job.

`instance_url`

URL of the CI/CD instance.

`job_run`

object

Information about the job run, including stages, steps, and their results.

`module_name`

The name of the module related to the job.

`ci` and `cd`

boolean

One is true and the other is false, depending on whether this is for a CI job or a CD job.

`artifacts`

array of objects

An array of information about the job run, including input, output, type, location, name, qualifier, hash, and metadata.

`trigger_chain`

Information about the chain of triggers.

`branch_name`

The name of the branch related to the job.

`project_name`

The name of the project related to the job.

`web_url`

URL

Contains the pipeline execution URL.

Here is an example payload:

### Generate UUID / GUIDDirect link to heading(generate-uuid-guid)

Follow the steps to generate a **Globally Unique Identifier \(GUID\)**. A GUID is used to uniquely identify your custom integration when making requests to the Harness API or configuring Propels.

#### RequirementsDirect link to heading(requirements)
- Access to **Harness SEI API** with a valid access token.

#### Step 1: Create a CI/CD integrationDirect link to heading(step-1-create-a-cicd-integration)

Create a placeholder custom integration that will be the container for the data. Harness recommends using **Custom** as the integration type.
1. Go to **Integrations** under **Settings**, select the **Custom integration**, and click **Install**.
2. Fill in the following details:
Field
Description
Name
Add a name to the integration.
Description
Add a description \(optional\).
Tags
Add tags if needed \(optional\).
3. Click **Save** to save the integration. This will automatically download the `satellite.yml` file with the `<INTEGRATION_ID>`.

#### Step 2: Generate a CI/CD Instance GUID associated with that integrationDirect link to heading(step-2-generate-a-cicd-instance-guid-associated-with-that-integration)

Next, generate a CI/CD instance GUID associated with that integration. This needs to be done with a request to the **Harness SEI API**.

Here is an example using a cURL command:

Use the `<INTEGRATION_ID>` of the placeholder custom integration created during Step 1. It can be found in the `satellite.yml` file. This will generate a GUID for the integration named **Custom CI/CD Integration**.

#### Step 3: Integrate directly with the CI/CD Webhook APIDirect link to heading(step-3-integrate-directly-with-the-cicd-webhook-api)

You can directly integrate using webhooks as documented above. Make sure to provide the CI/CD instance GUID and name generated in the previous step.

Another option is to integrate using Propels, which allows you to run custom automated workflows directly in Harness SEI. Continue to Step 4 to use this approach.

#### Step 4: Import a Propel from the Templates GitHub repositoryDirect link to heading(step-4-import-a-propel-from-the-templates-github-repository)

Harness SEI provides templates for using Propels, which can be imported from this [GitHub repository](https://github.com/harness/harness-sei-propels-templates). You can customize these templates to suit your specific CI/CD tool, such as Jenkins.

#### Step 5: Configure the PropelDirect link to heading(step-5-configure-the-propel)

Once you have generated a GUID in Step 2, make sure to update it in the Propel. This is required to identify and link your custom CI/CD integration.

#### Step 6: Automate the Propel to run on a scheduleDirect link to heading(step-6-automate-the-propel-to-run-on-a-schedule)

Edit the first node of the Propel to configure a schedule for automation tasks for your custom CI/CD integration. You can use automation to trigger CI/CD jobs, manage deployments, and monitor the integration's performance.

| [Previous Custom CICD](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/custom-cicd.md) | [Next BETA integrations](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations.md) |

Last updated 6 days ago

Was this helpful?
```bash
curl --location '<BASE_URL>/custom-cicd' \
--header 'Authorization: ApiKey <HARNESS_SEI_API_KEY>' \
--header 'Content-Type: application/json' \
--data-raw '{
 "pipeline": "<PIPELINE_NAME>",
 "job_full_name": "<JOB_FULL_NAME>",
 "qualified_name": "<QUALIFIED_JOB_NAME>",
 "instance_guid": "<INSTANCE_GUID>",
 "instance_name": "<INSTANCE_NAME>",
 "result": "<BUILD_RESULT>",
 "user_id": "<USER_ID>",
 "repo_url": "<REPO_URL>",
 "start_time": <EPOCH_START_TIME_IN_MS>,
 "duration": <DURATION_IN_MS>,
 "build_number": <BUILD_NUMBER>,
 "instance_url": "<CI_CD_INSTANCE_URL>",
 "branch_name": "<BRANCH_NAME>",
 "project_name": "<PROJECT_NAME>"
}'
```
```
{
 "instance_guid": "666ba79b-3f3d-4236-ac04-4686ce526705",
 "job_full_name": "Pipeline-2",
 "pipeline": "Pipeline-2",
 "qualified_name": "Pipeline-2",
 "project_name": "Project-A",
 "user_id": "BENJAMIN",
 "repo_url": "https://api.github.com/users/benjamin.franklin",
 "start_time": 1711603545000,
 "result": "SUCCESS",
 "duration": 780000,
 "build_number": 42,
 "instance_name": "Jenkins-1",
 "instance_url": "http://localhost",
 "branch_name": "master",
 "module_name": null,
 "scm_commit_ids": [
  "64be72b2c1f7d2a33082f98a40a848880fcdcd5e"
 ],
 "job_run_params": [
  {
   "type": "StringParameterValue",
   "name": "version",
   "value": "1"
  },
  {
   "type": "StringParameterValue",
   "name": "revision",
   "value": "1"
  }
 ],
 "ci": true,
 "cd": false,
 "artifacts": [
  {
   "input": false,
   "output": true,
   "type": "container",
   "location": "http://generated/image/location",
   "name": "image1",
   "qualifier": "1"
  }
 ],
 "trigger_chain": [
  {
   "id": "SCMTrigger",
   "type": "SCMTriggerCause"
  }
 ],
 "web_url": "http://somelink-updated.com"
}
```
```bash
curl --location '<BASE_URL>/cicd/instances' \
--header 'Authorization: ApiKey <HARNESS_SEI_API_KEY>' \
--header 'Content-Type: application/json' \
--data '{
  "integration_id": "<INTEGRATION_ID>",
  "name": "Custom CI/CD Integration",
  "type": "jenkins",
}'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CUSTOM CI/CD INTEGRATIONS**

Custom CI/CD integrations require the `SEI_ENABLE_CUSTOM_CICD` feature flag to be enabled in your account. To request access, contact [Harness Support](../../../../../engineering-insights-classic/troubleshooting-and-resources/sei-support.md).

Harness SEI supports custom CI/CD integrations using the `/v1/custom-cicd` API. You can use this API to create integrations with CI/CD tools that do not have a dedicated SEI integration.

If you have enabled an allowlist in your CI/CD tool, certain Harness IP addresses must be added to it in order to allow communication between the Harness Platform and the CI/CD tool. If the necessary IPs are not whitelisted, the integration may fail to authenticate or sync data properly.

To ensure your integration can work correctly, refer to the list of [Harness Platform IPs](../../../../../harness-platform/use-harness-platform/references/allowlist-harness-domains-and-ips.md) that may need to be whitelisted in your firewall.

Configure the API according to the following specifications provided below.