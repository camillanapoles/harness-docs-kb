---
title: "clouddriver-fails-to-start-up-armory-agent-during-initial-install"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-fails-to-start-up-armory-agent-during-initial-install.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When installing Armory Agent, organizations can get the following exceptions when starting clouddriver with armory agent plugin enabled.

```
Error starting ApplicationContext. To display the conditions report re-run your application with 'debug' enabled. 2020-12-08 17:55:15.404 ERROR 1 --- [ main] o.s.boot.SpringApplication : Application run failed org.springframework.beans.factory.UnsatisfiedDependencyException: Error creating bean with name 'documentationPluginsBootstrapper' defined in URL [jar:file:/opt/clouddriver/lib/springfox-spring-web-2.9.2.jar!/springfox/documentation/spring/web/plugins/DocumentationPluginsBootstrapper.class]: Unsatisfied dependency expressed through constructor parameter 1; nested exception is org.springframework.beans.factory.UnsatisfiedDependencyException: Error creating bean with name 'webMvcRequestHandlerProvider' defined in URL [jar:file:/opt/clouddriver/lib/springfox-spring-web-2.9.2.jar!/springfox/documentation/spring/web/plugins/WebMvcRequestHandlerProvider.class]: Unsatisfied dependency expressed through constructor parameter 1; nested exception is org.springframework.beans.factory.BeanCreationException: Error creating bean with name 'Armory.Kubesvc.com.netflix.spinnaker.kork.plugins.api.spring.SpringLoader': Initialization of bean failed; nested exception is org.springframework.beans.factory.BeanDefinitionStoreException: Failed to parse configuration class [io.armory.kubesvc.agent.KubesvcCachingAgentDispatcher]; nested exception is java.io.FileNotFoundException: class path resource [com/netflix/spinnaker/clouddriver/kubernetes/caching/agent/KubernetesV2CachingAgentDispatcher.class] cannot be opened because it does not exist
```
### CauseDirect link to heading(cause)

OSS Spinnaker and the Armory Extension \(1.x.x / 2.x.x \) have different compatibility with the Armory Agent plugin. For incompatible versions, errors will come up as certain dependencies are not met. Typically these errors will be at the Clouddriver level.

| [Previous clouddriver-caching errors \\| ClusteredAgentScheduler - Unable to run agents](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-caching-errors-clusteredagentscheduler-unable-to-run-agents.md) | [Next Clouddriver is not caching subnets or server groups](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-is-not-caching-subnets-or-server-groups.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.