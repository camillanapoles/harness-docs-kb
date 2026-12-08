---
title: "authentication"
path: /resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md
depth: 4
in_degree: 10
out_degree: 5
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure is installed. For Workload Identity, it runs on a GKE Standard cluster. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one.
- **Chaos service account:** You know the namespace and the service account the chaos runner uses, set in **Use this Service Account**. Go to [Infrastructure settings](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/infrastructure-settings.md) to find it.
- **Google Cloud access:** You can create service accounts and grant IAM roles in the target project. You have the Google Cloud CLI installed.
* * *

## Service account keyDirect link to heading(service-account-key)

Store a service account key as a Harness file secret and reference it on the fault.

1

**Create the service account and its key**

```bash
gcloud config set project <PROJECT_ID>
gcloud iam service-accounts create <GSA_NAME>
gcloud iam service-accounts keys create <key-file>.json \

 --iam-account <GSA_NAME>@<PROJECT_ID>.iam.gserviceaccount.com
```
Grant the service account the fault permissions. Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the role.

2

**Upload the key as a file secret**

In Harness, go to **Project Settings** > **Secrets** > **New Secret** > **File**, and upload the JSON key file. Go to [Add and reference file secrets](../../../../harness-platform/use-harness-platform/secrets/add-file-secrets.md) for the details.

3

**Reference the secret on the fault**

When you add the fault to an experiment in Chaos Studio, set `GCP_AUTHENTICATION_SECRET` to the secret identifier.
* * *

## Workload identityDirect link to heading(workload-identity)

Workload Identity binds the chaos service account to a Google service account, so chaos pods get short-lived Google credentials without a stored key. Go to [Workload Identity Federation for GKE](https://cloud.google.com/kubernetes-engine/docs/how-to/workload-identity) in the Google Cloud documentation for background.

**Enable Workload Identity on the cluster and node pools**

Enable it on the cluster, then on each node pool where chaos pods run:

For a zonal cluster, use `--zone=<COMPUTE_ZONE>` instead of `--region`.

**Create the Google service account and grant its role**

Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the role to grant.

**Allow the chaos service account to impersonate it**

4

**Annotate the chaos service account**

5

**Schedule chaos pods on Workload Identity nodes**

Chaos pods receive the credential only on nodes that run the GKE metadata server. Add a node selector to the chaos infrastructure:
1. Go to **Resilience Testing** > **Project Settings**, then select **Resilience Test Infrastructures** under **Resilience Testing Settings**.
2. Select the **Kubernetes \(Harness Infrastructure\)** tab.
3. Select the **More** icon on the row for the infrastructure that runs your GCP faults, then select **Edit**.
4. On the **Overview** tab, scroll the **Settings** panel to **Topology**.
5. Enable **Add NodeSelector in RT Infrastructure deployment**.
6. Select **Add Row**, then enter `iam.gke.io/gke-metadata-server-enabled` as the key and `true` as the value.
7. Select **Save**.

Leave `GCP_AUTHENTICATION_SECRET` empty on faults that use Workload Identity.

### Workload identity removalDirect link to heading(workload-identity-removal)

To stop the chaos pods from using the Google service account, remove the binding and the annotation:

Cached tokens can stay valid for up to 30 minutes after you remove the binding.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A GCP fault with Workload Identity fails with "Permission iam.serviceAccounts.getAccessToken denied"

The chaos service account is not allowed to impersonate the Google service account. Check that the `roles/iam.workloadIdentityUser` binding names the namespace and service account the chaos runner uses, in the form `<PROJECT_ID>.svc.id.goog[<chaos-namespace>/<chaos-service-account>]`.

A GCP fault with Workload Identity authenticates as the node's service account

The chaos pod ran on a node without the GKE metadata server, so it received the Compute Engine default service account. Check that the node pool has `--workload-metadata=GKE_METADATA`, and that the infrastructure has the `iam.gke.io/gke-metadata-server-enabled` node selector.

A GCP fault with a file secret fails to parse the credentials

The secret holds something other than the JSON key file, such as a Kubernetes secret manifest or a base64-encoded copy. Upload the JSON key file that `gcloud iam service-accounts keys create` wrote, unchanged.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) to grant the permissions the faults use.
- Go to [GCP](../../../../resilience-testing/chaos-testing/chaos-faults/gcp.md) to choose a fault.

| [Previous GCP](../../../../resilience-testing/chaos-testing/chaos-faults/gcp.md) | [Next GCP Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) |

Last updated 12 days ago

Was this helpful?
```bash
gcloud container clusters update <CLUSTER_NAME> \

 --region=<COMPUTE_REGION> \

 --workload-pool=<PROJECT_ID>.svc.id.goog

gcloud container node-pools update <NODE_POOL_NAME> \

 --cluster=<CLUSTER_NAME> \

 --workload-metadata=GKE_METADATA
```
```bash
gcloud iam service-accounts create <GSA_NAME> --project=<GSA_PROJECT>

gcloud projects add-iam-policy-binding <PROJECT_ID> \

 --member "serviceAccount:<GSA_NAME>@<GSA_PROJECT>.iam.gserviceaccount.com" \

 --role "<ROLE_NAME>"
```
```bash
gcloud iam service-accounts add-iam-policy-binding <GSA_NAME>@<GSA_PROJECT>.iam.gserviceaccount.com \

 --role roles/iam.workloadIdentityUser \

 --member "serviceAccount:<PROJECT_ID>.svc.id.goog[<chaos-namespace>/<chaos-service-account>]"
```
```bash
kubectl annotate serviceaccount <chaos-service-account> \

 --namespace <chaos-namespace> \

 iam.gke.io/gcp-service-account=<GSA_NAME>@<GSA_PROJECT>.iam.gserviceaccount.com
```
```bash
gcloud iam service-accounts remove-iam-policy-binding <GSA_NAME>@<GSA_PROJECT>.iam.gserviceaccount.com \

 --namespace <chaos-namespace> iam.gke.io/gcp-service-account-
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GCP faults call the Google Cloud APIs as a Google service account you provide. Choose a method based on where the chaos infrastructure runs. Whichever you choose, the service account needs the permissions in [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md).

Method

When to use it

What you set on the fault

The chaos infrastructure runs outside GKE, or you want explicit credentials

`GCP_AUTHENTICATION_SECRET`

The chaos infrastructure runs on GKE. This is the recommended method.

Nothing; the chaos pods inherit the service account

Workload Identity is recommended on GKE because it stores no key. A service account key does not expire until you rotate or delete it, so a leaked key stays usable.