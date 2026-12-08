---
title: "unable-to-execute-or-create-pipelines-large-headers-on-api-calls"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-execute-or-create-pipelines-large-headers-on-api-calls.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

It may be noticed that certain users who are mapped to a large number of user groups are unable to create pipelines or applications or even execute a pipeline. Below errors may be seen on the gate logs **Error when creating a pipeline** 2021-12-22 16:55:17.179 ERROR 1 --- \[0.0-8084-exec-3\] c.n.s.k.w.e.GenericExceptionHandlers : Bad Request: com.netflix.spinnaker.gate.controllers.PipelineController$PipelineException: Pipeline save operation did not succeed: 01FQHH31DF5N6V14D079DJAHGF \(status: TERMINAL\) 2021-12-22 16:55:17.193 ERROR 1 --- \[0.0-8084-exec-3\] o.a.c.c.C.\[.\[.\[/\].\[dispatcherServlet\] : Servlet.service\(\) for servlet \[dispatcherServlet\] threw exception 2021-12-22 16:55:17.179 ERROR 1 --- \[0.0-8084-exec-3\] c.n.s.k.w.e.GenericExceptionHandlers : Bad Request: com.netflix.spinnaker.gate.controllers.PipelineController$PipelineException: Pipeline save operation did not succeed: 01FQHH31DF5N6V14D079DJAHGF \(status: TERMINAL\) **Error when triggering a pipeline** 2021-12-22 14:17:51.408 WARN 1 --- \[.0-8084-exec-10\] c.n.s.k.w.e.GenericExceptionHandlers : Handled error in generic exception handler

com.netflix.spinnaker.kork.web.exceptions.NotFoundException: Pipeline not found \(id: 01FQH82MK14WWNEPR8TYQBVXYW\) at com.netflix.spinnaker.gate.controllers.PipelineController.getPipeline\(PipelineController.groovy:112\) at com.netflix.spinnaker.gate.controllers.PipelineController F a s t C l a s s B y S p r i n g C G L I B FastClassBySpringCGLIB e4bc6ec4.invoke\(\) at org.springframework.cglib.proxy.MethodProxy.invoke\(MethodProxy.java:218\) at org.springframework.aop.framework.CglibAopProxy$DynamicAdvisedInterceptor.intercept\(CglibAopProxy.java:687\)

### CauseDirect link to heading(cause)

When a pipeline is triggered, there is a cascade of api calls starting from `deck->gate->echo->orca` . When investigated at various levels, it can be seen that orca returns a `HTTP response 400` when it is unable to handle a request. The same might happen with Front50 for creating a pipeline or application. This is because, the default header size for Tomcat is only 8KB. If this limit is exceeded, Orca, Front50, Rosco will timeout and throw `400 errors` as it is unable to parse the entire header.

| [Previous Unable to evaluate SpEL variables in an email notification](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-evaluate-spel-variables-in-an-email-notification.md) | [Next Unable to list kubernetes Endpoints in namespace when running clouddriver with Agent](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-list-kubernetes-endpoints-in-namespace-when-running-clouddriver-with-agent.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.