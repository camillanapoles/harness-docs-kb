---
title: "signed-commits-harness"
path: /harness-ai/use-harness-platform/git-experience/signed-commits-harness.md
depth: 3
in_degree: 3
out_degree: 4
images_b64: 0
---
## Enable Signed Commits for your AccountDirect link to heading(enable-signed-commits-for-your-account)

To enable signed commits in Git Experience, follow these steps:
- Go to **Account Settings** --> **Default Settings** --> **Git Experience**
- Check **Enable Signed Commit for GitHub** option.
- Click on Save.



Once you have enabled signed commits for your account, you can start committing pipeline changes to your GitHub repo with signed commits.

This setting also applies to the GitOps Update Release Repo step when it uses a GitHub App connector. Go to the Update Release Repo step in [GitOps PR pipelines](../../../continuous-delivery/use-gitops/pr-pipelines/pr-pipelines-basics.md) for details.

## Utilize Signed CommitsDirect link to heading(utilize-signed-commits)

In the Pipeline Studio, when you make a change in your pipeline and click **Save**, the changes are committed to your GitHub repo with a signed commit.



The signed commit will be visible in your GitHub Repo with a **Verified** tag as opposed to a commit which is not signed.



| [Previous Git Experience settings](../../../harness-ai/use-harness-platform/git-experience/git-settings.md) | [Next Autocreation of Entities in Harness](../../../harness-ai/use-harness-platform/git-experience/autocreation-of-entities.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Git Experience supports signed commits when committing changes to your GitHub repo using Harness. Signed commits add a layer of trust and security to your commits. They prove that a commit was genuinely created via Harness, and that the code changes have not been tampered with since.



**NOTE**

In order to utilize signed commits, you need to have a GitHub App based connector configured in your Harness account. If you do not have a GitHub App based GitHub connector configured, you can follow the steps to understand how to [Use a GitHub App in a GitHub connector](../../../harness-ai/use-harness-platform/connectors/code-repositories/add-a-github-connector/git-hub-app-support.md).