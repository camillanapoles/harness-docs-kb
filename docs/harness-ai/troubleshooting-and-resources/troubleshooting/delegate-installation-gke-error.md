---
title: "delegate-installation-gke-error"
path: /harness-ai/troubleshooting-and-resources/troubleshooting/delegate-installation-gke-error.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
#### EnvironmentDirect link to heading(environment)
- Infrastructure: Kubernetes
- OS: Linux

#### IssueDirect link to heading(issue)

After configuration of the proxy alongside testing the connection using the command:

```bash
wget -p https://app.harness.io/ -O /dev/null
```
The response is successful yet Delegate is not running and fails with the below error message

```
Readiness probe failed:	Unhealthy	Aug 19, 2021, 1:14:57 PM	Aug 19, 2021, 1:34:37 PM	111
Pulling image harness/delegate:latest	Pulling	Aug 19, 2021, 1:14:32 PM	Aug 19, 2021, 1:14:32 PM	1
Successfully pulled image harness/delegate:latest in 162.963829ms	Pulled	Aug 19, 2021, 1:14:32 PM	Aug 19, 2021, 1:14:32 PM	1
Error

2021-08-19 13:38:33.059 IST

#=#=# ##O#- # ##O=# # #=#=-# # -#O#- # # -=#=# # # -=O#- # # # -=O=# # # # -=O=-# # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # # -=O=- # # # #

Info

2021-08-19 13:38:33.376 IST

Watcher not running

2021-08-19 13:38:33.378 IST

Delegate not running
```
#### ResolutionDirect link to heading(resolution)

Configure the delegate after setting the value for “POLL\_FOR\_TASKS” to “true” in yaml & change the image type for nodes while creating the cluster.

#### Diagnostic StepsDirect link to heading(diagnostic-steps)
- Configure the Delegate after setting the value for “POLL\_FOR\_TASKS” to “true” in yaml. After this the container creation step will still fail with the following error message.

`Failed to pull image "GCR URL": rpc error: code = NotFound desc = failed to pull and unpack image "GCR URL": failed to unpack image on snapshotter overlayfs: failed to extract layer sha256:eada838fb7777f76b5776c6b4f1cd7694f86a49c39001c931ef04ca324472614: failed to get reader from content store: content digest sha256:9a960853d26c8ea4055375ba6debc7e6436c4ad0c69d97c890209bfb2b6cc212: not found Failed`
- To solve the above usecase change the image type for nodes while creating the cluster with `Container-optimized OS with Docker` instead of `Container-optimized OS with Containerd`

| [Previous Delegate disconnected via API check](../../../harness-ai/troubleshooting-and-resources/troubleshooting/delegate-details-api.md) | [Next Unable to install custom binaries on a delegate via an init script or by manually executing commands](../../../harness-ai/troubleshooting-and-resources/troubleshooting/unable-to-install-custom-tools-on-delegate-via-init-script.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This section resolves the Delegate installation error with Readiness Probe Failure in GKE.