---
title: "Check pods"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md
depth: 5
in_degree: 8
out_degree: 3
images_b64: 0
---
# Check pods
kubectl get pods -n harness | grep platform-installer

# Expected: platform-installer-0 1/1 Running
```
* * *

### Verify StatefulSetDirect link to heading(verify-statefulset)

Confirm that the `StatefulSet` that manages the operator pod reports its replica as ready.

```
kubectl get statefulset -n harness

# Expected: platform-installer 1/1
```fsharp
* * *

### Check Operator logsDirect link to heading(check-operator-logs)

Read the logs from the `pi` container in the operator pod.
* * *

### Verify Helm releaseDirect link to heading(verify-helm-release)

Confirm that the `platform-installer` Helm release is present and note the version it deployed.
* * *

### Verify ingressDirect link to heading(verify-ingress)

Check the ingress resources for the ingress type you installed with.

#### nginx \(default\)Direct link to heading(nginx-default)

Confirm the ingress resource and the nginx service exist.

#### IstioDirect link to heading(istio)

Check the Istio pods, Helm releases, Gateway, and VirtualService, then retrieve the external IP of the ingress gateway.
* * *

### Access the installer UIDirect link to heading(access-the-installer-ui)

After the checks above pass, sign in to the Installer UI.

Open in a browser:

Login with the admin email and password provided during installation.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

If a pod, StatefulSet, or Helm release check does not match the expected output above, re-check that the `kubectl` context points at the correct cluster and namespace. Go to [Troubleshooting & Support](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) for help with common issues.

| [Previous FIPS Install](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/fips-compliant-installation.md) | [Next Upgrade](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/upgrade.md) |

Last updated 1 month ago

Was this helpful?
```
kubectl logs -n harness platform-installer-0 -c pi
```
```bash
helm list -n harness

# Expected: platform-installer harness 1 <version>
```
```bash
kubectl get ingress -n harness
kubectl get svc -n harness | grep nginx
```
```bash
# Check Istio pods
kubectl -n harness get pods -l app=istiod
kubectl -n harness get pods -l app=istio-ingressgateway

# Check Helm releases
helm list -n harness | grep istio

# Check Gateway
kubectl -n harness get gateway

# Check VirtualService
kubectl -n harness get vs

# Get ingress gateway external IP
kubectl -n harness get svc istio-ingressgateway
```
```
https://<YOUR_DNS>/pi
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

After the installation completes, you can verify that the Harness SMP Operator deployed successfully before you use it.

Run the checks against the namespace you installed the operator in. Work through the sections in order to confirm the pod, StatefulSet, logs, Helm release, and ingress, then sign in to the Installer UI. The examples use the `harness` namespace, so substitute your own namespace if you installed into a different one.
* * *

### Before you beginDirect link to heading(before-you-begin)

Make sure you have `kubectl` and `helm` access to the cluster, and know the namespace the operator was installed into.
* * *

### Verify Operator podDirect link to heading(verify-operator-pod)

Confirm that the operator pod is running.

```