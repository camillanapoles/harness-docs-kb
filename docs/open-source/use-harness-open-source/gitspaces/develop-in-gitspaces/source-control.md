---
title: "source-control"
path: /open-source/use-harness-open-source/gitspaces/develop-in-gitspaces/source-control.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
### Using the supported source control management toolsDirect link to heading(using-the-supported-source-control-management-tools)

GitHub CLI comes pre-installed with VS Code IDE, so you just need to login to use.

```bash
git config --global user.email "you@example.com"
git config --global user.name "Your Name"
```
1. [Install](https://gitlab.com/gitlab-org/cli/#installation) the glab CLI.
2. [Authenticate](https://gitlab.com/gitlab-org/cli/-/blob/main/README.md#authentication) the user.
1. Follow the steps described [here](https://support.atlassian.com/bitbucket-cloud/docs/get-started-with-vs-code/) to configure Bitbucket.

### Commit changes to upstreamDirect link to heading(commit-changes-to-upstream)
1. Once you've made a few changes, you can use the **integrated termina**l or the [**source view**](https://code.visualstudio.com/docs/sourcecontrol/overview#_commit) to commit your work. Here are the steps to use the Source Control view for this example.
2. To stage your changes, click **\+** next to the file to stage the changes, or **next** to Changes if you've changed multiple files and you want to **stage** them all.
3. To **commit** your staged changes, type a **commit message** describing the change you've made, then click **Commit**.
4. Now Sync Changes, it will redirect you to login and authorize to your Source Provider. After authorization, your changes will be committed to your fork.
5. And that’s it\! You have successfully used Harness Open Source Gitspaces for development

### How to open a pull requestDirect link to heading(how-to-open-a-pull-request)

Follow the instructions on [pushing and pulling remote changes](https://code.visualstudio.com/docs/sourcecontrol/intro-to-git#_pushing-and-pulling-remote-changes).

| [Previous Develop in a Gitspace](../../../../open-source/use-harness-open-source/gitspaces/develop-in-gitspaces.md) | [Next Dev Container Features](../../../../open-source/use-harness-open-source/gitspaces/develop-in-gitspaces/features.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.