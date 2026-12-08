---
title: "front50-pods-failing-to-start-after-upgrading-spinnaker-version"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/front50-pods-failing-to-start-after-upgrading-spinnaker-version.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Cause <a href="#cause" id="cause"></a>
From the logs it is evident that there were 2 beans being passed to Front50 causing the application to fail during startup. It has been noticed that ```persistantStorageType:``` in ```halyard config``` under ```/home/spinnaker/.hal/config ```does not accept MySQL as a configuration. Hence ```persistantStorageType``` is either configured with Redis, S3, GCS, etc,. However, MySQL can be enabled in ```front50-local.yml``` under ```/home/spinnaker/.hal/default/profiles/front50-local.yml```. to override the ```persistantStorageType``` from the main halyard config.
This has been the expected behaviour until 2.20 and halyard 1.9.4. However for the versions post that, any configuration mentioned in the halyard main configuration should be explicitly enabled/disabled under (```*-local.yml```), else the service would consider both the configurations. This is the reason behind Front50 considering both MySQL and Redis configurations as separate beans during startup.
Halyard Config:
```
persistentStorage: persistentStoreType: redis azs: \{\}
gcs:
rootFolder: front50
redis: \{\}
s3:
bucket: xxxxx rootFolder: xxxxx region: us-east-1 pathStyleAccess: false accessKeyId: xxxxx secretAccessKey: xxxxx oracle: \{\}

sql: enabled: true connectionPools: default: default: true jdbcUrl: jdbc:mysql://your.database/front50 user: front50\_service password: \*\* migration: user: front50\_migrate jdbcUrl: jdbc:mysql://your.database/front50 s3: enabled: false gcs: enabled: false

| [Previous Flushing Gate Sessions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/flushing-gate-sessions.md) | [Next Gate Metrics not Available to the Monitoring-Daemon](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/gate-metrics-not-available-to-the-monitoring-daemon.md) |

Last updated 1 month ago

Was this helpful?

```
```front50-local.yml```
```
```
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Spinnaker Halyard installations that have Front50 configured with MySQL as the backend fail to start after upgrading Spinnaker from version 2.20.x to 2.23.5 \(or later\). Exceptions similar to below are seen on the Front50 logs, if the environment was migrated from a Redis Front50 setup to a MySQL set up

```
***************************
APPLICATION FAILED TO START
***************************

Description:

Parameter 0 of constructor in com.netflix.spinnaker.front50.model.application.ApplicationService required a single bean, but 2 were found:
	- redisApplicationDAO: defined by method 'redisApplicationDAO' in class path resource [com/netflix/spinnaker/front50/redis/RedisConfig.class]
	- applicationDAO: defined by method 'applicationDAO' in class path resource [com/netflix/spinnaker/front50/config/CommonStorageServiceDAOConfig.class]

Action:

Consider marking one of the beans as @Primary, updating the consumer to accept multiple beans, or using @Qualifier to identify the bean that should be consumed
```
It is also possible that Front50 was set up using the PersistentStorage settings for the environment. In this example, it was set up with S3 and then migrated to MySQL RDS

Parameter 0 of method applicationDAO in com.netflix.spinnaker.front50.config.CommonStorageServiceDAOConfig required a single bean, but 2 were found:
	- s3StorageService: defined by method 's3StorageService' in class path resource [com/netflix/spinnaker/front50/config/S3Config.class]
	- sqlStorageService: defined by method 'sqlStorageService' in class path resource [com/netflix/spinnaker/config/SqlConfiguration.class]