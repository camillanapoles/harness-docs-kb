---
title: "optimize-windows-vm-runner"
path: /continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/optimize-windows-vm-runner.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### AWS: Repacking the AMIDirect link to heading(aws-repacking-the-ami)
1. Launch a Windows VM using the Base AMI.
2. RDP into the Windows VM.
  - Connect to the instance via Remote Desktop Protocol \(RDP\).
3. Pull the Required Docker Image.

```
docker pull harness/drone-git:1.6.3
```
1. Remove the EC2 Launch State File.
  - Delete the following file to prevent issues when creating the new AMI:

```
C:\ProgramData\Amazon\EC2Launch\state.run-once
```
If `C:\ProgramData\Amazon\EC2Launch\state.run-once` is not found, run the following command instead:

```bash
C:\ProgramData\Amazon\EC2-Windows\Launch\Scripts\InitializeInstance.ps1 -Schedule
```
1. Create a New AMI from the Updated VM.
6. Update the Runner Pool - Use the new AMI in the self-hosted runner pool configuration to ensure faster VM startup and response times.

### GCP: Repacking the Custom Windows ImageDirect link to heading(gcp-repacking-the-custom-windows-image)
1. Create a Windows VM from an Existing Image.
2. Connect to the Windows VM
  - Use RDP to access the instance.
3. Pull the Required Docker Image
1. Prepare the VM for Image Creation
  - Stop the VM from the GCP Console.
2. Create a Custom Image from the Updated VM.
3. Use the New Image for Faster Startup
  - Update your runner configuration to use the new custom Windows image.

| [Previous Troubleshoot CI](../../../../continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/troubleshooting-ci.md) | [Next Troubleshoot builds with Harness AI](../../../../continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/ai.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If a self-hosted Windows VM runner is slow to start or respond during pipeline execution, it may be due to long image pull times. To improve performance, repack the VM image with the required Docker image and use the new image in the runner pool.