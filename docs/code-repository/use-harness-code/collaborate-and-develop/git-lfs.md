---
title: "git-lfs"
path: /code-repository/use-harness-code/collaborate-and-develop/git-lfs.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
### Enabling or Disabling Git LFSDirect link to heading(enabling-or-disabling-git-lfs)

By default, Git LFS is enabled for all repositories in Harness Code. The Git LFS feature in Harness Code is controlled by the feature flag `CODE_GIT_LFS_ENABLED`.

To disable Git LFS for a specific repository:
1. Navigate to the repository's **Manage Repository** --> **Settings** page.
2. Locate the **Features** section.
3. Toggle the setting **Git Large File Storage \(LFS\)** to disable Git LFS.

You can enable the feature in the same way.

Object locking is not yet supported.

### Getting Started with Git LFSDirect link to heading(getting-started-with-git-lfs)

To start using Git LFS with your Harness Code repository:
1. **Install Git LFS**: Download and install Git LFS from the [official website](https://git-lfs.com/).
2. **Track Large Files**: Specify which file types to track with Git LFS. For example, to track all `.mp4` files:
```
git lfs track "*.mp4"
```
This command adds an entry to your `.gitattributes` file. Commit this file to your repository:

```
git add .gitattributes
git commit -m "Track .mp4 files with Git LFS"
```
1. **Add and Commit Files**: Add and commit your large files as usual:
2. **Push to Repository**: Push your commits to the Harness Code repository:

Git LFS will handle uploading the large files to the LFS object store.

### Viewing LFS Files in Harness CodeDirect link to heading(viewing-lfs-files-in-harness-code)

In Harness Code UI, LFS files are rendered directly in the file view page \(not in the file listing page\) if they are of a supported type \(e.g., images\) and are less than or equal to 10MB in size. Files tracked by Git LFS are marked as **Stored with Git LFS**.

For unsupported file types or files larger than 10MB, a download option is provided.

### Authentication and Protocol SupportDirect link to heading(authentication-and-protocol-support)

Harness Code supports Git LFS operations over HTTPS only.

If you clone a repository via SSH, Git LFS operations will happen over HTTPS seamlessly as pure Git LFS SSH-based transfer is not supported.

| [Previous Keyword Search](../../../code-repository/use-harness-code/collaborate-and-develop/keyword-search.md) | [Next Code Repository Integrations](../../../code-repository/use-harness-code/code-repository-integrations.md) |

Last updated 2 months ago

Was this helpful?
```
git add path/to/large-file.mp4
git commit -m "Add large video file"
```
```
git push origin main
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Code supports [Git Large File Storage \(LFS\)](https://git-lfs.com/), enabling efficient management of large files such as audio, video, and high-resolution images by storing them outside the main Git repository.