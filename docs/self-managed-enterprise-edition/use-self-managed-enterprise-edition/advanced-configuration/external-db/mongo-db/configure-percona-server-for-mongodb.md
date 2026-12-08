---
title: "Step 1: Get all secrets from the MongoDB namespace"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/mongo-db/configure-percona-server-for-mongodb.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
# Step 1: Get all secrets from the MongoDB namespace
kubectl get secret -n <MONGO-NAMESPACE>

# Step 2: View the specific MongoDB user secret in base64 format
kubectl get secret <MONGO-SECRET-NAME> -n <MONGO-NAMESPACE> -o yaml
```
```bash
kubectl get secret <MONGO-SECRET-NAME> -n <MONGO-NAMESPACE> -o yaml \
| sed 's/namespace: <MONGO-NAMESPACE>/namespace: <SMP-NAMESPACE>/' \
| kubectl apply -n <SMP-NAMESPACE> -f -
```
```
global:
database:
mongo:
extraArgs: "replicaSet=rs0&authSource=admin"
hosts:
    - "<RELEASE-NAME>-psmdb-db-rs0.<MONGODB-NAMESPACE>.svc.cluster.local:27017"
    - "<RELEASE-NAME>-psmdb-db-rs1.<MONGODB-NAMESPACE>.svc.cluster.local:27017"
    - "<RELEASE-NAME>-psmdb-db-rs2.<MONGODB-NAMESPACE>.svc.cluster.local:27017"
installed: false
protocol: mongodb
secretName: "<MONGODB-SECRET-NAME>"
userKey: "MONGODB_DATABASE_ADMIN_USER"
passwordKey: "MONGODB_DATABASE_ADMIN_PASSWORD"

platform:
access-control:
mongoHosts:
   - "<RELEASE-NAME>-psmdb-db-rs0.<MONGODB-NAMESPACE>.svc.cluster.local:27017"
   - "<RELEASE-NAME>-psmdb-db-rs1.<MONGODB-NAMESPACE>.svc.cluster.local:27017"
   - "<RELEASE-NAME>-psmdb-db-rs2.<MONGODB-NAMESPACE>.svc.cluster.local:27017"
```
```bash
helm upgrade <SMP-RELEASE> <SMP-CHART-PATH> \
--namespace <SMP-NAMESPACE> \
-f override-small.yaml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide explains how to deploy Percona Server for MongoDB \(PSMDB\) on Kubernetes using Helm charts and validate its integration with an external MongoDB client or platform by securely sharing secrets and configuring Helm values.

### Before you beginDirect link to heading(before-you-begin)

Have `helm` and `kubectl` access to your Kubernetes cluster before you deploy the PSMDB operator.

#### 1. Add & update Percona Helm repositoryDirect link to heading(id-1-add-and-update-percona-helm-repository)

```
helm repo add percona https://percona.github.io/percona-helm-charts/
helm repo update
```
For chart details and configuration options, refer to the official [Percona Helm Charts documentation](https://percona.github.io/percona-helm-charts/), specifically the [`psmdb-operator`](https://github.com/percona/percona-helm-charts/blob/main/charts/ps-operator/README.md) and [`psmdb-db`](https://github.com/percona/percona-helm-charts/blob/main/charts/psmdb-db/README.md) charts.

#### 2. Install the PSMDB OperatorDirect link to heading(id-2-install-the-psmdb-operator)

```bash
helm install <OPERATOR-RELEASE-NAME> percona/psmdb-operator \

--version 1.20.1 \

--namespace <MONGO-NAMESPACE>
```
This should give you output similar to:

```bash
NAME: <OPERATOR-RELEASE-NAME>
LAST DEPLOYED: Thu Jul 24 15:44:48 2025
NAMESPACE: <MONGO-NAMESPACE>
STATUS: deployed
REVISION: 1
TEST SUITE: None
NOTES:
1. Percona Operator for MongoDB is deployed.
See if the operator Pod is running:

kubectl get pods -l app.kubernetes.io/name=psmdb-operator --namespace <MONGO-NAMESPACE>

Check the operator logs if the Pod is not starting:

export POD=$(kubectl get pods -l app.kubernetes.io/name=psmdb-operator --namespace <MONGO-NAMESPACE> --output name)
kubectl logs $POD --namespace=<MONGO-NAMESPACE>
2. Deploy the database cluster from psmdb-db chart:

helm install <RELEASE-NAME> percona/psmdb-db --namespace=<MONGO-NAMESPACE>

Read more in our documentation: https://docs.percona.com/percona-operator-for-mongodb/
```
#### 3. Deploy MongoDB clusterDirect link to heading(id-3-deploy-mongodb-cluster)

Deploy a development-ready PSMDB cluster using the following command. This setup disables backups and sharding for simplicity:

Backups and sharding are disabled in this setup to simplify the deployment for development or testing environments, where data durability and scalability are not critical concerns.

For production environments, it is strongly recommended enabling both `backup.enabled=true` and `sharding.enabled=true` to ensure data protection and horizontal scaling.

#### 4. Retrieve MongoDB admin credentials and connect to the clusterDirect link to heading(id-4-retrieve-mongodb-admin-credentials-and-connect-to-the-cluster)

Use the admin credentials to verify that the MongoDB cluster is running correctly and can be accessed by external services.

Fetch the admin username and password from the Kubernetes secret:

Connect to the MongoDB cluster using the Percona client:

#### 5. Share MongoDB credentials with SMP namespaceDirect link to heading(id-5-share-mongodb-credentials-with-smp-namespace)

If your Harness SMP platform is running in a different namespace \(but within the same Kubernetes cluster\), follow these steps to copy the MongoDB user credentials:

Now, copy the MongoDB user secret to the SMP namespace:
- This method works when both SMP and MongoDB are deployed in the same Kubernetes cluster.
- If SMP is deployed in a different cluster, you will need to manually create the secret manifest and apply it in the SMP cluster.

#### 6. Update Helm values for external MongoDBDirect link to heading(id-6-update-helm-values-for-external-mongodb)

To connect Harness SMP with your deployed Percona MongoDB cluster, update your `override.yaml` file with the external MongoDB configuration as shown below.

#### 7. Apply configuration and upgrade SMPDirect link to heading(id-7-apply-configuration-and-upgrade-smp)

Use the following command to apply your configuration and upgrade your SMP instance:

### TroubleshootingDirect link to heading(troubleshooting)

If the PSMDB operator pod does not start, check the operator logs with `kubectl logs $POD --namespace=<MONGO-NAMESPACE>`. If Harness cannot connect to the external MongoDB cluster, confirm the copied secret exists in the SMP namespace and that the `hosts` entries in `override.yaml` match the PSMDB replica set service names exactly.

| [Previous External self-managed MongoDB](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/mongo-db/use-an-external-self-managed-mongodb.md) | [Next MinIO](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/minio.md) |

Last updated 1 month ago

Was this helpful?
```bash
helm install <RELEASE-NAME> percona/psmdb-db \

--set runUid=1001 \

--set "replsets.rs0.volumeSpec.pvc.resources.requests.storage=100Gi" \

--set backup.enabled=false \

--set sharding.enabled=false
```
```bash
ADMIN_USER=$(kubectl -n <MONGO-NAMESPACE> get secrets <RELEASE-NAME>-psmdb-db-secrets -o jsonpath="{.data.MONGODB_USER_ADMIN_USER}" | base64 --decode)
ADMIN_PASSWORD=$(kubectl -n <MONGO-NAMESPACE> get secrets <RELEASE-NAME>-psmdb-db-secrets -o jsonpath="{.data.MONGODB_USER_ADMIN_PASSWORD}" | base64 --decode)
```
```bash
kubectl run -i --rm --tty percona-client --image=percona/percona-server-mongodb:7.0 --restart=Never \
-- mongosh "mongodb+srv://${ADMIN_USER}:${ADMIN_PASSWORD}@<RELEASE-NAME>-psmdb-db-rs0.<MONGO-NAMESPACE>.svc.cluster.local/admin?replicaSet=rs0&ssl=false"
```
```