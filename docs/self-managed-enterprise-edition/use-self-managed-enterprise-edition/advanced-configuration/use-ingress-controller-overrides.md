---
title: "use-ingress-controller-overrides"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/use-ingress-controller-overrides.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
### Ingress configurationDirect link to heading(ingress-configuration)

#### Enable ingressDirect link to heading(enable-ingress)

```
global:
 ingress:
  enabled: true
  className: "harness" # Specifies the Ingress controller class
```
#### Host configurationDirect link to heading(host-configuration)

```
global:
 ingress:
  hosts:
   - 'myhost.example.com' # Replace with your domain
```
#### TLS configurationDirect link to heading(tls-configuration)

```
global:
 ingress:
  tls:
   - secretName: my-tls-secret
    hosts:
     - myhost.example.com
```
### Advanced configuration optionsDirect link to heading(advanced-configuration-options)

#### Path typeDirect link to heading(path-type)

#### Custom annotationsDirect link to heading(custom-annotations)

#### Host configurationDirect link to heading(host-configuration-1)

### Example full configurationDirect link to heading(example-full-configuration)

### Configure ingress controller argumentsDirect link to heading(configure-ingress-controller-arguments)

You can configure `nginx-ingress-controller` arguments using the following overrides.

#### Add extra argumentsDirect link to heading(add-extra-arguments)

Use the following to add extra arguments.

#### Create cluster rolesDirect link to heading(create-cluster-roles)

The following creates a `clusterRole` and `clusterRoleBindings`.

### TroubleshootingDirect link to heading(troubleshooting)

Common issues and solutions:
1. **502 Bad Gateway**
  - Check upstream service availability
  - Verify proxy timeout settings
  - Check service name and port configuration
2. **404 Not Found**
  - Verify ingress path configuration
  - Check rewrite-target annotation if used
  - Confirm service endpoint existence
  - Check nginx controller logs for errors
3. **SSL/TLS Issues**
  - Verify TLS secret exists
  - Check certificate validity
4. **Performance Issues**
  - Increase nginx controller replicas if needed
  - Check nginx controller logs for errors

| [Previous Increase PV size for StatefulSets](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/increase-pv-size-statefulsets.md) | [Next Migrate NGINX Ingress to Envoy Gateway](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/migrate-nginx-ingress-to-envoy-gateway.md) |

Last updated 1 month ago

Was this helpful?
```
global:
 ingress:
  pathType: ImplementationSpecific # Other options: Prefix, Exact
```
```
global:
 ingress:
  objects:
   annotations:
    nginx.ingress.kubernetes.io/proxy-body-size: "50m"
    nginx.ingress.kubernetes.io/proxy-read-timeout: "1800"
```
```
global:
 ingress:
  disableHostInIngress: false # Set to true to disable host rules in Ingress
```
```
global:
 ingress:
  enabled: true
  className: "harness"
  objects:
   annotations:
    nginx.ingress.kubernetes.io/proxy-body-size: "50m"
    nginx.ingress.kubernetes.io/proxy-read-timeout: "1800"
  disableHostInIngress: false
  pathType: ImplementationSpecific
  hosts:
   - 'myhost.example.com'
  tls:
   - secretName: my-tls-secret
    hosts:
     - myhost.example.com
```
```
nginx:
 controller:
  watchNamespace: ""
  updateStatus: true
  httpPort: 8080
  httpsPort: 8443
  watchIngressWithoutClass: true
  defaultSSLCertificate: ""
  configMap: ""
  defaultBackendService: ""
  publishService: ""
  electionId: ""
  controllerClass: ""
```
```bash
nginx:
 controller:
  extraCommandArgs:
   - --argument=example-argument
```
```
nginx:
 clusterRole:
  create: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide explains how to configure ingress resources and the NGINX controller in your Harness deployment, including how to customize its behavior using overrides.

Go to [Ingress Controllers](https://kubernetes.io/docs/concepts/services-networking/ingress-controllers/) in the Kubernetes documentation for details.