---
title: "Loop through the policies and service accounts"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/install-in-openshift.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
# Loop through the policies and service accounts
for policy in "${policies[@]}"; do
for account in "${service_accounts[@]}"; do
./oc adm policy add-scc-to-user -z $account -n harness $policy
done
done
```
```
oc expose service harness-ingress-controller
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic explains how to use Helm to install the Harness Self-Managed Enterprise Edition in an OpenShift environment. [Red Hat OpenShift](https://www.redhat.com/en/technologies/cloud-computing/openshift) is a cloud-based platform that utilizes Kubernetes to assist developers in the building of applications. It provides automated installation, upgrades, and life cycle management of the container stack, which includes the operating system, Kubernetes, cluster services, and applications. This can be done on any cloud platform.

This feature is currently in . Harness has tested and verified OpenShift version 4.13.x.

### Before you beginDirect link to heading(before-you-begin)

Have `helm` and the OpenShift `oc` CLI configured for your cluster before you install.

#### Install Self-Managed Enterprise Edition using HelmDirect link to heading(install-self-managed-enterprise-edition-using-helm)

Run the following to install Harness Self-Managed Enterprise Edition using Helm.

```bash
helm install harness harness/harness -n NS -f override-demo.yaml
```
#### Add service accounts to the allowlistDirect link to heading(add-service-accounts-to-the-allowlist)

After installing Harness through Helm charts, to use OpenShift clusters, you must run additional commands to add security contexts to specific service accounts. Similar to how RBAC resources control user access, administrators can use Security Context Constraints \(SCCs\) to manage permissions for pods. These permissions include the actions that a pod can perform and the resources it can access.

SCCs can define a set of conditions that a pod must meet to be accepted into the system. In this specific use case, we need to escalate privileges for certain service accounts by configuring specific SCCs.

Service accounts:
- `default`
- `postgres`
- `harness-looker`
- `harness-default`
- `minio`
- `mongodb-replicaset-chart`
- `harness-timescaledb`
- `harness-serviceaccount`
- `chaos-linux-ifc-sa`
- `chaos-linux-ifs-sa`
- `chaos-machine-ifc-sa`
- `chaos-machine-ifs-sa`
- `timescaledb-backup-minio`
- `harness-manager`
- `ng-manager`
- `template-service`

SCCs:
- `anyuid`
- `hostnetwork`
- `hostnetwork-v2`
- `hostmount-anyuid`
- `nonroot-v2`

#### Assign the Nginx ingress controllerDirect link to heading(assign-the-nginx-ingress-controller)

By default, when Harness assigns the `loadBalancerIp` to the ingress-controller's `LoadBalancerService` in OpenShift, the IP is not assigned directly. Run the following to expose the ingress-controller service through the OpenShift client tool.

### TroubleshootingDirect link to heading(troubleshooting)

Below are troubleshooting steps for two common issues you might encounter in your OpenShift environment.
- If pods do not load after the Helm installation, find the service account used by the corresponding service in its deployment. Check the OpenShift cluster UI logs and escalate the necessary service account privileges.
- If you receive an ingress 404 default backend, check the ingress configuration in the override file of your service.

| [Previous Install in an air-gapped environment](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/install-in-an-air-gapped-environment.md) | [Next Uninstall the Helm chart](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/uninstall-helm-chart.md) |

Last updated 1 month ago

Was this helpful?
```
policies=("anyuid" "hostnetwork" "hostnetwork-v2" "hostmount-anyuid" "nonroot-v2" "anyuid")
service_accounts=("harness-platform-service" "default" "postgres" "harness-looker" "harness-default" "minio" "mongodb-replicaset-chart" "harness-timescaledb" "harness-serviceaccount" "chaos-linux-ifc-sa" "chaos-linux-ifs-sa" "chaos-machine-ifc-sa" "chaos-machine-ifs-sa" "timescaledb-backup-minio" "harness-manager" "ng-manager" "template-service")