---
title: "git-ratelimit-bestpractice"
path: /harness-ai/use-harness-platform/git-experience/git-ratelimit-bestpractice.md
depth: 3
in_degree: 4
out_degree: 4
images_b64: 0
---
### Use GitHub App instead of GitHub Personal Access TokensDirect link to heading(use-github-app-instead-of-github-personal-access-tokens)

GitHub Personal Access Tokens \(PAT\) is a simple method for authenticated connectivity to your GitHub Environment. Unfortunately, these [Tokens only allow up to 5000 requests per hour](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api#primary-rate-limit-for-authenticated-users).

Harness, though, also supports connectivity via [GitHub App connectivity](../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-github-connector/git-hub-app-support.md). This utilizes GitHub App connections, which [increases the number of requests from 5000 per hour to 15000 per hour](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api?apiVersion=2022-11-28#primary-rate-limit-for-github-app-installations), thereby reducing the chance of hitting the upper limit on API requests to GitHub

### Utilize GitHub Webhook connection for bi-directional syncDirect link to heading(utilize-github-webhook-connection-for-bi-directional-sync)

When customers set up any entities, including pipelines and configurations, to be synchronized with GitHub, they can create a one-way or bi-directional sync. Customers setting up a one-way sync from Harness to GitHub will only call GitHub APIs to push changes to GitHub.

Harness has also refined the process around bi-directional sync to allow the use of Webhooks. By utilizing and setting up [bidirectional syncs with a Webhook](../../../harness-ai/use-harness-platform/git-experience/gitexp-bidir-sync-setup.md), customers can basically eliminate the need for the Harness environment to "check" the state of the repo's files. Instead, when a PR is pushed, this will trigger the webhook to check the PR for the changes and apply them to the Harness environment.

| [Previous Monitor Git Provider Rate Limits](../../../harness-ai/use-harness-platform/git-experience/monitor-git-experience/monitor-git-provider-rate-limits.md) | [Next Import a pipeline from Git](../../../harness-ai/use-harness-platform/git-experience/import-a-pipeline.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Git Experience provides many powerful capabilities, such as integrating Harness with your Git version control and providing an **as-a-code** experience with Harness. However, users must always be mindful of the possibility of hitting [GitHub Rate Limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api).

Harness has lowered the possibility of encountering Rate Limits with some options.