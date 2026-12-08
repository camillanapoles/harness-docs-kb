---
title: "quick-start"
path: /open-source/new-to-harness-open-source/quick-start.md
depth: 2
in_degree: 4
out_degree: 7
images_b64: 0
---
### Install Harness Open SourceDirect link to heading(install-harness-open-source)

Use the following Docker command to install Harness Open Source locally.

```bash
docker run -d \

 -p 3000:3000 -p 3022:3022 \

 -v /var/run/docker.sock:/var/run/docker.sock \

 -v /tmp/harness:/data \

 --name opensource \

 --restart always \

 harness/harness
```
1. When the container runs, open [localhost:3000](http://localhost/) in your browser.
2. Select **Sign Up**.
3. Enter a **User ID**, **Email**, and **Password**.
4. Select **Sign Up**.

By default, the Harness Open Source instance stores data beneath the `/data` directory.

Go to [manage Harness Open Source instance data](../../open-source/new-to-harness-open-source/how-to-manage-data.md) to configure data storage.

### Create a projectDirect link to heading(create-a-project)
1. Select **New Project**.
2. Enter a project **Name** and optional **Description**.
3. Select **Create Project**.

Optionally, Harness Open Source can from external sources \(such as GitLab groups or GitHub organizations\).

### Create a repositoryDirect link to heading(create-a-repository)
1. In your project, select **Repositories**, then select **New Repository**.
2. Enter the repository **Name**.
3. Select **Create Repository**.

Optionally, Harness Open Source can from external sources \(such as GitLab or GitHub\).

### Work with Harness Open SourceDirect link to heading(work-with-harness-open-source)

After you create a project and repository, you can:
- [Cloning](../../open-source/use-harness-open-source/repositories-1/cloning.md).
- Create a branch and open a [Pull Requests](../../open-source/use-harness-open-source/repositories-1/pull-requests.md).
- Create a [Overview](../../open-source/use-harness-open-source/pipelines-1/overview.md).
- Add [User Management](../../open-source/use-harness-open-source/administration-1/user-management.md) and assign [Project Management](../../open-source/use-harness-open-source/administration-1/project-management.md).
- Customize your Harness Open Source [Get Started](../../open-source/new-to-harness-open-source/quick-start.md).

| [Previous Overview](../../open-source.md) | [Next Configurations](../../open-source/new-to-harness-open-source/settings.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Install [Overview](../../open-source.md) and create your first project and repository.