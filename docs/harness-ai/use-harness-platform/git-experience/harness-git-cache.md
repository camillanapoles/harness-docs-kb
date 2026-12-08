---
title: "harness-git-cache"
path: /harness-ai/use-harness-platform/git-experience/harness-git-cache.md
depth: 3
in_degree: 3
out_degree: 4
images_b64: 0
---
## Updates to remote entities at the remote entity repoDirect link to heading(updates-to-remote-entities-at-the-remote-entity-repo)

If autocreation is enabled, new entities will not be created automatically and must be imported manually. Another option would be for customers to recreate the file once the connectivity is fixed. For existing entities, we provide an option to `Reload from Git` where customers can manually reload from the repository once the connectivity is restored. Go to to reload an entity from the UI or through the API.



At a base level, if the entities' `.yaml` files are updated in the remote repository while the connection is broken, the webhook event will never reach Harness, and the cache we maintain will never be updated. Customers should be able to see both the attempt to reach Harness and the failure to reach Harness within the repository logs.

## Updates to remote entities from the Harness UIDirect link to heading(updates-to-remote-entities-from-the-harness-ui)

If the connectivity is broken, customers will not be able to make changes to the entity locally. The create, edit, or delete operation will fail, and the cache will not be updated. The following error message may appear when attempting to update. This is because, as part of storing a remote entity, Harness cannot update the remote entity at the repo, resulting in the failure.



## Harness Executions - no changes or updatesDirect link to heading(harness-executions-no-changes-or-updates)

For existing entities, if the connectivity is broken, the pipeline will continue running and reference the last cache version of the entities during execution. This includes any remote entities that were kept in the remote repo. Harness maintains a cache with an expiration, and as long as the cache hasn't expired, users will see a `Branch Fetch Failed` error, but will still be able to execute the pipeline.



If we don’t have a cache for the pipeline or it has expired, our end users will see a page where the pipeline is not visible, as shown in the screenshot below.



Any updates made during the downtime period will not be reflected in the execution. Basically, the cache has an effective "read only" state

## Cache ExpiryDirect link to heading(cache-expiry)

Please note that while the cache remains effective, the cache's existence and each individual object's existence is reliant on a couple factors

### Overall Cache ExistenceDirect link to heading(overall-cache-existence)

The Harness webhook cache as a whole, will exist so long as the webhook for that particular cache remains unmodified. For example, deleting, modifying, or disabling a webhook will cause the entire cache to be flushed, and therefore, all objects in the cache will disappear. So for example, if a customer deletes a webhook while there is a connectivity error to the host repository, and attempts to re-create the webhook, the existing cache will be deleted and then a new cache will need to be built.

This will mean that no executions can occur again until the cache is re-established

### Individual Objects ExistenceDirect link to heading(individual-objects-existence)

As stated, each . As a result, each object has their own timer for when the object will expire and need to be re-cached/re-fetched from the source repository. This timer is reset every time the objected is re-cached either because of its expiry, or because of changes that have happened to the object.

If during the connectivity issues with the code repository a particular object in Harness requires a re-cache and is unable to, the object will be show up as being inaccessible or missing.

In summary:
- Each entity has a cache expiry of 30 days for the last event for the file.
- This cache date would be different for each cached item \(e.g., the pipeline itself, could have a different cache expiry date from each individual template used in the pipeline\)
- If at the time of a cache refresh, Harness is unable to refresh the object, the cached item will have expired and appear to "not exist" in Harness. Once connectivity is re-established, customers can either manually force a re-sync, or the webhook cache will be rebuilt/recovered as a part of Harness' scheduled tasks

### Refresh the cache from GitDirect link to heading(refresh-the-cache-from-git)

The Git cache is used only to render remote entities faster in the Harness UI. When the source in Git changes, refresh the cache to pull the latest version. You can refresh the cache from the UI, or through the API.

Cache refresh is supported for the following **remote** entities:
- Pipelines
- Input sets
- Templates

Refresh applies to remote entities only. Inline entities are not stored in Git and do not use the Git cache.

#### Reload from GitDirect link to heading(reload-from-git)

Use the **Reload from Git** option to refresh the cache and reload a remote entity from Git in the UI.
1. Open the remote pipeline, input set, or template in its studio.
2. Select the more options menu \(**⋮**\) in the top-right corner.
3. Select **Reload from Git**.

Harness fetches the latest version from the entity's Git branch, updates the cache, and re-renders the entity. The caches of all referenced entities are also reloaded from Git.



Click to view full size image

#### Refresh the cache using the APIDirect link to heading(refresh-the-cache-using-the-api)

This feature is behind the feature flag `PIPE_GITX_FORCE_REFRESH`, which is disabled by default. Contact [Harness Support](mailto:support@harness.io) to enable it for your account.

Each entity has a `refresh-and-get` endpoint that clears the cached copy of the entity, fetches the current version from the branch you specify, updates the cache, and returns the refreshed entity in a single call. This is the API equivalent of **Reload from Git**. These endpoints are available for remote pipelines, input sets, and templates.

Note the following when you call these endpoints:
- The `branch` query parameter is required. Harness refreshes the cache for the branch you specify and returns the entity from that branch.
- You need the same view permission that the UI requires: **View** on pipelines for pipelines and input sets, and **View** on templates for templates.

Go to the [Harness API reference](https://apidocs.harness.io/) to review the request and response schema for each `refresh-and-get` endpoint.

### Commit cached changesDirect link to heading(commit-cached-changes)

When you commit changes to an entity that has been cached, Harness displays a warning if the cached version of the entity differs from that in Git. To view the differences, select **See What Changed**.



You can do one of the following when there are differences:
- **Cancel**: Retain changes made to the UI. There are no commits pushed to Git.
- **Save**: Resolve the conflicts and commit your changes in the UI to Git.



### Change a Git repo nameDirect link to heading(change-a-git-repo-name)

Go to [Repo renaming and Git Experience caching](../../../harness-ai/use-harness-platform/git-experience/harness-git-cache-rename.md) to understand the process a team should follow when renaming a Git repo.

### Next stepsDirect link to heading(next-steps)
- : Reload a remote entity from the UI or through the API.
- [Set up bidirectional sync for Git Experience](../../../harness-ai/use-harness-platform/git-experience/gitexp-bidir-sync-setup.md): Keep Harness and Git in sync automatically through webhooks.
- [Repo renaming and Git Experience caching](../../../harness-ai/use-harness-platform/git-experience/harness-git-cache-rename.md): Handle the cache correctly when you rename a Git repo.

| [Previous Repo Renaming and Git Experience Caching](../../../harness-ai/use-harness-platform/git-experience/harness-git-cache-rename.md) | [Next Monitor Git Experience](../../../harness-ai/use-harness-platform/git-experience/monitor-git-experience.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Entity caching reduces delays in loading your remote entities on the Harness UI. The Harness UI maintains a local cache to reduce delays in loading your remote entities. Caching is especially useful when there are multiple levels of nesting, such as those involving pipeline templates, stage templates, and step templates. Loading such nested entities can be time-consuming involving numerous network calls, thereby reducing the performance.

Harness caches the following remote entities:
- Remote pipelines
- Remote input sets
- Remote templates

Caching applies only to remote entities stored in a third-party Git provider, such as GitHub or Bitbucket, with a webhook configured. Entities stored in a Harness Code Repository do not use this cache, and the Harness UI does not display a cache tick for them.

The Git cache is only used to render entities faster in the Harness UI, not to improve pipeline execution. When executing a pipeline, Harness always fetches entities from Git to avoid using the stale data.

You can reload the entities from Git and update the cache at any time.

### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)
- How Harness for remote entities.
- How the cache is .
- How Harness shown in the branch selector.
- The and how cache status is shown in the UI.
- How to , from the UI or through the API.
- What happens to the cache when you .

### Set up cachingDirect link to heading(set-up-caching)

Caching occurs with Git entities \(GitHub, Bitbucket, and others\) where a webhook has been established. For example, set up a webhook as a part of or a webhook as a part of .

Caching occurs for each webhook created on a **per repo** basis. Every repo that is storing entities needs its own webhook in order to establish caching.

### Caching entities saved on multiple branchesDirect link to heading(caching-entities-saved-on-multiple-branches)

To ensure isolation between caches for different entities for different branches, the cache for each entity is maintained separately for each branch. For example, if you have a stage template saved in separate branches in Git, Harness maintains a separate cache corresponding to each branch for the stage template. When this stage template is encountered during your entity fetch, the cache corresponding to a unique key is requested from the server. The server then looks for a cache with this key and returns the cache \(if available\).

### Branch list cachingDirect link to heading(branch-list-caching)

This feature is behind the feature flag `PIPE_GITX_BRANCH_CACHE`. Any action that lists branches, such as creating a remote entity, selecting a branch in a CI flow, or calling the list branches API directly, queries your Git provider to retrieve the repository's branches. Accounts that perform these actions frequently can generate a high volume of API requests, potentially approaching the Git provider's rate limits.

With branch list caching enabled, Harness caches the list of branches returned for a repository and serves repeat requests from the cache instead of calling your Git provider each time. This reduces the number of Git provider API calls made when branches are listed.

If a branch does not appear in the **Git Branch** list, type the branch name in the field to search for it.

Go to [Monitor Git provider rate limits](../../../harness-ai/use-harness-platform/git-experience/monitor-git-experience/monitor-git-provider-rate-limits.md) to track your Git provider API usage.

### Entity cache life cycleDirect link to heading(entity-cache-life-cycle)

Harness UI uses the following cache life cycle to render a remote entity:
1. The first time you load a remote entity to the Harness UI, the Harness UI fetches the entity from Git, renders it in the UI, and then updates the cache. Subsequently, the Harness UI loads the entity from the cache.
2. Harness displays a green tick if an entity's cache has been updated in the last two hours.

Harness displays an orange tick against any entity whose cache was last updated more than two hours ago.

You can refresh the cache and reload the entity from Git at any time. Go to to reload from the UI or through the API.

**WHAT THE TICK MEASURES**

When a webhook is configured for the entity's repo, the entity never shows the orange tick. It shows a green tick as long as its cache is populated. If Harness does not fetch the entity from Git for more than 30 days, it clears the cache. The next time you open the entity, Harness fetches it from Git, updates the cache, and shows a green tick again, regardless of how old the entity's Git content is.

The orange tick applies to entities whose repos have no active webhook, and the cache is refreshed only when someone opens the entity or calls the API. If more than two hours have passed since the last refresh, the tick turns orange.

The cache status you see in the UI is only indicative of the cache status of the entity being fetched. Entities referenced within the fetched entity may have different cache statuses. For example, the cache status in the pipeline studio corresponds to the cache status of the pipeline. It is possible for referenced remote templates within this pipeline to have a different cache status. If you refresh the cache, the caches of all the referenced entities are also retrieved and reloaded from Git.
1. Harness clears the cache for any entity that has not been fetched from Git in the previous 30 days. Any subsequent access \(whether through the API or UI\) fetches the entity from Git, updates the cache, and returns the response.
2. If the UI utilizes caching, the backend uses cached data and never pulls the latest from Git by default.
3. When the cache is unavailable, Harness fetches the latest data from Git, updates the cache, and returns the response.
For example, if you open a remote pipeline whose cache has expired, the backend updates its cache based on the latest Git version.

Customers may be naturally curious about what might happen in the event of a potential network outage between Harness and the entity repository provider. In this case, several scenarios need to be considered. In general, while the connectivity is broken, Harness will utilize the "locked" cached version of the entity.