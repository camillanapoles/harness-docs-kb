---
title: "helm-infrastructure"
path: /continuous-delivery/new-experience/use-deployments/helm-deployments/helm-infrastructure.md
depth: 4
in_degree: 13
out_degree: 4
images_b64: 0
---
### Create an environmentDirect link to heading(create-an-environment)
1. Go to **Deployments**, expand the drop-down, and select **Environments**.
2. Select **\+ New Environment**.
3. Enter a name and select an environment type: **Pre-Production** or **Production**. The type affects governance policies and deployment dashboards.
4. Select **Save**.

Harness opens the environment detail page with three tabs: **Configuration**, **Infrastructure Definitions**, and **References**.
* * *

### Create an infrastructure definitionDirect link to heading(create-an-infrastructure-definition)

Infrastructure definitions live inside an environment. Each definition links the environment to a specific cluster and namespace.
1. Open the environment and select the **Infrastructure Definitions** tab.
2. Select **\+ Create Infrastructure**.
3. In the first dialog, select **Native Helm**.
4. Select the infrastructure type that matches your cluster provider \(the sections below cover each type\).
5. Enter a name; Harness auto-suggests one, and you can change both the name and ID.
6. Under **Storage**, choose **Inline** or a Git repository.
7. Fill in the **Cluster Details** under **Provisioner Configuration**.
8. Configure **Simultaneous deployments** and **Scope to Specific Services** as needed.
9. Select **Save**.

#### KubernetesDirect link to heading(kubernetes)

Use this type to connect directly to any Kubernetes cluster using a Kubernetes cluster connector.

Field

Required

Description

**Connector**

Yes

A Harness Kubernetes cluster connector.

**Namespace**

The namespace to deploy the Helm release into, for example `default`. Supports expressions and runtime input.

**Release Name**

No

Defaults to `release-<+INFRA_KEY_SHORT_ID>`. Harness uses this name to track the release state in the cluster.

**DELEGATE-BASED CREDENTIALS**

If your delegate runs inside the target cluster, configure the connector to use **Inherit from Delegate**. The delegate already has the service account permissions it needs.

#### Google Kubernetes EngineDirect link to heading(google-kubernetes-engine)

Use this type to connect to GKE clusters via a GCP connector.

A Harness GCP connector.

**Project**

The GCP project that contains the cluster. When set, the **Cluster** dropdown lists only clusters in that project.

**Cluster**

The name of the target GKE cluster. Supports runtime input.

The namespace to deploy the Helm release into. Supports expressions and runtime input.

Defaults to `release-<+INFRA_KEY_SHORT_ID>`.

**GCP WORKLOAD IDENTITY**

If the delegate runs on a GKE cluster with Workload Identity enabled and the GCP connector is set to inherit credentials from the delegate, Harness uses Workload Identity automatically.

#### Microsoft AzureDirect link to heading(microsoft-azure)

Use this type to connect to AKS clusters via an Azure connector.

A Harness Azure connector.

**Subscription ID**

The Azure subscription that contains the AKS cluster.

**Resource Group**

The resource group that contains the AKS cluster.

The name of the target AKS cluster. Supports runtime input.

The namespace to deploy the Helm release into.

#### Elastic Kubernetes ServiceDirect link to heading(elastic-kubernetes-service)

Use this type to connect to EKS clusters via an AWS connector. Harness uses `aws-iam-authenticator` to generate the kubeconfig.

A Harness AWS connector.

The EKS cluster in the format `<region>/<cluster-name>`, for example `ap-south-1/my-cluster`. Supports runtime input.

#### RancherDirect link to heading(rancher)

Use this type to connect to Rancher-managed clusters. You need the Rancher endpoint URL and a bearer token. The Rancher account associated with the token must have the **Cluster Owner** role or a global permission that enables cluster administration.

A Harness Rancher connector.

The name of the target Rancher-managed cluster. Supports runtime input.

The namespace to deploy the Helm release into. Supports runtime input.
* * *

### Namespace and release nameDirect link to heading(namespace-and-release-name)

You can reference the infrastructure definition's namespace in your Helm chart values:
- CEL: `${{infra.namespace}}`
- JEXL: `<+infra.namespace>`

This lets you write charts that work across environments without hardcoding a namespace.

The **Release Name** defaults to `release-<+INFRA_KEY_SHORT_ID>`. Harness uses this name to track the Helm release in the cluster and to look up release history for rollbacks. The name must be unique within the cluster namespace and must start with an alphabetic character \(Kubernetes RFC-1035 requirement, hence the `release-` prefix\).
* * *

### Simultaneous deploymentsDirect link to heading(simultaneous-deployments)

By default, Harness queues deployments to the same infrastructure definition to prevent conflicts; the UI shows **Simultaneous deployments: False**. Set this to **True** on the infrastructure definition to allow concurrent deployments to the same target.
* * *

### Scope to specific servicesDirect link to heading(scope-to-specific-services)

By default, an infrastructure definition is available to any service in the environment. Enable **Scope to Specific Services** to limit the infrastructure definition so it only appears when deploying a specific set of services. This prevents teams from accidentally targeting the wrong infrastructure.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Helm services](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-services.md) to configure the chart source and artifact sources for your service.
- Go to [Basic deployment](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic.md) for a single-phase Helm upgrade.
- Go to [Canary deployment](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic/canary.md) for a staged rollout with canary release.
- Go to [Blue-green deployment](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic/blue-green.md) for stage/production swap and rollback.

| [Previous Helm services](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-services.md) | [Next Deployment Strategies](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An infrastructure definition links a Harness environment to the Kubernetes cluster where Harness runs Helm deployments. You create both at **Deployments > Environments** and reuse them across pipelines and stages.