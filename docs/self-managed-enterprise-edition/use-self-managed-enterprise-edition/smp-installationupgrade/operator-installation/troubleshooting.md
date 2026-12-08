---
title: "troubleshooting"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md
depth: 4
in_degree: 10
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Have `kubectl` access to the cluster and know the namespace your Harness installation runs in before you work through the issues below.
* * *

### Common installation issuesDirect link to heading(common-installation-issues)

Each entry names the usual cause, gives a command that confirms it, and states the fix. Run the **Check** command first to confirm that you are looking at the right problem, then apply the **Fix**.

#### Operator pods stuck in ImagePullBackOffDirect link to heading(operator-pods-stuck-in-imagepullbackoff)

This issue has the following cause, check, and fix:
- **Cause**: Images are not accessible from the cluster \(wrong registry, missing credentials, or images not mirrored\).
- **Check**: `kubectl describe pod -n harness platform-installer-0 | grep -A5 Events`
- **Fix**: Verify registry credentials and ensure all required images are pushed. Go to [Registry setup](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/registry-setup.md) to review the registry requirements.

#### DNS not resolvingDirect link to heading(dns-not-resolving)
- **Cause**: DNS record not pointing to the load balancer or ingress external IP.
- **Check**: `nslookup <YOUR_DNS>`
- **Fix**: Create an A or CNAME record pointing to the external IP of your ingress service \(`kubectl get svc -n harness`\).

#### Platform PVCs stuck in pendingDirect link to heading(platform-pvcs-stuck-in-pending)
- **Cause**: Storage class does not exist or no dynamic provisioner is available.
- **Check**: `kubectl get pvc -n harness`
- **Fix**: Verify the storage class exists \(`kubectl get storageclass`\) and matches the value passed through `--pi-set cluster.tfi.storageClass=<name>`. Go to [Storage classes](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/storage-classes.md) to review the supported storage classes.

#### Installer UI not accessibleDirect link to heading(installer-ui-not-accessible)
- **Cause**: Ingress or VirtualService not configured correctly, or TLS certificate issue.
- **Check**: `kubectl get ingress -n harness` \(nginx\) or `kubectl get vs -n harness` \(Istio\)
- **Fix**: Verify the ingress resource exists and the external IP is reachable. Check the TLS secret with `kubectl get secret -n harness | grep tls`.
* * *

### Get supportDirect link to heading(get-support)

Contact [Harness Support](mailto:support@harness.io) if the entries above do not resolve your issue.
* * *

### Related articlesDirect link to heading(related-articles)

Go to these topics for more detail on installation requirements and verification:
- [Prerequisites](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/index.md): Cluster, storage, registry, and DNS requirements to confirm before you install.
- [Post-installation checks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md): Verify that each part of the deployment came up correctly.
- [CLI reference](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md): Installation parameters for the helm and clustermgr flows.

| [Previous CLI Reference](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md) | [Next Releases](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/releases.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes the issues you are most likely to hit when you install the Harness SMP Operator, and how to resolve them.