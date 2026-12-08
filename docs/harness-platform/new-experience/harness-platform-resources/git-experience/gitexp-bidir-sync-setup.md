---
title: "gitexp-bidir-sync-setup"
path: /harness-platform/new-experience/harness-platform-resources/git-experience/gitexp-bidir-sync-setup.md
depth: 4
in_degree: 6
out_degree: 6
images_b64: 0
---
## Important notesDirect link to heading(important-notes)

Review the following before you set up bidirectional sync:
- If changes are made on the Harness side and the Git side at the same time, precedence is given on a first come, first served basis.
- If you make an invalid YAML change to the YAML in the Git repo file an **Invalid YAML Detected** error appears in the Harness UI. You can fix the invalid YAML in Harness or in the Git repo.
- If your Git repo server is on-premise, it must have connectivity to Harness SaaS.
- Bidirectional sync supports only `.yaml` and `.yml` files.
- When configuring a webhook, you need to be the owner of the relevant git repository.
- Bidirectional sync is not supported for Harness Code.
- If a change is made to a Git-backed entity directly in the Git repository with bidirectional sync enabled, it will bypass `On Save` OPA policies. To ensure these entities comply with your OPA policies, define your policies as `On Run` for these entities.

## Bi-directional syncDirect link to heading(bi-directional-sync)

GitX supports **bi-directional sync** by capturing changes committed directly to Git using webhook events. With bi-directional sync enabled, Harness treats its own cached copy of Git data as the source of truth, and uses this cached data for all operations, including pipeline execution.

This ensures fast, consistent execution of remote pipelines based on the latest committed changes received through webhooks.

## Webhook registrationDirect link to heading(webhook-registration)

Harness attempts to register webhooks automatically for GitX resources using the **Git connector** associated with the entity, such as a pipeline. This removes the need for most manual setup and helps prevent outdated pipeline configurations.

Automatic webhook registration follows these principles:
- Webhooks are registered using the **same connector** that was used to create the entity.
- Registration is performed on a **best-effort basis**:
 - If the connector has sufficient permissions \(for example, `admin:repo_hook` for GitHub\), the webhook is created.
 - If not, the operation is skipped, and you can register the webhook manually.
- Harness does **not create duplicate webhooks**:
 - A webhook is only registered if one does not already exist for the given entity.
- Webhooks are registered at the **nearest matching scope**:
 - For example, if an entity is created at the **org level**, the webhook is registered at the **org level**.

## Manual webhook setup for bi-directional syncDirect link to heading(manual-webhook-setup-for-bi-directional-sync)

There are three ways to manually set up a webhook when automatic registration is not preferred or not possible.

### Setup webhook via banner promptDirect link to heading(setup-webhook-via-banner-prompt)

When an entity is not set up for bidirectional sync \(that is, no webhook is registered for the corresponding Git repo or file path\), Harness displays a **banner** to simplify webhook registration.

To register a webhook:
1. Click **Setup Webhook** on the banner.
2. Harness automatically registers the webhook using the same Git connector that was used when the entity was created.
3. Upon success, a confirmation message appears.

**LARGE COMMIT HANDLING FOR GITHUB REPOSITORIES**

GitHub's API returns at most 300 modified files in a webhook event. For commits that modify fewer than 300 files, Harness uses GitHub's API response to determine which files changed and updates the GitEx cache accordingly.

For commits that modify **300 or more files**, Harness automatically switches to extracting file paths directly from the webhook payload instead of relying on GitHub's API. This ensures that all modified files are detected and synced, regardless of commit size.

**How it works**:

This behavior is controlled by the feature flag `PIPE_GITX_DISABLE_WEBHOOK_PAYLOAD_PROCESSING`. By default, webhook payload processing is **enabled** for large commits. If you need to disable it \(reverting to the previous behavior that only processes up to 300 files\), contact [Harness Support](mailto:support@harness.io) to enable this feature flag.

**Recommendations**:
- **Entity creation limit**: When processing large commits, a maximum of **500 entities** can be created from a single webhook event. If a commit modifies more than 500 entity files, only the first 500 are processed. The remaining files are listed in a warning message. Break large commits into smaller batches for best results.
- **Rate limits**: Large commits increase the likelihood of hitting GitHub API rate limits. Consider using a for higher rate limits \(15,000 requests/hour vs. 5,000 for PATs\). Go to [Git rate limit best practices](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-ratelimit-bestpractice.md) for more guidance.

Commit size

Processing method

Fewer than 300 files

Standard GitHub API response

300 or more files

Direct webhook payload extraction

**NOTE**

To successfully register a webhook, confirm that the Harness Git connector you use has the necessary credentials. For example, when using GitHub, the GitHub user account must be a repo admin, and the Personal Access Token must include all repo, user, and `admin:repo_hook` scopes.

If you use the banner to set up the webhook, Harness uses the connector that you used when you created the entity. Therefore, confirm that this connector has adequate permissions.

To view registered webhooks, go to **Project settings** -> **Webhooks**. The **Webhooks** tab lists the registered webhooks, and the **Events** tab lists the events that Harness received.

Go to [Git sync health page](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-sync-health-page.md) to track webhook events.

### Setup via webhooks pageDirect link to heading(setup-via-webhooks-page)

If you want full control over webhook setup or if banner setup was skipped, create the webhook on the **Webhooks** page:
1. In your project, go to **Project settings** -> **Webhooks**.
2. On the **Webhooks** tab, select **Create webhook**. The **Create webhook** panel opens.
3. In **Name**, enter a name for the webhook.
4. In **Webhook Type**, select **Git**.
5. In **Git connector**, select or create a [Git connector](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-github-connector.md).
6. In **Repository**, select the Git repository where your Harness entities are stored.
7. In **Tracked Folders**, select **Add** and enter each folder that Harness tracks, such as `.harness/`. This is optional.
8. Select **Create** to register the webhook.

Harness tracks the root folder `.harness/` by default for all webhooks. If you leave **Tracked Folders** empty, Harness tracks all folders in the repository.

Once synced, Git events appear in the **Events** tab under **Webhooks**, including event IDs for troubleshooting.

### Sync a Harness entityDirect link to heading(sync-a-harness-entity)

In this example, you create a new remote pipeline, sync it with the repo, make a change on the Git side, and then see the change on the Harness side.
1. In Harness, go to **Deployments** -> **Pipelines**, then create a pipeline.
2. Enter a **Name** for the pipeline.
3. In **Storage**, select your Git provider, then select the connector, repository, and branch for storing and syncing the pipeline.
4. In **YAML Path**, enter the path to the pipeline file in the repository. This is optional.
5. Select **Start**. The pipeline is created.
6. Add a stage to the pipeline and save it.
7. In your repo, confirm that the YAML file for the pipeline exists.
8. In your repo, open the YAML file for the pipeline and commit a change. For example, add a `description`.
9. Back in Harness, review the pipeline to see the changes.

## TroubleshootingDirect link to heading(troubleshooting)

Harness provides the following troubleshooting features to help you diagnose sync errors:
- **Webhooks** page: In **Project settings**, **Webhooks**, you can select the webhook for your Harness entity sync and view each event on the **Events** tab. For each event, you can select **Payload Details** to see the payload.
- **View Webhook Events**: in the Git information on your Harness entity, you can select **View Webhook Events** and see each event and payload for that entity.
- You can view the [audit trail](../../../../harness-platform/new-experience/harness-platform-resources/governance/audit-trail/audit-trail.md) for webhooks that were created, deleted, or when webhook was enabled or disabled.

| [Previous Harness Git Experience Quickstart](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/configure-git-experience-for-harness-entities.md) | [Next Manage services using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-services-using-git-experience.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

By default, Harness Git Experience syncs unidirectionally, from Harness to your Git repos. You can also have Harness Git Experience sync bidirectionally between Harness and your Git repo.

With bidirectional sync for Git Experience, changes made on either the Git repo or Harness are synced automatically.

This topic explains how to set up and use bidirectional sync.