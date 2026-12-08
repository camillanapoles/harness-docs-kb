---
title: "testing-x509-certificates-subject-filtering-with-agent"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/testing-x509-certificates-subject-filtering-with-agent.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Organizations using Armory Agent and X509 Certificates may run into an issue where it appears that subject filtering isn’t working.[https://docs.armory.io/docs/armory-agent/agent-mtls/](https://docs.armory.io/docs/armory-agent/agent-mtls/) This will typically come up during a testing phase.

### CauseDirect link to heading(cause)

This is a red herring - This is because there are ***grpc endpoints*** that don’t go through the application layer security filtering, rather just informational that has no security risk.

| [Previous terraformer Version doesn't render in pipeline JSON by default](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraformerversion-doesnt-render-in-pipeline-json-by-default.md) | [Next The Role of HELM and Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/the-role-of-helm-and-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.