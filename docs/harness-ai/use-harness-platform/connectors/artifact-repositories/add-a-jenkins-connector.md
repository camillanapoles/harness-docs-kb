---
title: "add-a-jenkins-connector"
path: /harness-ai/use-harness-platform/connectors/artifact-repositories/add-a-jenkins-connector.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 1
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to check the before you connect Harness to Jenkins.
- How to to a Harness project so you can run Jenkins jobs from a pipeline.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Jenkins permissions**: The user account for this connection needs **Read** access at the **Overall** level and **Build** access at the **Job** level on the Jenkins server. Go to [Jenkins Matrix-based security](https://wiki.jenkins.io/display/JENKINS/Matrix-based+security) from Jenkins for details on configuring these permissions.
- **Jenkins API token** \(for token-based authentication\): Go to `http://JENKINS_IP_ADDRESS/jobs/me/configure` on your Jenkins server to check or generate your API access token. The Harness Jenkins connector sends this token as part of the HTTP header.
- **Okta or two-factor authentication \(2FA\)**: If you use Okta or 2FA for connections to Jenkins, select **API Token** for **Authentication** when you configure the connector.

**SAML authentication**

Harness supports SAML authentication for Jenkins connections.
* * *

## Add a Jenkins connectorDirect link to heading(add-a-jenkins-connector)

You can add a Jenkins connector at the project, org, or account scope. This procedure covers the project scope, and the process is the same for org and account. You can also add a Jenkins connector directly when you configure the Jenkins step in a pipeline.

Follow the interactive guide below for a step-by-step walkthrough:

Add a Jenkins connector in Harness

Perform the following steps to add a Jenkins connector:
1. Open your Harness project.
2. In **Project Settings**, select **Connectors**.
3. Click **New Connector**, then click **Jenkins**.

### OverviewDirect link to heading(overview)

Name the connector.
1. In **Name**, enter a name for the connector. Optionally, add a description and tags. Click **Continue**.

### DetailsDirect link to heading(details)

Configure the connection details for the Jenkins server.
1. Enter the URL of the Jenkins master or controller:
  - If you use the Jenkins SaaS \(cloud\) edition, find the URL in your browser's address bar.
  - If you use the standalone edition of Jenkins, navigate to **System** in **Manage Jenkins**, and find the URL under **Jenkins Location**.
![][img-1]
Jenkins Location field in Manage Jenkins showing the Jenkins server URL
2. In **Authentication**, select one of the following options to authenticate with the Jenkins server:
  - **Username** and **Password/API Token**: Enter the username for the account. Select or create a Harness Encrypted Text secret using your Jenkins API token or password. Go to to generate or check this token.
  - **Bearer Token \(HTTP Header\)**: Select or create a Harness Encrypted Text secret using the OpenShift OAuth access token. This option applies only to Jenkins servers hosted or embedded in an OpenShift cluster that use this authentication method. Go to [Authentication](https://docs.openshift.com/container-platform/3.7/architecture/additional_concepts/authentication.md) from OpenShift to configure OAuth authentication for a Jenkins server hosted on OpenShift.
Click **Continue**.

### Delegates setupDirect link to heading(delegates-setup)

Select which delegates can use this connector.
1. In **Delegates Setup**, use any delegate or enter [tags](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) for the specific delegates that you want to allow to connect to this connector. Click **Save and Continue**.

### Connection testDirect link to heading(connection-test)

Verify that Harness can connect using the settings you entered.
1. Click **Finish** after the connection test succeeds. The connector is listed in **Connectors**.

### Sample YAMLDirect link to heading(sample-yaml)

The following example shows a YAML for the Jenkins connector created in this guide.

YAML - Jenkins connector
* * *

## Next stepsDirect link to heading(next-steps)
- [Run Jenkins jobs in CD pipelines](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/builds/run-jenkins-jobs-in-cd-pipelines.md): Configure a Jenkins step to run Jenkins jobs in your pipeline.

| [Previous Overview](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/artifact-repositories-connectors-overview.md) | [Next Add an Artifactory connector](../../../../harness-ai/use-harness-platform/connectors/artifact-repositories/add-an-artifactory-connector.md) |

Last updated 7 days ago

Was this helpful?
```
connector:
 name: your-jenkins-connector    # Display name for the connector in Harness
 identifier: yourjenkinsconnector  # Unique ID used in pipelines and API references
 description: ""           # Optional: brief description of this connector
 accountIdentifier: youraccountidentifier # Your Harness account ID
 orgIdentifier: default       # Org where this connector is created; use "default" for the default org
 projectIdentifier: yourprojecttidentifier # Project where this connector is created
 type: Jenkins
 spec:
  jenkinsUrl: yourjenkinsurl    # Base URL of your Jenkins master or controller
  auth:
   type: UsernamePassword     # Authentication method: UsernamePassword or BearerToken
   spec:
    username: username      # Jenkins username with Read (Overall) and Build (Job) permissions
    passwordRef: password     # Reference to a Harness Encrypted Text secret containing the API token or password
  delegateSelectors:
   - your-helm-delegate      # Tag of the delegate that runs operations for this connector
  ignoreTestConnection: false    # Set to true to skip the connection test and save the connector anyway
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can perform Continuous Integration \(CI\) in Harness using the CI module and [CI pipelines](../../../../continuous-integration/new-to-harness-ci/key-concepts.md). If you use Harness Continuous Delivery \(CD\) but not Harness CI, you can still perform CI using the **Jenkins** step in a CD stage.

You connect Harness to Jenkins using a Harness Jenkins connector. This connector allows you to run Jenkins jobs in [Jenkins steps](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/builds/run-jenkins-jobs-in-cd-pipelines.md).

This topic shows you how to add a Jenkins connector to Harness.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
