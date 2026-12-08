---
title: "missing-file-in-rosco-image-got-excepton"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/missing-file-in-rosco-image-got-excepton.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Spinnaker is open-source and can be customized by anyone.

One scenario is a customer customized Spinnaker and upgraded from version 2.27.x to 2.28.0. When running Bake \(MANIFEST\) stage, an exception shows:

Exception \(Create Bake\)

```bash
Bake failed: Execution failed (Exit value: -559038737. Caused by java.io.IOException: Cannot run program "kustomize" (in directory "."): error=13, Permission denied)
```
### CauseDirect link to heading(cause)

This exception shows a permission denied, but the root reason is that the kustomize tool is not in the rosco container.

**How to check:**
1. Access into spin-rosco container, for example:

```bash
kubectl exec -it spin-rosco-7c6d6444c8-t6w5h -- sh
```
In the spin-rosco container, you will be directed to the directory /packer.

/packer $

Under /packer directory, there are packer tool and directory kustimize
1. Check what inside /packer directory

```bash
/packer $ ls -lart

total 124000
-rwxr-xr-x  1 spinnake nogroup 126976000 Jul 11 18:17 packer
drwxr-xr-x  1 spinnake nogroup     23 Jul 11 18:17 kustomize
drwxr-xr-x  1 spinnake nogroup     37 Jul 11 18:17 .
drwxr-xr-x  1 root   root      51 Nov 4 19:23 ..
/packer $
```
1. Access into directory kustimize, you suppose be able to see the kustimize tool.

In the above failure case's spin-rosco container, there were no directory kustimize and kustimize tool showed.

### SolutionDirect link to heading(solution)

Build directory kustimize and kustimize tool in rosco image, the issue will be resolved.

### As Tested On VersionDirect link to heading(as-tested-on-version)

2.27\+

| [Previous General](../../../../continuous-delivery/troubleshooting-and-resources/armory/general.md) | [Next Armory support case management via Harness](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/armory-support-case-management-via-harness.md) |

Last updated 1 month ago

Was this helpful?
```bash
/packer $ cd kustomize/
/packer/kustomize $ ls -lart
total 33076
-rwxr-xr-x  1 spinnake nogroup  33869824 Oct 8 2020 kustomize
drwxr-xr-x  1 spinnake nogroup     37 Jul 11 18:17 ..
drwxr-xr-x  1 spinnake nogroup     23 Jul 11 18:17 .
/packer/kustomize $
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.