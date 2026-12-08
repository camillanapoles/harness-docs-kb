---
title: "Create the .netrc file"
path: /continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/use-git-credentials-from-codebase-connector-in-ci-pipelines-run-step.md
depth: 5
in_degree: 6
out_degree: 6
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness CI supports seamless integration with version control systems through [codebase connectors](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md). While most Git tasks are automated within the CI pipeline, there can be scenarios where you need to manually execute Git commands in a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md), such as when you need to [Clone a subdirectory](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-subdirectory.md) or run .

To facilitate this process, you can use a `.netrc` file to pull Git credentials from your pipeline's codebase connector and use those credentials in your Run step's commands.

**WHAT DOES THE .NETRC FILE DO?**

Creating a `.netrc` file in a CI Run step provides a mechanism for storing Git credentials required for manual Git operations. It ensures that the necessary authentication information is readily available when executing Git commands in the Run step.

By using the `.netrc` file, you can execute Git commands within the run step without having to provide credentials each time. Git automatically references the `.netrc` file to retrieve the necessary credentials.

**PRIVATE REPOS ONLY**

This article is to be used with private repos only.
1. [Configure your CI pipeline's codebase.](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md)
Make sure to select the code repo connector with the credentials that you want to use in the Run step.
2. Add a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) that creates a `.netrc` file with the following content:
```
cat <<EOF > ${HOME}/.netrc
machine ${DRONE_NETRC_MACHINE}
login ${DRONE_NETRC_USERNAME}
password ${DRONE_NETRC_PASSWORD}
EOF
```
These `DRONE_` variables are [CI environment variables](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/ci-env-var.md).
3. In the same Run step, add your Git commands. Git automatically uses the credentials from the `.netrc` file for authentication, enabling seamless manual Git operations.
For example:
```
# Create the .netrc file
cat <<EOF > ${HOME}/.netrc
machine ${DRONE_NETRC_MACHINE}
login ${DRONE_NETRC_USERNAME}
password ${DRONE_NETRC_PASSWORD}
EOF
# Run Git commands
git clone https://github.com/your/private-repo.git
cd private-repo
git pull origin main
```
| [Previous Trim parent folder name when uploading to S3](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/trimming-parent-folder-name-while-uploading-files-to-s3.md) | [Next Use images from multiple ACRs](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/using-images-from-multiple-acr.md) |

Last updated 1 month ago

Was this helpful?