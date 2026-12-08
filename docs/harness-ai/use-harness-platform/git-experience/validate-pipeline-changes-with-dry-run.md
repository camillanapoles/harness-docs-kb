---
title: "validate-pipeline-changes-with-dry-run"
path: /harness-ai/use-harness-platform/git-experience/validate-pipeline-changes-with-dry-run.md
depth: 3
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to validate pipeline YAML.
- How to for valid and invalid pipelines.
- How checks connectors and codebase settings.
- How to recognize the of dry run validation.

## What is dry run validation?Direct link to heading(what-is-dry-run-validation)

Dry run validation is an API endpoint that validates pipeline YAML without executing the pipeline. Use this endpoint to validate your pipeline changes while editing YAML files in Git before saving them.

The validation performs:
- **YAML schema validation**: Verifies the pipeline structure and syntax.
- **Template expansion**: Validates template references and expands templates during validation.
- **Policy evaluation**: Evaluates OPA policies for the pipeline on save or on run.
- **Semantic validation**: Checks that the connectors and codebase settings in the pipeline are usable. Go to for details.

## Semantic validationDirect link to heading(semantic-validation)

Semantic validation goes beyond YAML structure. It catches connector and codebase problems that would otherwise surface only when the pipeline runs. It applies to both the V0 and V1 pipeline YAMLs, including stages within `parallel` blocks.

Semantic validation is advisory. It does not block the dry run. If Harness cannot complete a check, for example because a connector reference is invalid, it skips that check and still returns the other results.

The checks are:
- **Connector references**: Every connector that the pipeline references exists. Blank values and runtime expressions are skipped.
- **Connector types**: Each connector is a type that the step or setting supports. For example, a container image pull requires a Docker, Google Cloud Platform \(GCP\), Amazon Web Services \(AWS\), or Azure connector.
- **Codebase and clone settings**: The clone and codebase configurations are valid.
- **Harness Cloud builds**: A Continuous Integration \(CI\) stage that runs on Harness Cloud does not use a Git connector that runs on a delegate. Harness Cloud builds cannot use delegate-backed Git connectors.

## Use the API endpointDirect link to heading(use-the-api-endpoint)

### EndpointDirect link to heading(endpoint)

### Request parametersDirect link to heading(request-parameters)

Parameter

Required

Description

`pipeline_yaml`

Yes

Complete pipeline YAML as a string

`pipeline_identifier`

Unique identifier of the pipeline

`branch`

No

Git branch where the pipeline is stored. Optional for an inline pipeline; include it for a Git-backed pipeline

The account, organization, and project identifiers are supplied in the URL path \(`org`, `project`\) and the `Harness-Account` header, not in the request body.

### Example requestDirect link to heading(example-request)

## Response formatDirect link to heading(response-format)

### Successful validationDirect link to heading(successful-validation)

When the pipeline YAML is valid, the endpoint returns a success response:

### Validation errorsDirect link to heading(validation-errors)

When validation fails, the response includes specific error messages indicating what needs to be fixed:

Each entry in the `validation` array describes one validation result. The endpoint returns a `validation_type` and `entity_type` for each entry.

## LimitationsDirect link to heading(limitations)

The dry run validation cannot validate:
- **Expressions**: Pipeline expressions are not validated by the dry run endpoint.
- **Delegate availability**: Whether delegates are available for execution.
- **Cloud provider credentials**: Validity of credentials at execution time.
- **Artifact connectivity**: Whether artifact sources are accessible.
- **Service manifests**: Internal validity of Kubernetes manifests or other service definitions.

## Next stepsDirect link to heading(next-steps)

You have validated pipeline YAML with the dry run endpoint. Continue with the following:
- [Pipeline YAML quickstart](../../../harness-ai/use-harness-platform/pipelines/create-pipeline-quickstart.md): Learn the pipeline YAML schema.
- [Input sets and overlays](../../../harness-ai/use-harness-platform/pipelines/input-sets.md): Manage runtime inputs for your pipelines.

| [Previous Import a template from Git](../../../harness-ai/use-harness-platform/git-experience/import-a-template-from-git.md) | [Next Move inline entities to Git](../../../harness-ai/use-harness-platform/git-experience/move-inline-entities-to-git.md) |

Last updated 26 days ago

Was this helpful?
```
POST /pipeline/api/v1/orgs/{org}/projects/{project}/dry-run
```
```
{
 "pipeline_identifier": "string",
 "pipeline_yaml": "string",
 "branch": "string"
}
```
```bash
curl --location 'https://app.harness.io/pipeline/api/v1/orgs/default/projects/MyProject/dry-run' \
--header 'Accept: application/json' \
--header 'Content-Type: application/json' \
--header 'Harness-Account: <account-id>' \
--data '{
 "pipeline_identifier": "mypipeline",
 "pipeline_yaml": "pipeline:\n name: my-pipeline\n identifier: mypipeline\n ...",
 "branch": "main"
}'
```
```
{
 "is_valid": true,
 "validation": []
}
```
```
{
 "is_valid": false,
 "validation": [
  {
   "validation_type": "string",
   "entity_type": "string",
   "entity_identifier": "string",
   "error_message": "Following yaml paths could not be parsed: ...",
   "hint": "string"
  }
 ]
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The dry run validation endpoint allows you to validate pipeline YAML changes while editing files in Git. This helps catch configuration errors before you commit changes to your repository.