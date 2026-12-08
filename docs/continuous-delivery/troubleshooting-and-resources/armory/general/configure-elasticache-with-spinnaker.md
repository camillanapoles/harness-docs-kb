---
title: "configure-elasticache-with-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/configure-elasticache-with-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Spinnaker stores its pipeline execution history in REDIS. The default configuration deploys a pod in the kubernetes cluster. If the pods gets restarted, all of the history gets lost.Using ElastiCache removes this possibility.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

We are going to use a terraform script to create all that we need for this. The script is located in this repository: [https://github.com/armory/terraform/tree/master/elasticache](https://github.com/armory/terraform/tree/master/elasticache)This script creates an ElastiCache cluster using a Redis engine, it’s based on an already existing vpc using its subnet ids, this to allow connectivity to the Spinnaker cluster.

#### VariablesDirect link to heading(variables)

In the file `terraform.tfvars`” you need to set some variables. -subnet-1-cidr: the eks subnet cluster -subnet-2-cidr = the eks subnet cluster -availability\_zones: zones where a node of the cluster will be available. This needs to be equal or less than the number of nodes in the cluster -security\_group\_ids: The eks nodes sg

#### Execute the ScriptDirect link to heading(execute-the-script)

```bash
terraform init
terraform plan -var-file=terraform.tfvars
terraform apply -var-file=terraform.tfvars
```
#### ResultDirect link to heading(result)

After run the script the infrastructure should be created and the output of the script is the primary endpoint of the ElastiCache cluster.

#### Validate Spinnaker has Connection to ElasticacheDirect link to heading(validate-spinnaker-has-connection-to-elasticache)

To validate Spinnaker has connection to Elasticache you need to exec into the Gate pod and run `nc -zv 6379` Console should should show: bash-4.4$ nc -zv myelasticache.usw2.cache.amazonaws.com 6379 myelasticache.usw2.cache.amazonaws.com \(0.0.0.0:6379\) open If it’s not open, you should verify the subnet ids, and security groups to validate it is correct.

### Configuring Spinnaker with the ClusterDirect link to heading(configuring-spinnaker-with-the-cluster)

To configure spinnaker to use this cluster follow:Using elasticache in aws eks cluster: Run terraformer scripts: Need to output the dns endpointIf terraformer is enabled, add the following to `terraformer-local.yml`

If dinghy is enabled, add the following to `dinghy-local.yml`

In `redis.yml`, add the following code: overrideBaseUrl: redis://: skipLifeCycleManagement: true Disable automatic Redis configuration in Gate by adding the following to your `gate-local.yml` file:

To delete the default redis pod, run `kubectl -n spinnaker delete deployment spin-redis`

| [Previous Concurrent Pipelines running with Bakes Fail \(Packer behavior in Rosco\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/concurrent-pipelines-running-with-bakes-fail-packer-behavior-in-rosco.md) | [Next Configure persistent storage to capture heapdumps for Spinnaker Services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/configure-persistent-storage-to-capture-heapdumps-for-spinnaker-services.md) |

Last updated 1 month ago

Was this helpful?
```
   redis:
    host:
   port:
```
```
 services:
  redis:
    address:
```
```
  redis:
   configuration:
    secure: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.