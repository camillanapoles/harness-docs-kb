---
title: "use-cloudnativepg-for-postgresql"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/postgresql/use-cloudnativepg-for-postgresql.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to install a new CNPG cluster for Harness.
- How to migrate an existing PostgreSQL database with minimal downtime.
- How to enable backups to Google Cloud Storage.
- How to restore a backup to a specific point in time.

## Before you beginDirect link to heading(before-you-begin)
- **Kubernetes:** Version 1.29 or later.
- **Tools:** `helm`, `kubectl`, and `yq` version 4.
- **PostgreSQL version:** 16.
- **Extensions:** `pg_partman`, `pg_cron`, and `hstore`.
- **Backups only:** cert-manager, a Google Cloud Storage bucket, and volume snapshot support. Go to to review the requirements.

**Use the Harness PostgreSQL image**

Harness requires the `pg_cron` and `pg_partman` libraries. The standard CNPG images do not include them, so a cluster that uses a standard image fails Harness database setup.

Use `docker.io/harnesssecure/cnpg-postgres:16.14-bookworm`. The image also includes `pgvector` and `pgaudit`.

## ArchitectureDirect link to heading(architecture)

Harness services connect to the primary instance. CNPG streams changes to a replica, archives write-ahead log \(WAL\) files to object storage, and takes a daily volume snapshot from the replica.

Backup and recovery use two parts:
- **Base backups:** A scheduled backup takes a volume snapshot of the replica data volume every day.
- **WAL archive:** CNPG continuously archives WAL files to a Google Cloud Storage bucket through the Barman Cloud plugin.

To recover, CNPG restores a snapshot, then replays the archived WAL files up to the point in time that you choose. This is point-in-time recovery \(PITR\).

## Install the operator and pluginDirect link to heading(install-the-operator-and-plugin)

Install the CNPG operator. Go to [CloudNativePG installation](https://cloudnative-pg.io/documentation/current/installation_upgrade/) to review all installation options.

If you enable backups, install the Barman Cloud plugin. Go to [Barman Cloud plugin installation](https://cloudnative-pg.io/plugin-barman-cloud/docs/installation/) to review the requirements.

## Create the values fileDirect link to heading(create-the-values-file)

Every procedure on this page uses this file. Replace `<storage-class>` with a storage class in your cluster.

The `helm.sh/resource-policy: keep` annotation keeps the cluster and its volumes if you uninstall the Helm release. The `initdb` settings apply only when CNPG creates a new cluster. The `database`, `owner`, and `secret` settings stop CNPG from creating a separate `app` database and user.

## Install a new clusterDirect link to heading(install-a-new-cluster)

Use this procedure for a new Harness installation that has no existing PostgreSQL data.

1

**Create the superuser secret.** Create the secret in the database namespace and in the Harness namespace. A secret can be read only from its own namespace: CNPG reads it in `cnpg-system`, and the Harness pods read it in the Harness namespace.

2

**Install the cluster.**

The primary is available at `harness-pg-rw.cnpg-system.svc.cluster.local:5432`.

3

Go to to point Harness at the new cluster.

## Migrate an existing PostgreSQL databaseDirect link to heading(migrate-an-existing-postgresql-database)

Use this procedure to move the PostgreSQL database that ships with Harness to CNPG. The new cluster starts as a streaming replica of your current database, so downtime is limited to the cutover.

**Allow replication on the current database.** Add these values to your Harness release, then run `helm upgrade`. This restarts the bundled PostgreSQL once.

Replace `<pod-cidr>` with the pod CIDR of your cluster. Set `wal_keep_size` to at least the amount of WAL written while the copy runs.

**Create the secrets.** The copy uses the existing `postgres` secret to connect to the current database.

**Start the replica cluster.** Create the migration values, then install the cluster.

Wait for `Cluster in healthy state`. All databases, roles, and `pg_cron` jobs are copied.

4

**Stop Harness and confirm the new cluster is caught up.** Scale Harness down, then compare the write positions.

The second value must be equal to or higher than the first.

5

**Promote the new cluster.** Promotion detaches the new cluster from the old database and cannot be undone.

The result must be `f`. Then upgrade Helm with the standard values, which adds the second instance.

**Do not reuse the migration values**

Never run `helm upgrade` with `pg-migrate.yaml` after promotion. It turns the replica setting back on.

6

Go to , then scale Harness up. Keep the old PostgreSQL volume until you verify the new cluster and take a backup.

## Connect Harness to PostgreSQLDirect link to heading(connect-harness-to-postgresql)

Add these values to your Harness release, then run `helm upgrade`.

**Remove the bundled PostgreSQL after the cutover**

Setting `installed: false` removes the bundled PostgreSQL from the Harness release. When you migrate, apply this value only after the cutover. The old volume, `data-postgres-0`, is kept.

## Enable backupsDirect link to heading(enable-backups)

CNPG archives WAL files continuously to object storage. It takes base backups as daily volume snapshots from the replica. Together they let you restore to any point in time.

**The Helm chart does not support volume snapshots yet**

The `cluster` chart cannot render `spec.backup.volumeSnapshot` or `bootstrap.recovery.volumeSnapshots`. Go to [cloudnative-pg/charts issue 900](https://github.com/cloudnative-pg/charts/issues/900) to follow the request.

Until the chart supports them, add the snapshot settings with the commands in this section and in . Helm keeps the added fields on later upgrades.

### Check volume snapshot requirementsDirect link to heading(check-volume-snapshot-requirements)

Base backups are volume snapshots, so the cluster must support them. Check the following before you continue.
- **CSI driver:** A CSI driver that supports snapshots. On GKE, this is the Persistent Disk CSI driver, `pd.csi.storage.gke.io`, and the PostgreSQL volumes must use a storage class that it backs, such as `standard-rwo`.
- **Snapshot components:** The `VolumeSnapshot`, `VolumeSnapshotContent`, and `VolumeSnapshotClass` custom resource definitions, and the snapshot controller.
- **Snapshot class:** A `VolumeSnapshotClass` for the CSI driver.

If you do not have a snapshot class, create one.

**Plan for a regional failure**

Set `storage-locations` to a multi-region, such as `us`, so the snapshots stay available if the region of the cluster fails. A dual-region bucket protects only the WAL archive.

With `deletionPolicy: Delete`, deleting a `VolumeSnapshot` also deletes the Google Cloud snapshot. Deleting the namespace deletes the snapshots too.

Go to [Volume snapshots on GKE](https://cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/volume-snapshots) to review the GKE requirements.

### Set up backupsDirect link to heading(set-up-backups)

**Create a bucket and grant the cluster access.** The Kubernetes service account has the same name as the cluster, `harness-pg`.

Use a dual-region bucket if possible, so the WAL archive survives the failure of a region. For example, use `nam4` for the United States or `eur4` for Europe. Go to [Bucket locations](https://cloud.google.com/storage/docs/locations) to choose a location.

This procedure uses GKE Workload Identity.

Go to [Object stores](https://cloudnative-pg.io/plugin-barman-cloud/docs/object_stores/) to review other authentication options.

**Add the snapshot settings to the cluster.** Replace `<snapshot-class>` with your `VolumeSnapshotClass`.

Go to [Volume snapshot backups](https://cloudnative-pg.io/docs/1.30/appendixes/backup_volumesnapshot) to review these settings.

**Create the backup values.** The schedule runs daily at 02:00. The six fields start with seconds.

**Apply the backup values.** The plugin adds a sidecar container, so the instances restart one after the other. Run this step outside peak hours.

**Verify the backup.**

The first backup shows `completed`, the snapshot shows `READYTOUSE true`, and `ContinuousArchiving` is `True`.

**Clean up old backups**

CNPG never deletes old snapshots. Delete old `Backup` objects to remove their snapshots, and add a lifecycle rule to the bucket to expire old WAL files.

## Restore from a backupDirect link to heading(restore-from-a-backup)

A restore always creates a new cluster, named `harness-pg-restored` in this procedure. The running cluster is not changed. CNPG restores the snapshot, then replays WAL files up to the point in time that you choose.

**Use a new cluster name**

Never render or apply a restore with the name of the running cluster. The restore overwrites the live objects.

**Choose the snapshot.** The restored cluster must archive to a new, empty path.

**Give the new cluster access to the bucket.** Its service account is `harness-pg-restored`.

**Create the restore values.** Leave `pitrTarget.time` blank to replay all archived WAL files up to the latest point. To recover to an earlier moment, set the time in UTC, for example `2026-10-19T12:00:00Z`. The time must be after the snapshot was taken.

**Render the manifest with the snapshot settings.** Replace `<snapshot-class>`. The render also points the recovery at the existing `harness-pg-superuser` secret. Without it, CNPG generates a random password for the `postgres` owner and replaces the real one.

**Apply the manifest.** Create the object stores first, then the cluster.

**Apply the object stores first**

If CNPG creates the cluster before its object stores, the cluster can stay in `BootstrapPending`. Go to [cloudnative-pg issue 11618](https://github.com/cloudnative-pg/cloudnative-pg/issues/11618) to follow the fix.

**Verify the recovery.**

`pg_is_in_recovery()` must return `f`, which means recovery finished and the cluster is promoted. The timeline is higher than the timeline of the source cluster. Check your data at the recovery point.

7

**Hand the cluster to Helm.** This creates the scheduled backups for the restored cluster.

Point Harness at `harness-pg-restored-rw.cnpg-system.svc.cluster.local` when you are ready to use the restored cluster.

## TroubleshootingDirect link to heading(troubleshooting)

The restored cluster stays in BootstrapPending

The cluster was created before its object stores. Apply the `ObjectStore` objects first, wait a few seconds, then apply the rest of the manifest.

ContinuousArchiving is False with a 403 error on Google Cloud Storage

The service account of the cluster needs both `roles/storage.objectAdmin` and `roles/storage.legacyBucketReader` on the bucket. The first WAL archive checks the bucket, which requires `storage.buckets.get`. The restored cluster has its own service account, so grant the roles to `harness-pg-restored` as well.

The restore fails with "Expected empty archive"

A new cluster must archive to an empty path. Set `NEWPATH` to a path that does not exist in the bucket, or delete the contents of the old path of a previous test restore.

## Next stepsDirect link to heading(next-steps)

[Configure external databases](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/configure-external-databases.md)

| [Previous External self-managed PostgreSQL](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/postgresql/use-an-external-postgres-database.md) | [Next Redis](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/redis.md) |

Last updated 1 month ago

Was this helpful?
```bash
helm repo add cnpg https://cloudnative-pg.github.io/charts
helm upgrade --install cnpg cnpg/cloudnative-pg -n cnpg-system --create-namespace
```
```bash
helm upgrade --install plugin-barman-cloud cnpg/plugin-barman-cloud -n cnpg-system
```
pg-values.yaml

```
type: postgresql
version:
 postgresql: "16"
fullnameOverride: harness-pg

cluster:
 instances: 2
 annotations:
  helm.sh/resource-policy: keep
 imageName: docker.io/harnesssecure/cnpg-postgres:16.14-bookworm
 storage:
  size: 100Gi
  storageClass: <storage-class>
 enableSuperuserAccess: true
 superuserSecret: harness-pg-superuser
 resources:
  requests: { cpu: "2", memory: 4Gi }
  limits: { cpu: "2", memory: 4Gi }
 postgresql:
  shared_preload_libraries: [pgaudit, pg_cron]
  parameters:
   max_connections: "200"
   max_wal_senders: "16"
   shared_buffers: "1GB"
   wal_level: "logical"
   max_slot_wal_keep_size: "10GB"
   cron.database_name: "postgres"
   cron.use_background_workers: "on"
   pgaudit.log_catalog: "off"
   archive_timeout: "300"
 affinity:
  topologyKey: topology.kubernetes.io/zone
 enablePDB: true
 monitoring:
  enabled: false
 initdb:
  database: postgres
  owner: postgres
  secret:
   name: harness-pg-superuser
  postInitSQL:
   - CREATE EXTENSION IF NOT EXISTS pg_cron
   - CREATE DATABASE harness OWNER postgres
   - CREATE DATABASE harnessti OWNER postgres
   - CREATE DATABASE harness_gitops OWNER postgres
   - SELECT cron.schedule_in_database('harness_partman_run_maintenance', '0 1 * * *', 'select partman.run_maintenance()', 'harness')
   - SELECT cron.schedule_in_database('harnessti_partman_run_maintenance', '0 1 * * *', 'select partman.run_maintenance()', 'harnessti')
   - SELECT cron.schedule_in_database('harness_gitops_partman_run_maintenance', '0 1 * * *', 'select partman.run_maintenance()', 'harness_gitops')

databases:
 - { name: harness, owner: postgres }
 - { name: harnessti, owner: postgres }
 - { name: harness_gitops, owner: postgres }
 - { name: harnesscf, owner: postgres }
 - { name: iro_db, owner: postgres }
```
```bash
kubectl -n cnpg-system create secret generic harness-pg-superuser \

 --type=kubernetes.io/basic-auth \

 --from-literal=username=postgres --from-literal=password='<password>'
kubectl -n <harness-namespace> create secret generic harness-pg-superuser \

 --from-literal=username=postgres --from-literal=password='<password>'
```
```bash
helm upgrade --install harness-pg cnpg/cluster --version 0.9.0 -n cnpg-system \

 -f pg-values.yaml
kubectl -n cnpg-system get cluster harness-pg
```
```
platform:
 bootstrap:
  database:
   postgresql:
    primary:
     pgHbaConfiguration: |-
      host  replication   postgres    <pod-cidr>      md5
     configuration: |-
      wal_keep_size = 8GB
```
```bash
PW="$(kubectl -n <harness-namespace> get secret postgres -o jsonpath='{.data.postgres-password}' | base64 -d)"
kubectl -n cnpg-system create secret generic postgres --from-literal=postgres-password="$PW"
kubectl -n cnpg-system create secret generic harness-pg-superuser \

 --from-literal=username=postgres --from-literal=password="$PW"
kubectl -n <harness-namespace> create secret generic harness-pg-superuser \

 --from-literal=username=postgres --from-literal=password="$PW"
unset PW
```
pg-migrate.yaml

```
mode: replica
cluster:
 instances: 1
replica:
 bootstrap:
  source: pg_basebackup
 origin:
  pg_basebackup:
   host: postgres.<harness-namespace>.svc.cluster.local
   port: 5432
   username: postgres
   database: postgres
   sslMode: prefer
   passwordSecret:
    create: false
    name: postgres
    key: postgres-password
```
-f pg-values.yaml -f pg-migrate.yaml
kubectl -n cnpg-system get cluster harness-pg -w
```
```bash
kubectl -n <harness-namespace> exec -it postgres-0 -- psql -U postgres -h 127.0.0.1 -Atc "select pg_current_wal_lsn();"
kubectl -n cnpg-system exec harness-pg-1 -c postgres -- psql -U postgres -Atc "select pg_last_wal_replay_lsn();"
```
```bash
kubectl -n cnpg-system patch cluster harness-pg --type merge -p '{"spec":{"replica":{"enabled":false}}}'
kubectl -n cnpg-system exec harness-pg-1 -c postgres -- psql -U postgres -Atc "select pg_is_in_recovery();"
```
```bash
helm upgrade harness-pg cnpg/cluster --version 0.9.0 -n cnpg-system \

-f pg-values.yaml
```
override-prod.yaml

```
global:
database:
postgres:
installed: false
hosts:
    - harness-pg-rw.cnpg-system.svc.cluster.local:5432
secretName: harness-pg-superuser
userKey: username
passwordKey: password
```
```
kubectl get crd volumesnapshots.snapshot.storage.k8s.io
kubectl get volumesnapshotclass
```
volumesnapshotclass.yaml

```
apiVersion: snapshot.storage.k8s.io/v1
kind: VolumeSnapshotClass
metadata:
name: <snapshot-class>
driver: pd.csi.storage.gke.io
deletionPolicy: Delete
parameters:
storage-locations: <region-or-multi-region>
```
```php
PROJECT=<project-id>
PROJECT_NUMBER=<project-number>
BUCKET=<bucket>
MEMBER="principal://iam.googleapis.com/projects/$PROJECT_NUMBER/locations/global/workloadIdentityPools/$PROJECT.svc.id.goog/subject/ns/cnpg-system/sa/harness-pg"

gcloud storage buckets create gs://$BUCKET --project $PROJECT \

--location <dual-region> --uniform-bucket-level-access
gcloud storage buckets add-iam-policy-binding gs://$BUCKET \

--role roles/storage.objectAdmin --member "$MEMBER"
gcloud storage buckets add-iam-policy-binding gs://$BUCKET \

--role roles/storage.legacyBucketReader --member "$MEMBER"
```
```bash
kubectl -n cnpg-system patch cluster harness-pg --type merge -p '{"spec":{"backup":{"volumeSnapshot":{
"className":"<snapshot-class>","snapshotOwnerReference":"backup","online":true,
"onlineConfiguration":{"immediateCheckpoint":true,"waitForArchive":true}}}}}'
```
pg-backup.yaml

```
backups:
enabled: true
method: plugin
pluginConfiguration:
name: barman-cloud.cloudnative-pg.io
target: prefer-standby
wal:
compression: gzip
encryption: ""
maxParallel: 2
data:
encryption: ""
provider: google
google:
bucket: <bucket>
path: /harness-pg/v1
gkeEnvironment: true
secret:
create: false
scheduledBackups:
  - name: daily-snapshot
schedule: "0 0 2 * * *"
backupOwnerReference: none
method: volumeSnapshot
```
 -f pg-values.yaml -f pg-backup.yaml
```
```bash
kubectl -n cnpg-system get backup,volumesnapshot
kubectl -n cnpg-system get cluster harness-pg \

 -o jsonpath='{.status.conditions[?(@.type=="ContinuousArchiving")].status}{"\n"}'
```
```bash
kubectl -n cnpg-system get volumesnapshot
export SNAP=<snapshot-name>
export NEWPATH=/harness-pg/v2
```
```php
MEMBER="principal://iam.googleapis.com/projects/$PROJECT_NUMBER/locations/global/workloadIdentityPools/$PROJECT.svc.id.goog/subject/ns/cnpg-system/sa/harness-pg-restored"
for ROLE in roles/storage.objectAdmin roles/storage.legacyBucketReader; do
 gcloud storage buckets add-iam-policy-binding gs://$BUCKET --role $ROLE --member "$MEMBER"
done
```
pg-restore.yaml

```
mode: recovery
fullnameOverride: harness-pg-restored
cluster:
 instances: 1
recovery:
 method: plugin
 pluginConfiguration:
  name: barman-cloud.cloudnative-pg.io
 clusterName: harness-pg
 pitrTarget:
  time: "" # example: 2026-10-19T12:00:00Z
 database: postgres
 owner: postgres
 provider: google
 google:
  bucket: <bucket>
  path: /harness-pg/v1
  gkeEnvironment: true
 secret:
  create: false
```
```bash
helm template harness-pg-restored cnpg/cluster --version 0.9.0 -n cnpg-system --skip-tests \

 -f pg-values.yaml -f pg-restore.yaml -f pg-backup.yaml \

 --set backups.google.path=$NEWPATH \
| yq '
  (select(.kind == "Cluster") | .spec.bootstrap.recovery.volumeSnapshots.storage) = {"name": strenv(SNAP), "kind": "VolumeSnapshot", "apiGroup": "snapshot.storage.k8s.io"}
 | (select(.kind == "Cluster") | .spec.bootstrap.recovery.secret.name) = "harness-pg-superuser"
 | (select(.kind == "Cluster") | .spec.backup.volumeSnapshot) = {"className": "<snapshot-class>", "snapshotOwnerReference": "backup", "online": true, "onlineConfiguration": {"immediateCheckpoint": true, "waitForArchive": true}}
 | select(.kind != "ScheduledBackup")' > restored.yaml
```
```bash
yq 'select(.kind == "ObjectStore")' restored.yaml | kubectl -n cnpg-system apply -f -
sleep 5
yq 'select(.kind != "ObjectStore")' restored.yaml | kubectl -n cnpg-system apply -f -
kubectl -n cnpg-system get cluster harness-pg-restored -w
```
```bash
kubectl -n cnpg-system exec harness-pg-restored-1 -c postgres -- psql -U postgres -Atc "select pg_is_in_recovery();"
kubectl -n cnpg-system exec harness-pg-restored-1 -c postgres -- psql -U postgres -Atc "select timeline_id from pg_control_checkpoint();"
```
```
kubectl -n cnpg-system annotate cluster harness-pg-restored \

 meta.helm.sh/release-name=harness-pg-restored meta.helm.sh/release-namespace=cnpg-system --overwrite
kubectl -n cnpg-system annotate configmap harness-pg-restored-monitoring-logical-replication \

 meta.helm.sh/release-name=harness-pg-restored meta.helm.sh/release-namespace=cnpg-system --overwrite

helm upgrade --install harness-pg-restored cnpg/cluster --version 0.9.0 -n cnpg-system \

 --set fullnameOverride=harness-pg-restored --set backups.google.path=$NEWPATH \

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use [CloudNativePG](https://cloudnative-pg.io/) \(CNPG\) to run the Harness Self-Managed Enterprise Edition PostgreSQL database as a highly available cluster on Kubernetes. CNPG handles failover, replication, backups, and point-in-time recovery.

This page uses the community `cluster` Helm chart. Go to [Use an external self-managed PostgreSQL database with your installation](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/postgresql/use-an-external-postgres-database.md) if you run PostgreSQL on virtual machines instead.

**Tested on Google Cloud only**

Harness tested this CNPG installation on Google Cloud \(GKE and Google Cloud Storage\), and the steps on this page are for that platform. To install on another cloud provider, go to the [CloudNativePG documentation](https://cloudnative-pg.io/documentation/current/) and the [Barman Cloud plugin object store documentation](https://cloudnative-pg.io/plugin-barman-cloud/docs/object_stores/) for your provider.