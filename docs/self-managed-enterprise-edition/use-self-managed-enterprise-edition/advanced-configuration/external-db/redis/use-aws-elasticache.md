---
title: "use-aws-elasticache"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/redis/use-aws-elasticache.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Review the hardware, software, and configuration requirements below before you create your ElastiCache instance.

### Hardware requirementsDirect link to heading(hardware-requirements)

Harness recommends `cache.m7g.8xlarge` or higher nodes to ensure the following minimum requirements:
- 8 cores per machine
- 8GB memory per machine
- 64GB disk per machine \(SSD preferred\)
- 1GB/s minimum network bandwidth

### Software requirementsDirect link to heading(software-requirements)

External database setup requires the following software:
- Supported Redis Version: 6.2

### Supported Redis configurationDirect link to heading(supported-redis-configuration)

Harness supports the following Redis configuration for ElastiCache:
- Primary nodes: 1
- Replica nodes: 2 \(Optional\)
- Sharding: Disabled
- Cluster mode: Disabled
- In-transit Encryption: Disabled
- Authentication: Optional

### PrerequisitesDirect link to heading(prerequisites)

You must have permissions to create an an ElastiCache instance, security groups, and subnet groups.

### Set up Amazon ElastiCache for RedisDirect link to heading(set-up-amazon-elasticache-for-redis)

To set up Amazon ElastiCache for Redis, do the following:
1. Complete the steps in the [Getting started with Amazon ElastiCache for Redis](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/GettingStarted.md) guide in the AWS documentation.

**IMPORTANT**

Make sure you disable the cluster mode.
1. Create a security group to allow a connection from your Kubernetes cluster to an ElastiCache instance.

### Configure your Harness environment and Helm chartDirect link to heading(configure-your-harness-environment-and-helm-chart)

After you've set up ElastiCache, you are ready to configure your Harness environment.

To configure your Harness environment and Helm chart, do the following:
1. If you enabled authentication during setup, create a Kubernetes secret in the namespace where Harness Self-Managed Enterprise Edition is installed with the following command.
2. Update the following entries in your `override.yaml` file and then upgrade Harness.

### TroubleshootingDirect link to heading(troubleshooting)

If Harness cannot connect to ElastiCache, confirm the security group allows inbound traffic from your Kubernetes cluster and that cluster mode is disabled on the ElastiCache instance.

| [Previous Redis](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/redis.md) | [Next External self-managed Redis](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/redis/use-an-external-redis-database.md) |

Last updated 1 month ago

Was this helpful?
```bash
kubectl create secret generic redis-user-pass \

 --from-literal=root-username="" \

 --from-literal=roo-password='<AUTH_TOKEN>'
```
```
global:
 database:
  redis:
   installed: false
   hosts:
   - <ELASTICACHE_PRIMARY_ENDPOINT_AND_PORT>
   # keep the following 3 values empty if auth is disabled
   secretName: "redis-user-pass"
   userKey: "root-username"
   passwordKey: "root-password"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Self-Managed Enterprise Edition requires you to install a database by default. You can optionally use an external database with your installation. This enables you to separate your data from node execution. To use an Amazon ElastiCache Redis database with your Harness Self-Managed Enterprise Edition installation, you must ensure that your hardware, software, and network meet the minimum requirements for installation and configuration.

This tutorial describes how to configure an Amazon ElastiCache Redis database for your installation.