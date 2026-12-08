---
title: "license-issues"
path: /self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/license-issues.md
depth: 3
in_degree: 3
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Confirm you have `kubectl` access to the cluster and know the namespace your Harness installation runs in before you work through the steps below.

### Check for a NextGen licenseDirect link to heading(check-for-a-nextgen-license)

Follow these steps to confirm that your Harness installation includes a NextGen license:
1. Retrieve the MongoDB password:
```
kubectl get secret -n <namespace> mongodb-replicaset-chart -o jsonpath={.data.mongodb-root-password} | base64 --decode | awk '{print $1}'
```
2. Open an interactive Shell session in the MongoDB container:
```
kubectl exec -it mongodb-replicaset-chart-0 -n <namespace> -- /bin/sh
```
3. Connect to the MongoDB instance:
```
mongo
```
4. Authenticate to the database in the `admin` role:
```
use admin
db.auth('admin', <password>)
```
5. Set the context to Harness NextGen and locate the license:
```
use ng-harness
db.moduleLicenses.find({})
```perl
6. If the licenses are present, proceed with refreshing the license.

### Refresh a NextGen licenseDirect link to heading(refresh-a-nextgen-license)

Use the following strategies to refresh a NextGen license.

#### Discard the Redis cache for the NextGen licenseDirect link to heading(discard-the-redis-cache-for-the-nextgen-license)

Follow these steps to clear the cached license and force a refresh:
1. Retrieve the Redis master host:
2. Find the Redis master service:
Copy the service name from the result.
3. Delete license keys:
4. Reload the UI.
If this does not refresh the license:
  - Repeat the process a second time.
  - Wait 5 minutes before you reload the UI.

### Additional troubleshooting for "Failed to retrieve license information"Direct link to heading(additional-troubleshooting-for-failed-to-retrieve-license-information)

#### Step 1: Rule out browser cache issuesDirect link to heading(step-1-rule-out-browser-cache-issues)

Start by eliminating the browser as the source of the problem:
1. Try logging in through Incognito Mode or a different browser:
  - If this resolves the issue, proceed to clear the browser cache.
2. Hard refresh the page:
  - Press `Cmd+Shift+R` \(Mac\) or `Ctrl+Shift+R` \(Windows/Linux\) to perform a hard refresh.
3. Clear browser cache and cookies:
  - Go to your browser settings and clear the cache and cookies for the affected webpage.

#### Step 2: Verify services statusDirect link to heading(step-2-verify-services-status)

Check all services:
- Run the following command to ensure all services are running correctly:
- If any services are in an unhealthy state, it might cause missing data in the database.

#### Step 3: Delete license cacheDirect link to heading(step-3-delete-license-cache)

You can delete the license keys:

#### Step 4: Restart servicesDirect link to heading(step-4-restart-services)

Restart the services that read the license cache:
1. Restart `ng-manager`:
2. Restart `harness-manager`:

#### Step 5: Reload the UIDirect link to heading(step-5-reload-the-ui)

Check whether the restart resolved the issue:
- Try loading the UI again to check if the issue is resolved.

#### Step 6: Contact supportDirect link to heading(step-6-contact-support)

If none of the previous steps resolve the issue, escalate it to Harness:
- If the issue persists, generate a support bundle and send it to [Harness Support](mailto:support@harness.io). Go to [Support Bundle Utility](../../../self-managed-enterprise-edition/troubleshooting-and-resources/support-bundle-utility.md) for details.

### Troubleshooting other license issuesDirect link to heading(troubleshooting-other-license-issues)

If none of the steps above resolve your license issue, go to [Network issues](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/network-issues.md) to rule out connectivity problems between Harness services and the license server.

| [Previous Helm upgrade failure](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/helm-upgrade-failure.md) | [Next Network issues](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/network-issues.md) |

Last updated 1 month ago

Was this helpful?
```
kubectl exec -it redis-sentinel-harness-server-0 -n <namespace> -- redis-cli info | grep master_host | cut -c 13-
```
```bash
kubectl get svc -n <namespace> | grep <IP-From-Previous-Command>
```
```bash
kubectl exec -it <Pod-Name-From-Previous-Step> -n <namespace> -- redis-cli del "hCache/NGLicense" "jcache_timeout_set:{hCache/NGLicense}"
```
```bash
kubectl get pods -n <namespace>
```
```bash
kubectl exec -it <Service-From-Previous-Step> -n <namespace> -- redis-cli del "hCache/NGLicense" "jcache_timeout_set:{hCache/NGLicense}"
```
```bash
kubectl rollout restart deploy ng-manager -n <namespace>
```
```bash
kubectl rollout restart deploy harness-manager -n <namespace>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

License issues can occur even after you apply the license via a Helm values file. Use the following processes to identify and troubleshoot license issues.