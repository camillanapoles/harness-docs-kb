---
title: "gitexp-bidir-sync-setup"
path: /harness-ai/use-harness-platform/git-experience/gitexp-bidir-sync-setup.md
depth: 3
in_degree: 12
out_degree: 7
images_b64: 0
---
### Important notesDirect link to heading(important-notes)
- If users make changes on the Harness and Git side at the same time, precedence is given on a first come, first served basis.
- If you make an invalid YAML change to the YAML in the Git repo file an **Invalid YAML Detected** error appears in the Harness UI. You can fix the invalid YAML in Harness or in the Git repo.
- If your Git repo server is on-premise, it must have connectivity to Harness SaaS.
- Currently, only `.yaml` and `.yml` files are supported for bi-directional sync.
- When configuring a webhook, you need to be the owner of the relevant git repository.
- Bidirectional sync is not supported for Harness Code.
- If a change is made to a Git-backed entity directly in the Git repository with bidirectional sync enabled, it will bypass `On Save` OPA policies. To ensure these entities comply with your OPA policies, define your policies as `On Run` for these entities.

### Bi-directional SyncDirect link to heading(bi-directional-sync)

GitX supports **bi-directional sync** by capturing changes committed directly to Git using webhook events. With bi-directional sync enabled, Harness treats its own cached copy of Git data as the source of truth, and uses this cached data for all operations, including pipeline execution.

This ensures fast, consistent execution of remote pipelines based on the latest committed changes received through webhooks.

### Webhook RegistrationDirect link to heading(webhook-registration)

Harness attempts to register webhooks automatically for GitX resources using the **Git connector** associated with the entity \(e.g., pipeline, input set\). This removes the need for most manual setup and helps prevent outdated pipeline configurations.

Automatic webhook registration follows these principles:
- Webhooks are registered using the **same connector** that was used to create the entity.
- Registration is performed on a **best-effort basis**:
 - If the connector has sufficient permissions \(e.g., `admin:repo_hook` for GitHub\), the webhook is created.
 - If not, the operation is skipped, and users can manually register the webhook.
- Harness does **not create duplicate webhooks**:
 - A webhook is only registered if one does not already exist for the given entity.
- Webhooks are registered at the **nearest matching scope**:
 - For example, if an entity is created at the **org level**, the webhook is registered at the **org level**.

#### Disable Automatic Webhook RegistrationDirect link to heading(disable-automatic-webhook-registration)

By default, Harness attempts to register webhooks automatically for GitX entities using the associated Git connector. If your organization prefers to manage webhook registration externally, you can now disable webhook creation entirely from the Harness platform.

**Skip Git Webhook Registration Setting**

To disable automatic webhook registration:
1. Go to **Account Settings** → **Git Experience Settings**.
2. Enable the **Skip Git Webhook Registration** checkbox.
3. Save your changes.

When this setting is enabled:
- Harness will not attempt to create or validate webhooks in your Git provider.
- You are responsible for manually creating webhooks in your Git system.

This is useful for organizations that do not allow outbound connections or webhook creation from Harness.

Here is an example of the message displayed during Git Webhook creation when this setting is enabled.



Manual Webhook Registration

### Manual Webhook Setup for Bi-directional SyncDirect link to heading(manual-webhook-setup-for-bi-directional-sync)

There are three ways to manually set up a webhook when automatic registration is not preferred or not possible.

#### Setup Webhook via Banner PromptDirect link to heading(setup-webhook-via-banner-prompt)

When an entity is not set up for bidirectional sync \(that is, no webhook is registered for the corresponding Git repo or file path\), Harness displays a **banner** to simplify webhook registration.

To register a webhook:
1. Click **Setup Webhook** on the banner.
2. Harness automatically registers the webhook using the same Git connector that was used when the entity was created.
3. Upon success, a confirmation message appears.



**LARGE COMMIT HANDLING FOR GITHUB REPOSITORIES**

GitHub's API returns at most 300 modified files in a webhook event. For commits that modify fewer than 300 files, Harness uses GitHub's API response to determine which files changed and updates the GitEx cache accordingly.

For commits that modify **300 or more files**, Harness automatically switches to extracting file paths directly from the webhook payload instead of relying on GitHub's API. This ensures that all modified files are detected and synced, regardless of commit size.

**How it works:**

This behavior is controlled by the feature flag `PIPE_GITX_DISABLE_WEBHOOK_PAYLOAD_PROCESSING`. By default, webhook payload processing is **enabled** for large commits. If you need to disable it \(reverting to the previous behavior that only processes up to 300 files\), contact [Harness Support](mailto:support@harness.io) to enable this feature flag.

**Recommendations:**
- **Entity creation limit:** When processing large commits, a maximum of **500 entities** can be created from a single webhook event. If a commit modifies more than 500 entity files, only the first 500 are processed. The remaining files are listed in a warning message. Break large commits into smaller batches for best results. Go to to review the limit details.
- **Rate limits:** Large commits increase the likelihood of hitting GitHub API rate limits. Consider using a [GitHub App connector](../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-github-connector/git-hub-app-support.md) for higher rate limits \(15,000 requests/hour vs. 5,000 for PATs\). Go to [Git rate limit best practices](../../../harness-ai/use-harness-platform/git-experience/git-ratelimit-bestpractice.md) to avoid rate limiting.

Commit size

Processing method

Fewer than 300 files

Standard GitHub API response

300 or more files

Direct webhook payload extraction

**NOTE**

To successfully register a webhook, ensure that the Harness Git connector you use has the necessary credentials. For example, when using GitHub, the GitHub user account must be a repo admin, and the Personal Access Token must include all repo, user, and `admin:repo_hook` scopes.

It is important to note that if you use a banner to set up the webhook, it will use the same connector that was used during the entity creation to create the webhook. Therefore, ensure that the connector has adequate permissions.



To view registered webhooks:
**Project Settings** → **Project-level Resources** → **Webhooks**



You can also explore [Monitor Git Experience](../../../harness-ai/use-harness-platform/git-experience/monitor-git-experience.md) to track webhook events.

#### Setup via Webhooks PageDirect link to heading(setup-via-webhooks-page)

If you want full control over webhook setup or if banner setup was skipped:

**Choose the Scope**
- **Account Level:**
`Account Settings → Account-level Resources → Webhooks → New Webhook`
- **Organization Level:**
`Organization Resources → Organization-level Resources → Webhooks → New Webhook`
- **Project Level:**
`Project Settings → Project-level Resources → Webhooks → New Webhook`

**Webhook Configuration Steps**
1. In **Git Connector**, select or create a [Git Connector](../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-github-connector/git-hub-connector-settings-reference.md).
2. In **Repository**, select the Git repo where your Harness entities are stored.
3. In **Folder Path**, specify the directory \(e.g., `.harness/`\). This is optional.

Folder Path Example

Harness tracks the `.harness` folder by default in all webhooks.
1. Click **Add** to register the webhook.

Once synced, Git events appear in the **Events** tab under **Webhooks**, including event IDs for troubleshooting.

#### Sync a Harness entityDirect link to heading(sync-a-harness-entity)

For this example, we'll create a new remote pipeline, sync it with the repo, make a change on the Git side, and then see the change on the Harness side.
1. In Harness, in **Pipelines**, select **Create a Pipeline**.
2. In **How do you want to setup your pipeline?**, select **Remote**.
3. Specify the **Git Connector**, **Repository**, and **Git branch** for storing and syncing the pipeline.
4. In **YAML Path**, you can enter the path to a repo folder where, if needed.
5. Select **Start**. The pipeline is created.
6. Add a CD or Custom stage to the pipeline and save it.
7. In your repo, confirm that the YAML file for the pipeline exists.
8. In your repo, open the YAML file for the pipeline and commit a change. For example, change the name of a stage.
9. Back in Harness, review the pipeline to see the changes.

**Metadata changes in Git are not synced to Harness**

Changes to an entity's metadata in Git are not reflected in its metadata in Harness, irrespective of whether bidirectional sync is enabled or disabled.

A successful sync updates the entity's YAML in Harness but does not update its metadata fields, such as name, description, tags, and other metadata.

For example, if you rename a pipeline in Git, the updated name is reflected in the pipeline's YAML. **The entity details page displays the updated values from the YAML, whereas the listing page, which is served from metadata, continues to display the values stored in the Harness database.**

To update metadata in Harness, edit the entity directly using the Harness UI or API.

### TroubleshootingDirect link to heading(troubleshooting)

Harness provides the following troubleshooting features to help you diagnose sync errors:
- **Webhooks** page: In **Account Settings**, **Account Resources**, **Webhooks**, you can select the webhook for your Harness entity sync and view each event on the **Events** tab. For each event, you can select **Payload Details** to see the payload.
- **View Webhook Events**: in the Git information on your Harness entity, you can select **View Webhook Events** and see each event and payload for that entity.

picture 2
- You can view the [audit trail](../../../harness-ai/use-harness-platform/governance/audit-trail/audit-trail.md) for webhooks that were created, deleted, or when webhook was enabled or disabled.



| [Previous Harness Git Experience Quickstart](../../../harness-ai/use-harness-platform/git-experience/configure-git-experience-for-harness-entities.md) | [Next Store monitored services in Git](../../../harness-ai/use-harness-platform/git-experience/gitx-monitored-services.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

By default, Harness Git Experience syncs unidirectionally, from Harness to your Git repos. You can also have Harness Git Experience sync bidirectionally between Harness and your Git repo.

With bidirectional sync for Git Experience, changes made on either the Git repo or Harness are synced automatically.

This topic explains how to set up and use bidirectional sync.

#### Supported EntitiesDirect link to heading(supported-entities)

**Generally Available**
- Pipelines
- Templates
- Input Sets
- Services
- Environments
- Infrastructure