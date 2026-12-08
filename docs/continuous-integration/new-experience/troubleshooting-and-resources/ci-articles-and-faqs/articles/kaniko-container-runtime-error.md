---
title: "kaniko-container-runtime-error"
path: /continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/kaniko-container-runtime-error.md
depth: 5
in_degree: 10
out_degree: 2
images_b64: 0
---
## ConditionsDirect link to heading(conditions)
- Module: Harness CI
- Environment:
 - Infrastructure: Kubernetes
 - OS: Linux
- Stage: Build
- Step: Build and Push

## ProblemDirect link to heading(problem)

While building and pushing an image to a Docker registry, you get a `kaniko container runtime error`, such as:

```bash
kaniko should only be run inside of a container, run with the --force flag if you are sure you want to continue
exit status 1
```
## SolutionDirect link to heading(solution)

This error can be resolved by adding a Docker container environment variable. To do this, add a named `container` with the value `docker`.

You can [add stage variables](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) in the Build stage settings, in the YAML editor, or in the pipeline's **Variables** list.

To add a variable to the pipeline's variables list:
1. Select **Variables** on the right side of the Pipeline Studio.
2. Locate the stage where you have the **Build and Push** step.
3. Next to **Stage Variables**, select **Add Variable**, and configure the variable as follows:
  - Type: String
  - Name: `container`
  - Value: `docker`
4. Select **Save**.
5. Select **Apply Changes**.

| [Previous Gradle build and daemon issues](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/gradle-daemon.md) | [Next Trim parent folder name when uploading to S3](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/trimming-parent-folder-name-while-uploading-files-to-s3.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.