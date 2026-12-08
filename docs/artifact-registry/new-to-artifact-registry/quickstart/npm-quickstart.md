---
title: "npm-quickstart"
path: /artifact-registry/new-to-artifact-registry/quickstart/npm-quickstart.md
depth: 3
in_degree: 0
out_degree: 4
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)

You should see the artifact appear in your registry as well as the **Artifacts** tab in the left navigation panel, and you can stream your artifact usage further with the following options:
- [Integrate with your CD pipelines](../../../artifact-registry/use-artifact-registry/platform-integrations/cd-ar-integrations.md)
- [Learn about security integrations](../../../artifact-registry/use-artifact-registry/platform-integrations/security-integrations/ssd-ar-integrations.md)
- [Automate actions with Webhooks](../../../artifact-registry/use-artifact-registry/manage-registries/ar-webhooks.md)

Last updated 1 month ago

Was this helpful?
```
i. Enter a **Name** for the secret, or keep the generated name.

ii. Add your secret value in **Enter the secret text**. Do not include the `Bearer` prefix.

iii. Under **Advanced**, confirm that **Secret Manager** is set to **Harness**. Upstream authentication secrets must use Harness Secret Manager.

iv. Optionally expand **Metadata** to add a **Description** and **Tags**.

v. Click **Save** to create the secret.
```
```html
registry=https://pkg.harness.io/pkg/<account-id>/npm-registry/npm/
//pkg.harness.io/pkg/<account-id>/npm-registry/npm/:_authToken=<TOKEN>
```
```
npm run build
npm publish
```
```
npm install <ARTIFACT_NAME>@<VERSION>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### PrerequisitesDirect link to heading(prerequisites)

To set up a NPM registry, you need the following:
- Ensure you have the **NPM CLI** \(`npm`\) installed on your local machine.
- Access to a Harness account with appropriate permissions to create registries and connectors.
* * *

### Create an npm Artifact RegistryDirect link to heading(create-an-npm-artifact-registry)

Create NPM Artifact Registry in Harness

To create an npm Artifact Registry, perform the following steps:
1. Navigate to the Artifact Registry module in your Harness project.
2. Click on **New Artifact Registry**.
3. In the Registry Type dropdown, select **NPM Registry**.
4. Provide a **Registry Name**.

**REGISTRY NAME CRITERIA**

Your registry name must start with a letter and can include `lowercase alphanumerics`, `_`, `.` and `-`.
1. Optionally, add a Description and Labels for better organization.
2. Choose visibility between **Public** and **Private**.
3. Click **Create Registry** to finalize.

**PRIVATE REGISTRY**

This registry will serve as your private NPM registry within Harness.
* * *

### Configure an upstream proxy \(optional\)Direct link to heading(configure-an-upstream-proxy-optional)

An upstream proxy allows your registry to fetch NPM packages from external sources if they are not available locally.

#### Create an upstream proxyDirect link to heading(create-an-upstream-proxy)

Create NPM Upstream Proxy in Harness

#### Configure the upstream proxy in your registryDirect link to heading(configure-the-upstream-proxy-in-your-registry)

Configure NPM Upstream Proxy in Harness

#### Create an upstream proxyDirect link to heading(create-an-upstream-proxy-1)

To create an upstream proxy, perform the following steps:
1. In the Artifact Registry module, click the dropdown next to **New Artifact Registry**, then select **Upstream Proxy**.
2. Select **NPM** as the proxy type.
3. Specify the **Upstream Proxy Key**.
4. Optionally, add a **Description** and **Labels**.
5. Select your **Source**:
  - npmjs
  - Custom
6. If you select Custom, enter your **Remote Registry URL**.
7. Select your **Authentication** method \(`Anonymous` by default for the public npm registry\):
  - **Anonymous:** Public npm, with no credentials required.
  - **Username and Password:** A private registry that uses basic credentials.
  - **Bearer token:** A private npm registry that authenticates with a token. After you select **Bearer token**, click **Create or Select**. The **Select a secret** panel opens.
To create a new secret, select **New**, and then perform the following steps:
To use an existing secret, select **Existing**, then select the secret from the list.
8. Click **Create Upstream Proxy** to establish the connection.

**Harness Secret Manager required**

Store your upstream registry authentication details in [Harness Secret Manager](../../../harness-platform/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md).

Harness Artifact Registry does not support external secret managers for upstream authentication.

Harness Artifact Registry needs this setup to securely decrypt and validate credentials during authentication.

#### Configure the upstream proxy in your registryDirect link to heading(configure-the-upstream-proxy-in-your-registry-1)

To configure the upstream proxy in your registry, perform the following steps:
1. In the Artifact Registry module, select an existing NPM Artifact Registry.
2. Select the **Configuration** tab.
3. In the **Advanced \(Optional\)** section, click **Configure Upstream**.
4. Select from the list of compatible proxies to add them to your registry.
5. Click **Save** to save the configuration.

**UPSTREAM PROXY CACHING**

If a NPM package is not found in your Harness registry, the upstream proxy fetches it from an external registry like NPM Central, reducing duplication and improving resolution.
* * *

### Publish and install npm packagesDirect link to heading(publish-and-install-npm-packages)

#### Authenticate the CLI with the Harness registryDirect link to heading(authenticate-the-cli-with-the-harness-registry)

To authenticate the CLI, perform the following steps:
1. In your Harness NPM Artifact Registry, click **Setup Client**.
2. Create or update your `~/.npmrc` file with the following content:
1. Click **Generate Identity Token** to generate a new token that serves as the password for uploading and downloading artifacts.

#### Publish a package to the registryDirect link to heading(publish-a-package-to-the-registry)

To publish your NPM package, perform the following steps:
1. Build and publish your package:

#### Install your packageDirect link to heading(install-your-package)

To install your package from the registry, perform the following steps:
1. Install your package using npm:

**USAGE**

These commands upload or retrieve NPM packages between your local project and the Harness registry.