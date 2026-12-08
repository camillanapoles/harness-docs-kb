---
title: "Inline service definition"
path: /harness-platform/new-experience/harness-pipelines/overview/overview/deploy/services.md
depth: 6
in_degree: 2
out_degree: 5
images_b64: 0
---
# Inline service definition
stages:
 - name: deploy
service:
name: my-web-app
deployment_type: kubernetes
artifacts:
primary:
type: docker
spec:
connector: docker-hub
image: my-org/web-app
tag: ${{ inputs.version }}
manifests:
    - type: k8s
spec:
store:
type: git
spec:
connector: github
paths:
         - k8s/deployment.yaml
         - k8s/service.yaml
steps:
   - run: echo "Deploying ${{ service.name }}"
```
service-ref.yaml

```
# pipeline-level service and environment
# NOTE: service and environment are also supported
# at the stage level.

pipeline:
service: my-web-app
environment: production
stages:
 - steps:
  - run: echo "Deploying service"
```
service-multiple.yaml

```
pipeline:
service:
items:
  - frontend-app
  - backend-api
  - worker-service
environment: staging
stages:
 - steps:
  - run: echo "Deploying ${{ service.name }}"
```
service-sequential.yaml

```
pipeline:
service:
sequential: true
items:
  - database-migration
  - backend-api
  - frontend-app
environment: production
stages:
 - steps:
  - run: echo "Deploying ${{ service.name }}"
```
environment-schema.ts

```
interface Environment {
// Reference to a defined environment entity
ref: string

// Inline environment name
name: string

// Environment description
description: string

// Environment type
type: "production" | "non-production"

// Infrastructure definitions
infrastructures: InfrastructureRef[]

// Environment-level overrides
overrides:
| { manifests: ManifestOverride[] }
| { config_files: ConfigFileOverride[] }
| { variables: Record<string, string> }

// Service-specific overrides
service_overrides: Record<string, OverrideConfig>
}
```
environment-definition.yaml

```
pipeline:
stages:
 - name: deploy
service: my-app
environment:
name: staging
deploy-to: k8s-staging-cluster
steps:
  - run: echo "Deploying to ${{ environment.name }}"
```
multi-service-parallel.yaml

```
pipeline:
service:
items:
  - user-service
  - order-service
  - payment-service
  - notification-service
environment: staging
stages:
 - steps:
  - run: |
echo "Deploying ${{ service.name }}"
kubectl apply -f k8s/${{ service.name }}/
```
multi-service-sequential.yaml

```
pipeline:
service:
sequential: true
items:
  - database-migration
  - cache-service
  - backend-api
  - frontend-app
environment: production
stages:
 - steps:
  - run: |
echo "Deploying ${{ service.name }}"
./deploy.sh ${{ service.name }}
```
multi-env-sequential.yaml

```
pipeline:
service: my-app
environment:
sequential: true
items:
  - name: dev
deploy-to: k8s-dev
  - name: staging
deploy-to: k8s-staging
  - name: production
deploy-to:
   - k8s-prod-us-east
   - k8s-prod-us-west
stages:
 - steps:
  - run: ./deploy.sh ${{ environment.name }}
```
complete-deployment.yaml

```
pipeline:
service:
items:
  - backend-api
  - frontend-app
environment:
sequential: true
items:
  - name: dev
deploy-to: k8s-dev
  - name: staging
deploy-to:
   - k8s-staging-1
   - k8s-staging-2
  - name: production
deploy-to: all
stages:
 - steps:
  - run: |
echo "Deploying ${{ service.name }} to ${{ environment.name }}"
./deploy.sh ${{ service.name }}
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Services and Environments are core deployment concepts in Harness New Experience. A Service defines what you are deploying \(application, container, function\), and an Environment defines where you are deploying \(dev, staging, production\). Together, they configure the deployment target for a pipeline stage.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to define services in v1 YAML
- How to define environments
- How to deploy multiple services or to multiple environments

## ServicesDirect link to heading(services)

A Service represents the application or workload being deployed. It includes artifact references, manifests, configuration files, and variables that define the deployment payload.

### Service schemaDirect link to heading(service-schema)

service-schema.ts

```
interface Service {
// Reference to a defined service entity
ref: string

// Inline service definition
name: string

// Service description
description: string

// Deployment type (kubernetes, native-helm, serverless, etc.)
deployment_type: string

// Artifact configuration
artifacts: ArtifactConfig

// Manifest configuration
manifests: ManifestConfig[]

// Config files
config_files: ConfigFile[]

// Service-level variables
variables: Record<string, string>
}
```
### Service definitionDirect link to heading(service-definition)

Define a service inline within the pipeline or reference a pre-configured service entity.

### Single service referenceDirect link to heading(single-service-reference)

Reference a service defined at the project, organization, or account level. Service and environment can be specified at either the pipeline level or the stage level.

### Multiple service referencesDirect link to heading(multiple-service-references)

Deploy multiple services in a single pipeline. By default, services are deployed in parallel.

### Sequential service deploymentDirect link to heading(sequential-service-deployment)

Deploy services one at a time in a defined order using the `sequential` flag.

**Service variables**

Each service can define its own variables accessible within the stage using `${{ service.variables.<name> }}`. Service variables override pipeline-level environment variables with the same name.
* * *

## EnvironmentsDirect link to heading(environments)

An Environment represents a deployment target such as development, staging, or production. Environments define infrastructure mappings, overrides, and governance policies.

### Environment schemaDirect link to heading(environment-schema)

### Environment typesDirect link to heading(environment-types)

Type

Description

Governance

`production`

Live customer-facing environments. Requires approvals and freeze window compliance.

Approval gates, freeze windows, audit logging enforced.

`non-production`

Development, testing, and staging environments. Lighter governance requirements.

Optional approvals, no freeze window enforcement by default.

### Environment definitionDirect link to heading(environment-definition)

Reference an environment by name and specify the infrastructure to deploy to using the `deploy-to` field.
* * *

## Multi-service deploymentDirect link to heading(multi-service-deployment)

Deploy multiple services to the same environment in a single stage. Services can be deployed in parallel \(default\) or sequentially.

### Parallel service deploymentDirect link to heading(parallel-service-deployment)

All services deploy simultaneously, reducing total deployment time. This is the default behavior when using `items`.

**Service iteration**

When multiple services are specified, the stage steps execute once for each service. Use `${{ service.name }}` and `${{ service.ref }}` to reference the current service in expressions.

### Sequential service deploymentDirect link to heading(sequential-service-deployment-1)

Deploy services one after another, useful when services have startup order dependencies.
* * *

## Multi-environment deploymentDirect link to heading(multi-environment-deployment)

Deploy the same service across multiple environments, such as promoting a release from staging to production through a sequence of environment targets.

### Sequential environment deploymentDirect link to heading(sequential-environment-deployment)

Promote a release through multiple environments sequentially. Use `sequential: true` on the environment and the `deploy-to` field to specify infrastructure targets per environment.

### Complete multi-service, multi-environment deploymentDirect link to heading(complete-multi-service-multi-environment-deployment)

A comprehensive example combining multiple services and environments in a single pipeline.

**Infrastructure targeting**

Use `deploy-to: all` to deploy to all infrastructures defined in the environment. You can also specify a single infrastructure as a string or a list of specific infrastructure targets.

## Next stepsDirect link to heading(next-steps)
- Go to [Stage YAML reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/stages.md) to add a deploy stage.
- Go to [Infrastructure and runtimes](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/infrastructure.md) to configure the runtime.
- Go to [Inputs and variables](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/inputs-and-outputs/inputs.md) to pass values to services and environments.

| [Previous Deploy](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/deploy.md) | [Next Template](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/template.md) |

Last updated 5 days ago

Was this helpful?
service-inline.yaml

```