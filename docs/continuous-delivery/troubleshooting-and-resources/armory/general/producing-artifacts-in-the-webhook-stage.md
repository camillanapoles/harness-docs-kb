---
title: "producing-artifacts-in-the-webhook-stage"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/producing-artifacts-in-the-webhook-stage.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

The Webhook Stage is capable of producing artifacts which can be used in downstream stages. This is done by returning a valid array of artifacts in the response of the webhook that you're calling. For example, your webhook may be responsible for generating an artifact and pushing it into an object store such as S3.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

To correctly inform Spinnaker of this artifact, your webhook should respond with the following JSON response.

```
{
  "artifacts": [
    {
      "type": "s3/object",
      "reference": "s3://webhook-example-bucket/webhook-example-object.yaml"
    }
  ]
}
```
In order to use these artifacts within the pipeline, you must first add them under the pipeline **Expected Artifacts section**.

Once you've added a Webhook stage, be sure to add your artifact under the **Produces Artifacts** section in the stage configuration.

For more information on Webhooks, please take a look at the following documentation in our Docs library: [https://docs.armory.io/docs/spinnaker-user-guides/webhooks/](https://docs.armory.io/continuous-deployment/spinnaker-user-guides/webhooks/)

| [Previous Primary and Secondary Contacts and Customer Service Portal Administrators](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/primary-and-secondary-contacts-and-customer-service-portal-administrators.md) | [Next Prometheus Canary Integration](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/prometheus-canary-integration.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.