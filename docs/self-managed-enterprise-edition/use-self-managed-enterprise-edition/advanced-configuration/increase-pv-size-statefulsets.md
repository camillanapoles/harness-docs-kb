---
title: "increase-pv-size-statefulsets"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/increase-pv-size-statefulsets.md
depth: 3
in_degree: 3
out_degree: 4
images_b64: 0
---
## TroubleshootingDirect link to heading(troubleshooting)

If database pods fail to come online or restart frequently, try these steps:
1. **Adjust Probes**: Increase the readiness/liveness probe timeout values for the StatefulSet.
2. **Scale Down and Up**: Scale down the database StatefulSet to zero pods, then scale it back to one pod. After the master pod is stable, scale it further as needed.
3. **Restore Data**: Restore the database from a backup if taken earlier.
4. **Contact Support**: If issues persist, reach out to [Harness support](mailto:support@harness.io) for assistance.

| [Previous Configure Image Digest](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/configure-image-digest.md) | [Next Configure and customize Ingress and NGINX Controller using Overrides](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/use-ingress-controller-overrides.md) |

Last updated 1 month ago

Was this helpful?
```
chmod +x update-pvc.sh
```
```
./pvc-update.sh
```
```
./pvc-update.sh
Enter Namespace: harness
Enter Override file: ./override-values.yaml
Enter new pvc size in Gi (eg: 30Gi): 20Gi
Enter database to increase pvc size (mongodb, timescaledb, minio, postgresql, timescaledb-wal): minio
Enter release name: harness
Enter chart path/name: harness/harness
```
```
kubectl get pvc
```
```bash
kubectl patch pvc <YOUR_PVC_NAME> -p '{"spec":{"resources":{"requests":{"storage":"<YOUR_UPDATED_SIZE>"}}}}' -n <namespace>
```
```bash
kubectl get pv <YOUR_PV_NAME> -o=jsonpath='{.spec.capacity.storage}'
```
```bash
kubectl get pvc <YOUR_PVC_NAME> -o=jsonpath='{.spec.resources.requests.storage}' -n <namespace>
```
```
  platform:
   bootstrap:
    database:
     timescaledb:
      persistentVolumes:
       data:
        size: 120Gi
       wal:
        size: 5Gi
```
```
kubectl delete statefulset <YOUR_STATEFULSET-NAME>
```
```bash
helm upgrade <YOUR_RELEASE_NAME> <YOUR_CHART_NAME> -f override.yaml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can manually update the Persistent Volume \(PV\) size associated with a StatefulSet in your Kubernetes clusters. This topic describes how to increase the PV size for StatefulSets in your Kubernetes clusters during a Helm upgrade.

Go to [Upgrade the Helm chart](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/upgrade-helm-chart.md) to learn about Helm upgrades.

**IMPORTANT**

This is only applicable to storage file systems that support dynamic provisioning and volume expansion.

This document is a general guide to increase PVC size of harness statefulset. The actual volume is managed by kubernetes volume driver provided by your cloud provider.

Go to [Resizing Persistent Volumes using Kubernetes](https://kubernetes.io/blog/2018/07/12/resizing-persistent-volumes-using-kubernetes/) for background on how this works.

### PrerequisiteDirect link to heading(prerequisite)

Confirm the following before you begin:
1. Ensure your storage class supports volume expansion. Check the documentation for your volume driver:
  - **AWS**: `ebs.csi.aws.com` supports [volume expansion](https://github.com/kubernetes-sigs/aws-ebs-csi-driver#features).
  - **GCP**: `pd.csi.storage.gke.io` supports [volume expansion](https://cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/gce-pd-csi-driver).
  - **Other Drivers**: Check the specific documentation for your storage class.
2. Install `yq` if you plan to use **Method 1**.
3. Ensure you have the necessary permissions to delete StatefulSets and perform Helm upgrades.

### RecommendationDirect link to heading(recommendation)

Harness recommends the following precaution:
- **Take a Backup**: Before proceeding, create a backup to ensure data can be restored in case of failures. Go to [Back up and restore Harness](../../../self-managed-enterprise-edition/troubleshooting-and-resources/back-up-and-restore-helm.md) for guidance.

### Method 1: Use a shell scriptDirect link to heading(method-1-using-shell-script)
1. Download the [Shell Script](https://raw.githubusercontent.com/harness/helm-charts/refs/heads/main/src/harness/scripts/update-pvc.sh)
2. Make the script executable:
3. Run the script and provide the required arguments:
Example:
4. Wait for the script to complete successfully.

### Method 2: Manually update the PV size for StatefulSetsDirect link to heading(method-2-manually-update-the-pv-size-for-statefulsets)

Follow these steps to manually increase PV size associated with a StatefulSet in your Kubernetes cluster manually:
1. Run the following command to list all the Persistent Volume Claims \(PVCs\) in your Kubernetes cluster.
2. Identify the PV that corresponds to the StatefulSet you are currently working with.
3. Edit the PV configuration to update the storage size. Replace `<YOUR_PVC_NAME>` with the name of your PVC and `<YOUR_UPDATED_SIZE>` with the desired storage size.
4. Verify that the PV and PVC have been updated with the new size. Replace `<YOUR_PV_NAME>` and `<YOUR_PVC_NAME>` with your applicable names.
5. Edit the storage values in the values `override.yaml` file you use to deploy Helm to reflect the new requirements.
When upgrading storage for TimescaleDB, the values will look similar to the example below:
6. Ensure the StatefulSet is recreated to pick up the changes. Replace `<YOUR_STATEFULSET-NAME>`, `<YOUR_RELEASE_NAME>`, and `<YOUR_CHART_NAME>` with your StatefulSet name, Helm release name, and Helm chart name, and change the `override.yaml` file name.

The field `PersistentVolumesTemplates` is immutable in StatefulSet, which means that you must recreate it for any changes to take effect.