---
title: "combined-version-and-service-module-name-is-too-long-when-deploying-with-app-engine"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/combined-version-and-service-module-name-is-too-long-when-deploying-with-app-engine.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization deploying to App Engine runs into the following error. `Combined version and service (module) name is too long.` This happens in Google Cloud Platform - using App Engine Flex when deploying services. The character length maximum is **48 characters**. Names can reach more than 48 characters when environments, users, and services are all combined.

### CauseDirect link to heading(cause)

Google App Engine Flex has a limitation of 48 characters when naming a service. This includes versions and the default settings. You can see an example `app.yaml` file here.

```
runtime: custom
env: flex
service: data-replication-service
env_variables:
 SPRING_PROFILES_ACTIVE: dev
runtime_config:
 jdk: openjdk8
resources:
 cpu: 1
 memory_gb: 1
 disk_size_gb: 10
handlers:
 - url: /.*
  script: this field is required, but ignored
```
Combining the **Service**, **Name**, as well as **Version** that's being committed can go over 48 characters.

| [Previous Clouddriver will not Connect to MySQL Causing a Stoppage, DatabaseChangeLock Error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-will-not-connect-to-mysql-causing-a-stoppage-databasechangelock-error.md) | [Next Common Vulnerabilities and Exposures \(CVE\) Reports - Armory Continuous Delivery](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/common-vulnerabilities-and-exposures-cve-reports-armory-continuous-delivery-2.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.