---
title: "trimming-parent-folder-name-while-uploading-files-to-s3"
path: /continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/trimming-parent-folder-name-while-uploading-files-to-s3.md
depth: 5
in_degree: 4
out_degree: 3
images_b64: 0
---
### ProblemDirect link to heading(problem)

With the [Upload Artifacts to S3 step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3.md), the default behavior retains the parent folder name in file paths. However, there may be situations where you want to remove the parent folder name from the file path during the upload process.

### SolutionDirect link to heading(solution)

To trim the parent folder name when uploading files to S3, a [stage variable](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) named `PLUGIN_STRIP_PREFIX` to your deployment template or configuration. Set the value to the name of the parent folder that you want to eliminate from the file paths.

This variable specifies the parent folder name that needs to be removed from the file paths during the upload process. For example, assume you are uploading files with the following file structure:

```
Parent_Folder
 └── Child_Folder
   └── File.txt
```
If you want to remove the `Parent_Folder` name from the file paths during upload, set `PLUGIN_STRIP_PREFIX` to `Parent_Folder`.

| [Previous Kaniko container runtime error](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/kaniko-container-runtime-error.md) | [Next Use codebase connector's Git credentials in a CI Run step](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/use-git-credentials-from-codebase-connector-in-ci-pipelines-run-step.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.