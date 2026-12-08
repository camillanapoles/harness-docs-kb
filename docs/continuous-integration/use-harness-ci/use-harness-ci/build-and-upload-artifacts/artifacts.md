---
title: "artifacts"
path: /continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts.md
depth: 4
in_degree: 0
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to upload files and folders from a Run or Run Tests step.
- How stored paths are built from files, folders, and glob patterns.
- How to download a file in a later step of the same execution.
- How to view, preview, and download artifacts from an execution.
- How artifact retention and cleanup work.

## Before you beginDirect link to heading(before-you-begin)
- **CI pipeline:** Use a CI pipeline in Classic Experience with a Build stage.
- **Pipeline permissions:** Execute permission lets you upload and download artifacts during an execution. View permission lets you open the **Artifacts** tab, preview files, and download files from the UI.
- **Run or Run Tests step:** Add the step after the command that creates the files or folders. Harness provides `hcli` on the step `PATH` and injects the upload credentials. This applies to Run, Run Tests, and Run Tests V2 steps.

## How artifact storage worksDirect link to heading(how-artifact-storage-works)

Harness provides project-scoped storage for artifacts uploaded from CI executions. Files from different projects remain separate. Uploads from multiple steps or stages in the same execution appear together on the execution's **Artifacts** tab.

The storage is system managed. Upload artifacts with `hcli artifact upload` from a CI Run or Run Tests step. Direct uploads through Harness Artifact Registry APIs, clients, or the registry UI are not supported for this storage.

Storage limits are not currently enforced during the beta. We will communicate any future allowance, enforcement, or pricing changes in advance before they take effect.

## Upload artifactsDirect link to heading(upload-artifacts)

Use the following command in a Run or Run Tests step:

Each source can be a file, a folder, or a glob pattern. You can pass several sources in one command. Quote glob patterns so the shell does not expand them before `hcli` receives them.

`--destination` is optional. It places every file from that command under one path in the execution's artifact tree. `--timeout` is the per-file upload timeout. The default is `10m`. Increase it for large files, for example `--timeout 2h`.

A single file cannot exceed 5 GiB. Hidden files \(names that start with `.`\) are included. Symbolic links and other non-regular files are skipped.

**Upload a folder**

A folder upload keeps the folder name and its nested structure:

`reports/html/index.html` is stored at `reports/html/index.html`.

**Upload one file**

A file upload stores the file name only. Parent directories are not kept.

The file is stored as `app.bin`, not `build/app.bin`.

**Upload multiple files to a destination**

The files are stored as `release/README.md` and `release/app.bin`.

**Upload files that match glob patterns**

`hcli` expands `*`, `?`, and `[...]` in one directory. Recursive `**` patterns are not supported. A comma-separated argument selects more than one pattern. A glob match is stored by file name, the same way as a single file.

`manifests/app.json` is stored as `selected/app.json`.

**Run step YAML**

The following Run step uploads a report folder, individual release files, and selected manifests:

The same commands work in a Run Tests step. An artifact is listed after the upload command completes successfully. If any file in that command fails, the command fails and none of the files from that command are listed. Artifacts from an earlier successful command stay listed if a later step fails.

Uploading the same stored path again replaces that file. The latest successful upload is the one listed on the **Artifacts** tab. Use a different `--destination` when files from different steps must remain separate.

## Download an artifact during an executionDirect link to heading(download-an-artifact-during-an-execution)

Use a later Run or Run Tests step in the same pipeline execution to download one uploaded file:

`<artifact-file-path>` is the path stored at upload time, relative to this execution. It is the path shown on the **Artifacts** tab. Do not include the pipeline name or the build version.

`--destination` is optional:
- Omit it to save the file in the current directory, using the artifact file name.
- Pass an existing directory, or a path that ends with `/`, to save the file inside that directory.
- Pass a file path to save the artifact at that exact path. `hcli` creates parent directories.

Each command downloads one file from the current execution. The current beta does not support downloading a folder or downloading an artifact from another execution.

## View and preview artifactsDirect link to heading(view-and-preview-artifacts)

After an upload completes:
1. Open the pipeline execution.
2. Select the **Artifacts** tab.
3. Expand the uploaded folders to find a file.
4. Select the file to preview it, or select **Download** to download it.

Preview opens the file in a new browser tab when the file type can be shown inline. Inline types include plain text and logs \(`.txt`, `.log`, and common source files\), CSV, JSON, XML, YAML, Markdown, CSS, PDF, and images \(PNG, JPEG, GIF, WebP, BMP, ICO, and SVG\).

HTML, SVG, and XHTML open in a sandbox. Inline CSS and images embedded as data URIs render. Scripts, network requests, and relative CSS, images, and linked pages do not. A multi-file HTML report does not load its companion assets during preview. Upload a self-contained HTML file when the report must render in the browser. Archives, binaries, and other types that cannot be previewed are available for download.

## Artifact lifecycle and retentionDirect link to heading(artifact-lifecycle-and-retention)

Uploaded artifacts follow this lifecycle:
- **Available:** The file is listed after its upload command succeeds. You can preview supported files and download any available file from the **Artifacts** tab or from a later step in the same execution.
- **Replaced:** A later successful upload of the same stored path replaces that file. Other paths are unchanged.
- **Expired:** Files expire 30 days after the first successful upload for that execution, unless retention is configured. The execution keeps the file entry, and preview and download are no longer available.
- **Pipeline deleted:** Deleting the pipeline deletes the artifacts stored for that pipeline.

Set retention in whole days at the account, organization, or project scope. A value at a lower scope overrides the inherited value. At the relevant scope, go to **Default Settings**, select **Continuous Integration**, and set **Native Artifact Retention \(Days\)**.

Rule

Value

Default

30 days

Minimum

1 day

Maximum

The pipeline execution retention for the account. 180 days when no override is set.

When it is applied

The value in effect at the first successful upload for the execution. Later setting changes do not change artifacts that were already uploaded.

Cleanup

A daily job removes expired file content. The execution keeps the file entry with an expired status.

Artifacts cannot be retained longer than the pipeline execution they belong to.

## Current beta supportDirect link to heading(current-beta-support)

The beta currently supports:
- Harness CI Classic Experience pipelines.
- Upload and download through `hcli` in Run, Run Tests, and Run Tests V2 steps.
- Files, folders, multiple source paths, single-directory glob patterns \(`*`, `?`, `[...]`\), and an optional destination path.
- File-level download within the same pipeline execution.
- Listing, inline preview of supported types, and file download from the execution's **Artifacts** tab.

The following are not part of this beta:
- Unified pipelines \(the latest pipeline experience\).
- Recursive glob patterns \(`**`\).
- Folder download.
- Downloading an artifact from another execution.
- Preview of multi-file HTML reports that depend on relative CSS, images, scripts, or linked pages.

## Common questionsDirect link to heading(common-questions)

Do I need to configure Harness Artifact Registry or external storage?

No. Harness creates and manages the project-scoped storage used by this feature. You do not need an artifact storage connector or registry credentials.

Can I upload directly to the system-managed registry?

No. Use `hcli artifact upload` in a CI Run or Run Tests step. Direct uploads through registry APIs, clients, or the registry UI are not supported.

What happens if the same artifact path is uploaded more than once?

The latest successful upload replaces the file at that path. Use distinct destination paths when files from different steps or stages must remain separate.

Are artifacts from a successful step available if the execution later fails?

Yes. An artifact is listed when its upload command completes successfully. A later step failure does not remove artifacts that were already uploaded.

## TroubleshootingDirect link to heading(troubleshooting)

An uploaded file does not appear on the Artifacts tab

Confirm that the `hcli artifact upload` command completed successfully. The command fails when a source path matches no files, when a file is larger than 5 GiB, or when any file in that command fails to upload. Files from a failed command are not listed. Refresh the execution after a successful upload step completes.

An HTML report opens without its CSS, images, or linked pages

Preview renders one file. HTML is sandboxed, so relative CSS, images, scripts, and links to other uploaded files do not load. Use a self-contained HTML file, with styles inline and images as data URIs, when the report must render in the browser. You can still download the companion files.

## Use your own artifact storageDirect link to heading(use-your-own-artifact-storage)

You can upload artifacts to external storage such as Amazon S3 or Google Cloud Storage and publish their URLs to the execution's **Artifacts** tab. Selecting an artifact opens its external URL. Harness-hosted preview is not available for externally stored artifacts.

## Next stepsDirect link to heading(next-steps)
- Go to [Publish anything to the Artifacts tab](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md) to publish links to artifacts stored outside Harness.
- Go to [Upload artifacts](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts.md) to upload artifacts to external storage providers.

| [Previous Build Intelligence Overview](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-intelligence.md) | [Next Build and push artifacts and images](../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-upload-an-artifact.md) |

Last updated 1 month ago

Was this helpful?
```html
hcli artifact upload <source...> [--destination <artifact-path>] [--timeout <duration>]
```
```
hcli artifact upload reports
```
```
hcli artifact upload build/app.bin
```
```bash
hcli artifact upload README.md build/app.bin --destination release
```
```bash
hcli artifact upload 'manifests/*.json' --destination selected
hcli artifact upload 'manifests/*.xml,manifests/*.yaml' --destination selected
```
```bash
- step:
  type: Run
  name: Upload artifacts
  identifier: upload_artifacts
  spec:
   connectorRef: account.harnessImage
   image: alpine:3.20
   shell: Sh
   command: |-
    hcli artifact upload reports
    hcli artifact upload README.md build/app.bin --destination release
    hcli artifact upload 'manifests/*.json,manifests/*.yaml' --destination selected
```
```html
hcli artifact download <artifact-file-path> [--destination <local-path>]
```
```bash
- step:
  type: Run
  name: Restore report
  identifier: restore_report
  spec:
   connectorRef: account.harnessImage
   image: alpine:3.20
   shell: Sh
   command: |-
    hcli artifact download reports/html/index.html --destination restored/index.html
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CI builds often produce files that teams need after a step completes, such as test reports, coverage results, logs, binaries, screenshots, and deployment packages. Keeping these outputs with the pipeline execution makes it easier to troubleshoot failures, review reports, and reuse files in a later step of the same execution.

Harness-hosted artifact storage lets you upload these files directly from a Run or Run Tests step. Harness manages the underlying storage, credentials, and organization of files, so you do not need to provision and maintain a separate storage system.

Artifacts is a beta feature for Harness CI Classic Experience. It is enabled by default and does not require a feature flag.