---
title: "errors-initializing-and-starting-up-policy-engine-configuration-hints-orca-clouddriver-front50"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/errors-initializing-and-starting-up-policy-engine-configuration-hints-orca-clouddriver-front50.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Policy Engine has been implemented with settings in Operator/Halyard, but it is not starting up and is causing errors in the initialization. Example may look like something below:

```perl
front50 Aug 28, 2020, 5:36:40 PM 2020-08-29 00:36:40.909 ERROR 1 --- [ main] o.s.boot.SpringApplication : Application run failed
front50 Aug 28, 2020, 5:36:40 PM 2020-08-29 00:36:40.210 INFO 1 --- [ main] o.s.c.a.ConfigurationClassPostProcessor : Cannot enhance @Configuration bean definition 'com.netflix.spinnaker.kork.PlatformComponents' since its singleton instance has been created too early. The typical cause is a non-static @Bean method with a BeanDefinitionRegistryPostProcessor return type: Consider declaring such methods as 'static'.
front50 Aug 28, 2020, 5:36:40 PM 2020-08-29 00:36:40.209 INFO 1 --- [ main] o.s.c.a.ConfigurationClassPostProcessor : Cannot enhance @Configuration bean definition 'pluginsAutoConfiguration' since its singleton instance has been created too early. The typical cause is a non-static @Bean method with a BeanDefinitionRegistryPostProcessor return type: Consider declaring such methods as 'static'.
front50 Aug 28, 2020, 5:36:40 PM 2020-08-29 00:36:40.206 INFO 1 --- [ main] i.a.s.f.p.PolicyEnginePluginFront50 : PolicyEngineFront50.start()
```
### CauseDirect link to heading(cause)

Configurations on Policy Engine require a complete list of declarations. It can be easy to miss a declaration.

| [Previous Errors in deploying Dinghy while using AWS elastic cache with encryption in transit](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/errors-in-deploying-dinghy-while-using-aws-elastic-cache-with-encryption-in-transit.md) | [Next Errors when moving account configuration to external S3 bucket](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/errors-when-moving-account-configuration-to-external-s3-bucket.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.