---
title: "If needed, switch context"
path: /internal-developer-portal/use-idp/software-catalog/tutorials/migrate-catalog-scripts/kubernetes-scripts.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
# If needed, switch context
kubectl config use-context <your-context>
```
```
HARNESS_API_KEY = '<harness-api-key>'
HARNESS_ACCOUNT_ID = '<harness-account-id>'
ORG_IDENTIFIER = '<harness-org-id>'
PROJECT_IDENTIFIER = '<harness-project-id>'
CONNECTOR_REF = '<harness-git-connector-ref>'
CENTRAL_REPO = '<name-of-central-repo-to-store-yamls>'
GITHUB_TOKEN = '<github-token>'
GITHUB_ORG = '<github-org-name>'
```
```bash
python3 kubernetes-harness-idp-catalog-sync.py --namespace <namespace-name> --analyze-dependencies
```
```
# Initialize API client
v1 = client.CoreV1Api()
apps_v1 = client.AppsV1Api()
```
```
# Check if deployment labels match service selector
if service_selector and all(deployment_labels.get(k) == v
for k, v in service_selector.items() if k in deployment_labels):
implementing_deployments.append(resource["name"])
```
```
# Look for service name in environment variables
if service_name.lower() in env_value.lower():
dependencies.append({
"name": service_name,
"identifier": service_id,
"type": "Service"
})
```
```
# Generate a unique Harness identifier based on resource metadata
name = f"{resource_namespace}_{resource_kind}_{resource_name}".lower()
```
```
metadata:
description: "Kubernetes {resource['kind']} {resource['name']} in namespace {resource['namespace']}"
tags:
  - kubernetes
  - auto-onboarded
  - {resource['namespace']}
  - {resource['kind'].lower()}
```
```
# Add dependsOn section as a proper array
idp_yaml += '\n dependsOn:'
for dep in dependencies:
idp_yaml += f'\n - Component:{dep["name"]}'
```
```
file_path = f"{resource['namespace']}/{resource['kind'].lower()}/{resource['name']}/idp.yaml"
```
```
# Check if file exists and get its SHA
file_sha = None
try:
check_response = requests.get(url, headers=GITHUB_HEADERS)
if check_response.status_code == 200:
file_sha = check_response.json()["sha"]
```
```
harness_url = (
f"https://qa.harness.io/v1/entities"
f"?convert=false&dry_run=false"
f"&orgIdentifier={ORG_IDENTIFIER}&projectIdentifier={PROJECT_IDENTIFIER}"
)
```
```
# If entity already exists, try with operationMode=UPSERT
if response.status_code == 400 and ("already exists" in response.text.lower()):
print("Trying with UPSERT mode...")

# Try with UPSERT mode
upsert_url = (
f"https://qa.harness.io/v1/entities"
f"?convert=false&dry_run=false&operationMode=UPSERT"
f"&orgIdentifier={ORG_IDENTIFIER}&projectIdentifier={PROJECT_IDENTIFIER}"
)
```
```
central-repo/
├── <namespace>/
│ ├── deployment/
│ │ └── my-deployment/idp.yaml
│ └── service/
│ └── my-service/idp.yaml
```
```csharp
apiVersion: harness.io/v1
kind: component
orgIdentifier: default
projectIdentifier: sd2
type: Service
identifier: default_deployment_myapp
name: "myapp"
owner: group:account/IDP_Test
spec:
dependsOn:
  - Component:my-service  # automatically detected
lifecycle: production
type: kubernetes
subtype: Deployment
metadata:
description: "Kubernetes Deployment myapp in namespace default"
tags:
  - kubernetes
  - auto-onboarded
  - default
  - deployment
```
```
https://api.github.com/orgs/{GITHUB_ORG}/repos
```
```
https://api.github.com/users/{GITHUB_ORG}/repos
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In modern cloud-native environments, applications run across dozens of Kubernetes namespaces, each hosting multiple Deployments, Services, and other resources. Manually onboarding these Kubernetes workloads into the Harness Software Catalog quickly becomes error-prone and unsustainable.

This script helps you discover and add your Kubernetes resources to the Harness Internal Developer Portal catalog automatically. It is especially useful when you have many Kubernetes resources across multiple namespaces that would be time-consuming to add manually.

The script follows a comprehensive workflow:
1. Scans your Kubernetes cluster and finds all your resources
2. Generates IDP-compatible YAML files for each resource
3. Commits these files to a central Git repository \(GitHub\)
4. Registers them with Harness IDP through the Entities API

This workflow ensures you have version control for all your catalog entities and can track changes over time.

By automatically analyzing Deployments, Services, and their interdependencies, the script ensures the catalog reflects a near real-time view of your cluster without requiring manual intervention.

#### Script sourceDirect link to heading(script-source)

[Source Code](https://github.com/harness-community/idp-samples/blob/main/IDP-2.0-Samples/catalog-scripts/kubernetes-harness-idp-catalog-sync.py)

```bash
curl -o kubernetes-harness-idp-catalog-sync.py https://raw.githubusercontent.com/harness-community/idp-samples/refs/heads/main/IDP-2.0-Samples/catalog-scripts/kubernetes-harness-idp-catalog-sync.py
```
#### Before you beginDirect link to heading(before-you-begin)

**Local environment**

This script is designed to run on your local machine or in a CI/CD pipeline with access to both your Kubernetes cluster and GitHub. You will need:
- [Python 3](https://www.python.org/downloads/) with the following libraries installed:
 ```
 pip install requests python-dotenv kubernetes
 ```csharp
**Kubernetes access**
- Access to your Kubernetes cluster via properly configured `kubectl` and kubeconfig
- Permissions to list and get deployments, services, and other resources
- For local use, make sure you are connected to the right cluster context:
- A `.env` file configured with the following environment variables:

> `HARNESS_API_KEY` must have write access to IDP entities. `GITHUB_TOKEN` requires `repo` and `read:org` scopes. `CONNECTOR_REF` is the Git connector reference in Harness pointing to your `CENTRAL_REPO`.

#### ExecutionDirect link to heading(execution)

Run the script with namespace and dependency analysis flags:

Options:
- `--namespace` \(optional\): Limit discovery to a specific namespace. Defaults to all namespaces.
- `--resource-kind` \(optional\): Filter by resource type \(`Deployment`, `Service`, `Pod`\). Defaults to Deployments and Services.
- `--analyze-dependencies` \(flag\): Enables detection of service-to-deployment dependencies based on selectors and environment variables.

#### What the script doesDirect link to heading(what-the-script-does)

The script performs the following actions:
1. Connects to your Kubernetes cluster using kubeconfig
2. Discovers Deployments, Services \(and optionally Pods\)
3. Generates Harness-compatible `idp.yaml` for each resource
4. Pushes each YAML file into a GitHub central repo at a structured path
5. Registers the entity in Harness IDP via the Entities API

**Resource discovery logic**

The script intelligently discovers Kubernetes resources using the official Kubernetes Python client:

It uses different API methods based on resource types and filters:
- For Deployments: `apps_v1.list_namespaced_deployment()` or `apps_v1.list_deployment_for_all_namespaces()`
- For Services: `v1.list_namespaced_service()` or `v1.list_service_for_all_namespaces()`

Each resource is extracted with its complete metadata including:
- Name, namespace, kind
- Labels and selectors
- Environment variables \(for Deployments\)

**Dependency detection mechanism**

The script employs two sophisticated methods to detect dependencies between resources:
1. **Service-to-Deployment Mapping**:
  This identifies which Deployments implement each Service by comparing Service selectors with Deployment labels.
2. **Environment Variable Analysis**:
  This detects when one resource references another via environment variables, revealing implicit dependencies.

**YAML generation and entity creation**

The script dynamically generates Harness-compatible entity definitions with these key features:
1. **Deterministic Identifiers**:
  Creates stable, consistent identifiers using namespace, kind, and name.
2. **Rich Metadata**:
  Includes descriptive information and automatic tagging.
3. **Dependency Relationships**:
  Maps the discovered dependencies into Harness relationship format.

**GitHub integration**

The script interfaces with GitHub's API to store entity definitions:
1. **Path Organization**:
  Creates a logical folder structure based on Kubernetes hierarchy.
2. **Smart File Operations**:
  Checks if files already exist before creating or updating them.

**Harness catalog registration**

The script registers entities with Harness using the Entities API:
1. **API Integration**:
2. **Intelligent Retries**:
  The script automatically retries with UPSERT mode if entities already exist.

#### Output structureDirect link to heading(output-structure)

The GitHub repo will store files in the following format:

Each YAML will look like:

#### Logs & troubleshootingDirect link to heading(logs-and-troubleshooting)

Use the following logs and checks to troubleshoot a run:
- Logs are printed to stdout for each resource:
 - Discovery status \(`Found N resources`\)
 - Entity creation \(`✓ Registered in Harness successfully`\)
 - Dependency detection \(`Detected dependency: ...`\)
- Failures include Harness API error codes and response details.
- If entity already exists, the script automatically retries with **UPSERT** mode.
- If running on a personal GitHub account instead of an org, change the GitHub API call from:

to:

| [Previous Import from Bitbucket](../../../../../internal-developer-portal/use-idp/software-catalog/tutorials/migrate-catalog-scripts/bitbucket-scripts.md) | [Next Catalog Entity Reference](../../../../../internal-developer-portal/use-idp/software-catalog/tutorials/entity-ref.md) |

Last updated 2 months ago

Was this helpful?
```
kubectl config current-context