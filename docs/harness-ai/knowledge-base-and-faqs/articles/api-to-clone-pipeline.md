---
title: "api-to-clone-pipeline"
path: /harness-ai/knowledge-base-and-faqs/articles/api-to-clone-pipeline.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Clone Pipeline through APIDirect link to heading(clone-pipeline-through-api)

This knowledge base article walks you through how you can clone the pipeline through API also.

### cURL request to performDirect link to heading(curl-request-to-perform)

Example cURL:

```bash
curl -X POST 'https://app.harness.io/gateway/pipeline/api/pipelines/clone?routingId=<ACCOUNT_ID>&accountIdentifier=<ACCOUNT_ID>&storeType=INLINE' \

 -H 'Content-Type: application/json' \

 -H 'Authorization: Bearer YOUR BEARER TOKEN' \

 -d '{
  "cloneConfig": {
    "connectors": false,
    "inputSets": false,
    "templates": false,
    "triggers": false
  },
  "connectors": false,
  "inputSets": false,
  "templates": false,
  "triggers": false,
  "destinationConfig": {
    "orgIdentifier": "DemoOrg",
    "projectIdentifier": "Test1",
    "pipelineIdentifier": "testpipeline",
    "pipelineName": "testpipeline"
  },"sourceConfig":{
  "orgIdentifier": "DemoOrg",
  "pipelineIdentifier": "testpipeline_Clone",
  "projectIdentifier": "Test2"
}
}'
```
| [Previous Ansible](../../../harness-ai/knowledge-base-and-faqs/articles/ansible.md) | [Next API to run a pipeline with runtime inputs](../../../harness-ai/knowledge-base-and-faqs/articles/api-to-run-a-pipeline-with-runtime-inputs.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.