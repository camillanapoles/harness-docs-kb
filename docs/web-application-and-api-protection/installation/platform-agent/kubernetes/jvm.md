---
title: "jvm"
path: /web-application-and-api-protection/installation/platform-agent/kubernetes/jvm.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Install Java agentDirect link to heading(install-java-agent)

Complete the following steps to install the Java agent. Make sure that you have identified the namespace in which you would like to auto inject the agent.
1. Enter the following command to **label the namespace**
2. Enter the following command to **annotate the Java deployment**
3. Restart the deployments in that namespace so that the Traceable platform agent can inject the Java agent into your deployment:ActionScript
* * *

## VerifyDirect link to heading(verify)

Check that the pods in the namespace have been injected with the Java agent by running the following command and verifying there is a `traceable-javaagent-init` initContainer.

| [Previous Terraform](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/terraform.md) | [Next Helm and terraform values](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm-and-terraform-values.md) |

Last updated 1 month ago

Was this helpful?
```php
kubectl label namespace $NAMESPACE traceableai-inject-java=enabled
```
```bash
kubectl patch deployment.apps/<JAVA_DEPLOYMENT> -p '{"spec": {"template": {"metadata": {"annotations": {"java.traceable.ai/inject": "true"}}}}}' -n <NAMESPACE>
```
```bash
kubectl rollout restart deployment -n <NAMESPACE>
```
```bash
kubectl describe pod <POD> -n <NAMESPACE>
...
Init Containers:
 traceable-javaagent-init:
  Container ID: docker://a71000bd5bc2eab1f03c76c3156f6c8105c64b5baaa2c3ef1fce9434cd62aed5
  Image:     traceableai/javaagent:1.0.0
...
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can install Traceable Java Agent in a Kubernetes environment. When you run the commands mentioned below, they automatically instrument any application in the namespace running in the JVM. Following is the compatibility matrix to make sure that you choose the right option.

### Supported frameworksDirect link to heading(supported-frameworks)

**Library/Framework**

**Versions**

[Apache HttpAsyncClient](https://hc.apache.org/index.md)

4.1\+

[Apache HttpClient](https://hc.apache.org/index.md)

4.0\+

[gRPC](https://github.com/grpc/grpc-java)

1.6\+

[JAX-RS Client](https://javaee.github.io/javaee-spec/javadocs/javax/ws/rs/client/package-summary.md)

2.0\+

[Micronaut](https://micronaut.io/) \(basic support via Netty\)

1.0\+

[Netty](https://github.com/netty/netty)

[OkHttp](https://github.com/square/okhttp/)

3.0\+

[Servlet](https://javaee.github.io/javaee-spec/javadocs/javax/servlet/package-summary.md)

2.3\+

[Spark Web Framework](https://github.com/perwendel/spark)

[Spring Webflux](https://docs.spring.io/spring/docs/current/javadoc-api/org/springframework/web/reactive/package-summary.md)

5.0\+

[Vert.x](https://vertx.io/)

[Struts](https://struts.apache.org/)