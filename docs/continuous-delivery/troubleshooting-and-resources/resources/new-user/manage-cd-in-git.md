---
title: "manage-cd-in-git"
path: /continuous-delivery/troubleshooting-and-resources/resources/new-user/manage-cd-in-git.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to the management of those resources with version control, continuous integration, synchronization, access control, and audit practices.
* * *

## Before you beginDirect link to heading(before-you-begin)

Ensure that you have the following:
- Familiarity with Git and Git operations.
- A Harness account with relevant permissions.
- A Git account \(GitHub, GitLab, Bitbucket, and so on\) and repository.
- [Harness Git Experience quickstart](../../../../harness-platform/use-harness-platform/git-experience/configure-git-experience-for-harness-entities.md)
- [Import a pipeline from Git](../../../../harness-platform/use-harness-platform/git-experience/import-a-pipeline.md)
* * *

## Onboarding stepsDirect link to heading(onboarding-steps)

Complete the following steps to move your Harness CD resources into Git.

### Step 1: Set up your Git repositoryDirect link to heading(step-1-set-up-your-git-repository)

Complete the following for this step:
- If you do not already have a repository, create one.
- Clone the repository to your local machine.

### Step 2: Organize your Harness resourcesDirect link to heading(step-2-organize-your-harness-resources)

Depending on your organization's needs, you can structure the Harness configurations in different directories or maintain them in a hierarchical structure.

**Example:**

### Step 3: Export Harness resourcesDirect link to heading(step-3-export-harness-resources)

Use the Harness API or the Harness UI to export your desired resources \(services, pipelines, environments, and so on\) into YAML or JSON formats.

### Step 4: Store resources in GitDirect link to heading(step-4-store-resources-in-git)

Move the exported resources to your repository structure.

Use Git commands \(`git add`, `git commit`, and so on\) to track these files and push them to your remote Git repository.
* * *

## OperationalizationDirect link to heading(operationalization)

After you onboard your resources, follow these practices to manage them in Git on an ongoing basis.

### Step 1: Version control and collaborationDirect link to heading(step-1-version-control-and-collaboration)
- **Branching:** Use a branching strategy to manage changes \(for example, feature branching or Gitflow\). This ensures that different teams or features do not interfere with each other.
- **Pull/Merge Requests:** Implement a PR/MR system. Any changes to Harness resources should be reviewed by peers before they are merged into the main branch.

### Step 2: Continuous IntegrationDirect link to heading(step-2-continuous-integration)
- Use CI tools such as Harness CI \(the free tier includes hosted builds\), Jenkins, GitHub Actions, or CircleCI.
- On every commit or PR, validate the YAML/JSON configurations to ensure they are correct. This step can save significant troubleshooting time.

### Step 3: Synchronization with HarnessDirect link to heading(step-3-synchronization-with-harness)

Regularly sync the resources stored in Git with Harness using the Harness API. This ensures that the Harness platform is always up to date with your Git repository.

### Step 4: Change notificationsDirect link to heading(step-4-change-notifications)

Use webhooks or CI/CD pipeline notifications to alert relevant stakeholders when changes are made to Harness resources in Git.

### Step 5: BackupDirect link to heading(step-5-backup)

While Git inherently provides version control, it remains a good practice to have backups of your Git repositories, especially for critical configurations.

### Step 6: DocumentationDirect link to heading(step-6-documentation)

Inside your repository, maintain a `README.md` or equivalent documentation. Detail the purpose of different resources, the structure of the repository, and any important conventions that your team should follow.

### Step 7: Access controlDirect link to heading(step-7-access-control)
- Ensure only authorized individuals can make changes to critical configurations.
- Use Git's access controls or integrate with identity providers.

### Step 8: Audit and complianceDirect link to heading(step-8-audit-and-compliance)
- Periodically review the changes in your Git repository. This can be facilitated using Git's log features.
- Ensure that all changes comply with your organization's standards and best practices.
* * *

## Next stepsDirect link to heading(next-steps)

Managing Harness CD resources in Git can streamline operations, increase transparency, and bolster collaboration. By adhering to best practices in Git operations and ensuring synchronization with the Harness platform, you can efficiently manage and track changes to your deployment resources.
- [Harness Git Experience quickstart](../../../../harness-platform/use-harness-platform/git-experience/configure-git-experience-for-harness-entities.md): Configure Git Experience for Harness entities.
- [Import a pipeline from Git](../../../../harness-platform/use-harness-platform/git-experience/import-a-pipeline.md): Bring an existing pipeline definition into Harness from Git.

| [Previous 10. Keep Your Deployment Pipelines DRY](../../../../continuous-delivery/troubleshooting-and-resources/resources/new-user/rampup-dry.md) | [Next 12. Manage Deployment Input Sets at Scale](../../../../continuous-delivery/troubleshooting-and-resources/resources/new-user/manage-inputsets-at-scale.md) |

Last updated 1 month ago

Was this helpful?
```
 ├── services
 │  ├── app1
 │  └── app2
 ├── environments
 │  ├── dev
 │  └── prod
 └── pipelines
   ├── pipeline1
   └── pipeline2
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Continuous Delivery \(CD\) manages and automates deployments. Storing Harness CD resources in Git not only provides version control but also facilitates collaboration among teams, enabling Infrastructure as Code \(IaC\) practices. This guide takes you through the steps to onboard and operationalize the management of Harness CD resources in Git.