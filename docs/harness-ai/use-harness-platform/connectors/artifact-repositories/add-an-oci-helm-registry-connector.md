---
title: "add-an-oci-helm-registry-connector"
path: /harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-oci-helm-registry-connector.md
depth: 4
in_degree: 6
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a Harness project so you can pull Helm charts stored in an OCI-compliant registry in a pipeline.
* * *

## Add an OCI Helm Registry connectorDirect link to heading(add-an-oci-helm-registry-connector)

You can add an OCI Helm Registry connector at the project, org, or account scope. This procedure covers the project scope, and the process is the same for org and account. You can also add an OCI Helm Registry connector directly when configuring a Helm chart manifest in a service.

Follow the interactive guide below for a step-by-step walkthrough:

Add an OCI Helm Registry connector in Harness

Perform the following steps to add an OCI Helm Registry connector:
1. Open your Harness project.
2. In **Project Settings**, select **Connectors**.
3. Click **New Connector**, then click **OCI Helm Registry** in **Artifact Repositories**. The OCI Helm Registry settings appear.

### OverviewDirect link to heading(overview)

Name the connector.
1. In **Name**, enter a name for this connector. Optionally, add a description and tags. Click **Continue**.

### DetailsDirect link to heading(details)

Configure the connection details for the OCI registry.
1. Enter the **Helm Repository URL**.
**Supported URL formats**
The OCI Helm connector supports the following URL formats:
  - URL without the `oci://` prefix, for example, `public.ecr.aws`.
  - URL with the `oci://` prefix, for example, `oci://public.ecr.aws`.
  - URL with a port number, for example, `public.ecr.aws:443`.
  - URL with the `oci://` prefix and a port number, for example, `oci://public.ecr.aws`.
2. In **Authentication**, select one of the following options:
  - **Username and Password**: Enter the **Username** for the account. For **Password**, create a new Harness Encrypted Text secret or use an existing one.
  - **Anonymous \(no credentials required\)**. Click **Continue**.

### Delegates setupDirect link to heading(delegates-setup)

Select which delegates can use this connector.
1. In **Delegates Setup**, use any delegate or enter [tags](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) for the specific delegates that you want to allow to connect to this connector. Click **Save and Continue**.

### Test connectionDirect link to heading(test-connection)

Verify that Harness can connect using the settings you entered.
1. Click **Finish** after the connection test succeeds. The connector is listed in **Connectors**.

### Sample YAMLDirect link to heading(sample-yaml)

The following example shows a YAML for the OCI Helm Registry connector created in this guide.

YAML - OCI Helm Registry connector
* * *

## OCI registry notesDirect link to heading(oci-registry-notes)

Keep the following notes in mind when you use an OCI Helm registry connector:
- Helm officially supports OCI registries for Helm version 3.8 and above. Experimental support is available in versions below 3.8.
- You cannot use OCI Helm registries with [Helm Chart Triggers](../../../../harness-ai/use-harness-platform/triggers/trigger-pipelines-on-new-helm-chart.md).
- Harness OCI support is cloud-agnostic, so you can use OCI registries in ACR, GCR, and ECR.
* * *

## Provider-specific authenticationDirect link to heading(provider-specific-authentication)

### Google GCRDirect link to heading(google-gcr)

For GCR as an OCI registry, Harness supports authentication using:
- An access token.
- A JSON key file, where the username is `_json_key_base64` and the password is the base64-encoded JSON key file content.

Harness does not support a username of `_json_key` with an unencrypted JSON key file content as the password.

### AWS ECRDirect link to heading(aws-ecr)

For **Helm Repository URL**, enter the URL for the repo in the format `https://<aws_account_id>.dkr.ecr.<region>.amazonaws.com`. For example: `https://0838475738302113.dkr.ecr.us-west-2.amazonaws.com`.

For **Username**, enter `AWS`.

For **Password**, create a new Harness text secret using the token retrieved with:

For example: `aws ecr get-login-password --region us-west-2`. Copy the output and paste it into a Harness text secret.

**AWS ECR token expiration**

The AWS ECR authorization token is valid for only 12 hours, which is an [AWS limitation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/get-login-password.md#description). You need to refresh the secret regularly to avoid interruptions. Go to AWS's [Private registry authentication](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.md) documentation to automate token refresh.
* * *

## Next stepsDirect link to heading(next-steps)
- [Artifact repository connectors](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/artifact-repositories-connectors-overview.md): learn about the other artifact repository connectors Harness supports.
- [Connect to an HTTP Helm repository](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-http-helm-repo-connector.md): connect to a Helm chart repository hosted on a plain HTTP server instead of an OCI-compliant registry.
- [Deploy Helm Charts](../../../../docs/continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/helm/deploy-helm-charts.md): use the Helm charts pulled by this connector as manifests in a pipeline.
- [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md): control which delegates can connect to this connector.
- [Add a secret manager](../../../../harness-ai/troubleshooting-and-resources/tutorials/add-secrets-manager.md): store connector credentials in a secret manager.

| [Previous HTTP Helm repository connector settings reference](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-http-helm-repo-connector/http-helm-repo-connector-settings-reference.md) | [Next Add a Nexus connector](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-nexus-connector.md) |

Last updated 5 days ago

Was this helpful?
```
connector:
 name: your-oci-helm-connector        # Display name for the connector in Harness
 identifier: yourocihelmconnector      # Unique ID used in pipelines and API references
 description: ""           # Optional: brief description of this connector
 accountIdentifier: youraccountidentifier # Your Harness account ID
 orgIdentifier: default       # Org where this connector is created; use "default" for the default org
 projectIdentifier: yourprojectidentifier # Project where this connector is created
 type: OciHelmRepo
 spec:
  helmRepoUrl: yourhelmrepourl   # URL of the OCI registry; supports oci://, plain hostname, and port formats (e.g. oci://public.ecr.aws or public.ecr.aws:443)
  auth:
   type: Anonymous         # Authentication method: Anonymous or UsernamePassword
  delegateSelectors:
   - your-helm-delegate     # Tag of the delegate that runs operations for this connector
  ignoreTestConnection: false    # Set to true to skip the connection test and save the connector anyway
```
```bash
aws ecr get-login-password --region <region>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You connect Harness to an OCI-compliant registry using a Harness OCI Helm Registry connector. This connector allows you to pull Helm charts stored as [OCI artifacts](https://helm.sh/docs/topics/registries/) in registries such as ACR, GCR, or ECR, for use as manifests in Harness pipelines.

This topic shows you how to add an OCI Helm Registry connector to Harness.

**Helm charts use the Manifests section**

Since Harness lets you use the `<+artifact.image>` expression in your Helm Chart Values YAML files, Helm charts are added to a service's **Manifests** section, not its **Artifacts** section. If you use that expression, Harness pulls the image you add to the service's **Artifacts** section. Go to [Deploy Helm Charts](../../../../docs/continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/helm/deploy-helm-charts.md) to configure the `<+artifact.image>` expression.