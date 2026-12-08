---
title: "infrastructure-definitions"
path: /continuous-delivery/new-experience/deployment-entities/environment/infrastructure-definitions.md
depth: 4
in_degree: 3
out_degree: 9
images_b64: 0
---
## View and create infrastructure definitionsDirect link to heading(view-and-create-infrastructure-definitions)

On an environment's detail page, select the **Infrastructure Definitions** tab to see every infrastructure definition in that environment. Select **\+ Create infrastructure** to add one.
* * *

## Configure an infrastructure definition by deployment typeDirect link to heading(configure-an-infrastructure-definition-by-deployment-type)

The fields in an infrastructure definition depend on the deployment type of the services you deploy to the environment. Go to the infrastructure page for your deployment type to configure it:
- Go to [Kubernetes infrastructure](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-infrastructure.md) to configure a Kubernetes infrastructure definition.
- Go to [Helm infrastructure](../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-infrastructure.md) to configure a Helm infrastructure definition.
- Go to [Serverless infrastructure](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-infrastructure.md) to configure a Serverless infrastructure definition.
- Go to [Google Cloud Run infrastructure](../../../../continuous-delivery/new-experience/use-deployments/google-cloud-run-deployments/google-cloud-run-infrastructure.md) to configure a Google Cloud Run infrastructure definition.
- Go to [Google Cloud Functions infrastructure](../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-infrastructure.md) to configure a Google Cloud Functions infrastructure definition.
- Go to [Lambda infrastructure](../../../../continuous-delivery/new-experience/use-deployments/aws-lambda-deployments/lambda-infrastructure.md) to configure an AWS Lambda infrastructure definition.
- Go to [SAM infrastructure](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-infrastructure.md) to configure an AWS SAM infrastructure definition.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Environment groups](../../../../continuous-delivery/new-experience/deployment-entities/environment/environment-groups.md) to deploy a service to a group of environments in one step.
- Go to [Failure strategy](../../../../continuous-delivery/new-experience/deployment-entities/environment/failure-strategy.md) to configure what happens when environment or infrastructure resolution fails.

| [Previous Environment groups](../../../../continuous-delivery/new-experience/deployment-entities/environment/environment-groups.md) | [Next Failure strategy](../../../../continuous-delivery/new-experience/deployment-entities/environment/failure-strategy.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An infrastructure definition points to the specific cluster, namespace, host, or cloud account where the Delegate runs a deployment. An environment can contain multiple infrastructure definitions. For example, a production environment might have five infrastructure definitions representing five Kubernetes clusters. When you select an environment in a pipeline stage, you choose which infrastructure definition to use for that deployment.