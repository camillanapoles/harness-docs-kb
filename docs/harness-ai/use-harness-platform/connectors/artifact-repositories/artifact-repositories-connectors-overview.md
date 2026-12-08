---
title: "artifact-repositories-connectors-overview"
path: /harness-ai/use-harness-platform/connectors/artifact-repositories/artifact-repositories-connectors-overview.md
depth: 4
in_degree: 5
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Which artifact repositories Harness connects to, and where the setup steps for each one live.
- How account, org, and project scope affect where you add a connector.
* * *

## Available connectorsDirect link to heading(available-connectors)

For instructions on connecting to a specific artifact repository, see:
- [Add an Artifactory connector](https://github.com/harness/harness-developer-hub/tree/main/docs/platform/use-harness-platform/connectors/artifact-repositories/add-an-artifactory-connector.md)
- [Add a Jenkins connector](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-jenkins-connector.md)
- [Add a Docker registry connector](https://github.com/harness/harness-developer-hub/tree/main/docs/platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector.md)
- [Add an HTTP Helm repository connector](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-http-helm-repo-connector.md)
- [Add an OCI Helm registry connector](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-oci-helm-registry-connector.md)
- [Add a Nexus connector](https://github.com/harness/harness-developer-hub/tree/main/docs/platform/use-harness-platform/connectors/artifact-repositories/add-a-nexus-connector.md)
* * *

## Connector scopesDirect link to heading(connector-scopes)

You can add an artifact repository connector at the account, org, or project scope. Each connector page above explains the steps at the project scope. The process is the same for org and account scope, starting from the corresponding **Connectors** page.
* * *

## Next stepsDirect link to heading(next-steps)
- [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md): Control which delegate runs a connector's operations.
- [Add a secret manager](../../../../harness-ai/troubleshooting-and-resources/tutorials/add-secrets-manager.md): Store the credentials an artifact repository connector uses to authenticate.

| [Previous Artifact repositories](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories.md) | [Next Add a Jenkins connector](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-jenkins-connector.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You connect Harness to an artifact repository by adding an **Artifact Repositories** connector. Once you add the connector, it is available in Pipelines and in Connectors of the same Account, Org, or Project.

You can connect to an artifact repository inline while developing your pipeline, or separately from your Account, Org, or Project **Connectors** page.