---
title: "Update using small profile"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-basic-configuration.md
depth: 2
in_degree: 2
out_degree: 3
images_b64: 0
---
# Update using small profile
helm upgrade -i <release-name> <path-to-directory>/ -n <harness-namespace> -f <custom-override.yaml> -f <override-*>.yaml
```
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Self-Managed Enterprise Edition \(SMP\) gives organizations complete control over their software delivery infrastructure. This guide walks you through the setup process, including enabling Resource Profiles and Modules, along with essential configuration steps.

SMP is deployed using Helm charts, with customizable options through YAML override files to help you get started quickly.

### Before you beginDirect link to heading(prerequisites)

Before starting this guide, make sure you have the following in place:
- A Kubernetes cluster \(EKS, GKE, or AKS\) with a configured Load Balancer IP or a DNS entry.
- Helm installed on your local machine.
- Command-line tools \(e.g., `eksctl`, `gcloud`, or `az`\) for AWS, Google Cloud, or Azure, respectively.
- `kubectl` configured with access to your Kubernetes cluster.
- A valid Harness license key.

To obtain a license, contact [Harness Support](mailto:support@harness.io).

### InstallationDirect link to heading(installation)

To install SMP, do the following:
1. Download the latest Helm chart from the [Harness GitHub Releases page](https://github.com/harness/helm-charts/releases?q=harness-0&expanded=true). Under the **Assets** section, locate and download the `harness-<release-version>.tgz` file.
2. Extract the Helm chart by unpacking the `.tgz` file into your desired directory.
3. Navigate to the extracted directory, open the `values.yaml` file, and update the following parameters.
```
global:
# Load balancer configuration
loadbalancerURL: "http://<YOUR-IP-ADDRESS-OR-HOST>"
ingress:
hosts:
     - <YOUR-IP-ADDRESS-OR-HOST>
     - envoy-gateway-proxy-envoy-gateway
ingressGatewayServiceUrl: "http://envoy-gateway-proxy-envoy-gateway"
gatewayAPI:
enabled: true
create: true
proxyService:
annotations: {}
platform:
envoy-gateway:
enabled: true
deployCRDsJob:
enabled: true
```
4. Create Namespace.
```
kubectl create ns <harness-namespace>
```
5. Install the chart.
If you are installing SMP for the first time, we recommend using the `override-small.yaml` file, which is optimized for minimal resource requirements to help you get started. Go to for details on the other available profiles.
```
helm install <release-name> ./<path-to-directory/> -n <harness-namespace> -f override-small.yaml
```
6. Check the pod status to ensure that SMP is up and running.
```
kubectl get pods -n <harness-namespace>
```
7. If all steps above have been completed successfully and the services are running, you can access the Harness SMP UI at:
```
http://<YOUR-IP-ADDRESS-OR-HOST>/auth/#/signup
```perl
### Module enablementDirect link to heading(module-enablement)

Modules are functionalities of the Harness Platform, each designed for a specific use. In the Self-Managed Platform \(SMP\), you can control which modules are active by updating the YAML.

The modules such as CI, CD, CCM, Chaos, etc. can be included or excluded by setting their values to `true` or `false` in the `values.yaml` file.

### LicensesDirect link to heading(licenses)

A license defines the level of access and usage limits for using different features or modules of the platform, such as CI, CD, CCM, etc. It determines what services are available, how many resources \(like developers or pipelines\) you can use, and for how long.

Harness Self-Managed Platform has two types of licenses:
- Next Generation \(NG\): To enable the Core Platform and its modules on SMP.
- Looker: To add analytics and dashboards features.

Make sure to contact [Harness Support](mailto:support@harness.io) to obtain the required licenses.

**NG License Configuration and Renewal**

To add or update your `NG` license, update in the `values.yaml` file.

**Looker License Configuration and Renewal**

To add or update your `looker` license, update in the `values.yaml` file.

Go to to verify activation and for details on Looker licensing in airgapped installations.

### Resource profilesDirect link to heading(resource-profiles)

The resource profiles are designed to support different deployment scales and workloads, with predefined allocations for CPU, memory, and storage.

**Available resource profiles**

**Profile**

**Concurrent Pipelines**

**Recommended Team Size**

**YAML File**

**Small**

Up to 50

Fewer than 50 users

`override-small.yaml`

**Medium**

Up to 200

50–200 users

`override-medium.yaml`

**Large**

Over 200

200\+ users

`override-large.yaml`

These resource profiles are included in the Harness [Helm chart](https://github.com/harness/helm-charts/releases?q=harness-0&expanded=true) once downloaded. The standard `override-<*>.yaml` files are designed for quick access and installation, but you can further customize them to suit your environment and specific use case.

#### Install and upgradeDirect link to heading(install-and-upgrades)

To install or upgrade SMP with your desired resource profile, select one of the predefined profiles mentioned above. Then, use the command below after updating the placeholders for `<release-name>`, `<harness-namespace>`, `<custom-override>` \(if applicable\), and a resource profile like `<override-*>`, based on your infrastructure.

### TroubleshootingDirect link to heading(troubleshooting)

If the install or upgrade fails or does not complete as expected, go to [Helm install failure](../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/helm-install-failure.md) to diagnose and resolve the issue.

| [Previous What's supported](../../self-managed-enterprise-edition/new-to-self-managed-enterprise-edition/smp-supported-platforms.md) | [Next Cloud Providers](../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/cloud-providers.md) |

Last updated 1 month ago

Was this helpful?
```
 global:
  # -- Enable to install Cloud Cost Management (CCM)
  ccm:
   enabled: false
  # -- Enable to install Continuous Deployment (CD)
  cd:
   enabled: false
  # -- Enable to install First Generation Harness Platform (disabled by default)
  chaos:
   enabled: false
  # -- Enable to install Continuous Integration (CI)
  ci:
   enabled: false
  # -- Enable to install Software Supply Chain Assurance (SSCA)
  ssca:
   enabled: false
  # -- Enable to install Database Devops (DB Devops)
  dbops:
   enabled: false
  # -- Enable to install Harness Code services (CODE)
  code:
   enabled: false
   # -- Enable to install Harness Infrastructure As Code Management (IACM)
  iacm:
   enabled: false
```
```
 global:
  license:
   ng: "your-ng-license-key"
```
```
  #Enable looker license in values.yaml
   looker:
    secrets:
     lookerLicenseKey: XXXXXXXXXXXXXXXXXXXX
```
```
```bash