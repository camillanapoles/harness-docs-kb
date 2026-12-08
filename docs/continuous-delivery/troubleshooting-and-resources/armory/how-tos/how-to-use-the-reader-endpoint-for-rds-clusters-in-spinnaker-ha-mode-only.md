---
title: "how-to-use-the-reader-endpoint-for-rds-clusters-in-spinnaker-ha-mode-only"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-use-the-reader-endpoint-for-rds-clusters-in-spinnaker-ha-mode-only.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Providing Spinnaker with an SQL database backend has been tested to improve performance in many Spinnaker installations. This article will go over how to further configure the RDS Cluster with Spinnaker to further improve performance by enabling the Reader Endpoint for Clouddriver to use. At this time, Spinnaker only supports the Reader Instance while Clouddriver is in HA \(High Availability\) Mode. The reader endpoint can be configured for a normal Clouddriver service. However, this has not been very well tested and is not generally recommended.

### PrerequisitesDirect link to heading(prerequisites)
- RDS Cluster with a Reader Endpoint\* Running Spinnaker\* Clouddriver HA \(High Availability\)

### InstructionsDirect link to heading(instructions)
1. Create a new patch file with the following configuration as the base.

```php
apiVersion: spinnaker.armory.io/v1alpha2
kind: SpinnakerService
metadata:
 name: spinnaker
 namespace: $NAMESPACE
spec:
 spinnakerConfig:
  profiles:
   clouddriver-ro: {}
   clouddriver-ro-deck: {}
   clouddriver-rw: {}
   clouddriver-caching: {}
```
We split the Clouddriver profiles here so that we can apply custom profiles to each of the Clouddriver services.
1. Add in the SQL configuration for each of these profiles. An example of this can be seen below
1. Next, we'll need to set Clouddriver's read only services \(`clouddriver-ro` and `clouddriver-ro-deck`\) to read only.
1. Finally, we can configure the reader endpoint for the default connectionPools for both `clouddriver-ro` and `clouddriver-ro-deck`. Please keep in mind that the tasks connectionPool will still need the writer endpoint as it still needs to `UPDATE` the `DATABASECHANGELOCK` table.

| [Previous How to use Spot Instances with Launch Templates for Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-use-spot-instances-with-launch-templates-for-spinnaker.md) | [Next How to use Trunc and Split functions in Pipelines as Code](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-use-trunc-and-split-functions-in-pipelines-as-code.md) |

Last updated 1 month ago

Was this helpful?
```php
apiVersion: spinnaker.armory.io/v1alpha2
kind: SpinnakerService
metadata:
 name: spinnaker
 namespace: $NAMESPACE
spec:
 spinnakerConfig:
  profiles:
################################################################################################################################################################
   clouddriver-ro:
    sql:
     enabled: true
     read-only: true
     taskRepository:
      enabled: true
     cache:
      enabled: true
      readBatchSize: 500
      writeBatchSize: 300
     scheduler:
      enabled: true
     unknown-agent-cleanup-agent:
      enabled: true
     connectionPools:
      default:
       default: true
       jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
       user: clouddriver_service
       password: $PASSWORD
       maxPoolSize: 50
      tasks:
       user: clouddriver_service
       jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
       password: austinthao
     migration:
      user: clouddriver_migrate
      jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
      password: $PASSWORD
    redis:
     enabled: false
     cache:
      enabled: false
     scheduler:
      enabled: false
     taskRepository:
      enabled: false
################################################################################################################################################################
   clouddriver-caching:
    sql:
     enabled: true
     read-only: false
     taskRepository:
      enabled: true
     cache:
      enabled: true
      readBatchSize: 500
      writeBatchSize: 300
     scheduler:
      enabled: true
     unknown-agent-cleanup-agent:
      enabled: true
     connectionPools:
      default:
       default: true
       jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
       user: clouddriver_service
       password: $PASSWORD
       maxPoolSize: 50
      tasks:
       user: clouddriver_service
       jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
       password: $PASSWORD
     migration:
      user: clouddriver_migrate
      jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
      password: $PASSWORD
    redis:
     enabled: false
     cache:
      enabled: false
     scheduler:
      enabled: false
     taskRepository:
      enabled: false
################################################################################################################################################################
   clouddriver-ro-deck:
    sql:
     enabled: true
     read-only: true
     taskRepository:
      enabled: true
     cache:
      enabled: true
      readBatchSize: 500
      writeBatchSize: 300
     scheduler:
      enabled: true
     unknown-agent-cleanup-agent:
      enabled: true
     connectionPools:
      default:
       default: true
       jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
       user: clouddriver_service
       password: $PASSWORD
       maxPoolSize: 49
      tasks:
       user: clouddriver_service
       jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
       password: $PASSWORD
     migration:
      user: clouddriver_migrate
      jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
      password: $PASSWORD
    redis:
     enabled: false
     cache:
      enabled: false
     scheduler:
      enabled: false
     taskRepository:
      enabled: false
################################################################################################################################################################
   clouddriver-rw:
    sql:
     enabled: true
     read-only: false
     taskRepository:
      enabled: true
     cache:
      enabled: true
      readBatchSize: 500
      writeBatchSize: 300
     scheduler:
      enabled: true
     unknown-agent-cleanup-agent:
      enabled: true
     connectionPools:
      default:
       default: true
       jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
       user: clouddriver_service
       password: $PASSWORD
       maxPoolSize: 50
      tasks:
       user: clouddriver_service
       jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
       password: $PASSWORD
     migration:
      user: clouddriver_migrate
      jdbcUrl: jdbc:mysql://$SOME_URL_HERE:3306/clouddriver
      password: $PASSWORD
    redis:
     enabled: false
     cache:
      enabled: false
     scheduler:
      enabled: false
     taskRepository:
      enabled: false
```
```php
apiVersion: spinnaker.armory.io/v1alpha2
kind: SpinnakerService
metadata:
 name: spinnaker
 namespace: $NAMESPACE
spec:
 spinnakerConfig:
  profiles:
################################################################################################################################################################
   clouddriver-ro:
     read-only: true
################################################################################################################################################################
   clouddriver-ro-deck:
     read-only: true
```
```php
apiVersion: spinnaker.armory.io/v1alpha2
kind: SpinnakerService
metadata:
 name: spinnaker
 namespace: $NAMESPACE
spec:
 spinnakerConfig:
  profiles:
################################################################################################################################################################
   clouddriver-ro-deck:
    sql:
     connectionPools:
      default:
       default: true
       jdbcUrl: jdbc:mysql:$READER_ENDPOINT_HERE:3306/clouddriver
       user: clouddriver_service
       password: $PASSWORD
################################################################################################################################################################
   clouddriver-ro:
    sql:
     connectionPools:
      default:
       default: true
       jdbcUrl: jdbc:mysql:$READER_ENDPOINT_HERE:3306/clouddriver
       user: clouddriver_service
       password: $PASSWORD
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.