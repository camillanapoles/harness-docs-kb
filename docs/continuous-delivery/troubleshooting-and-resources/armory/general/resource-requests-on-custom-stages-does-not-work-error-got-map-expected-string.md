---
title: "resource-requests-on-custom-stages-does-not-work-error-got-map-expected-string"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/resource-requests-on-custom-stages-does-not-work-error-got-map-expected-string.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization may want to set a `resource request (CPU)` on jobs for custom stages. Improper settings can result in an error similar to the one below:`Create failed: error: error validating “STDIN”: error validating data: [ValidationError(Job.spec.template.spec.containers[0].resources.requests.cpu): invalid type for io.k8s.apimachinery.pkg.api.resource.Quantity: got “map”, expected “string”,` An example manifest snippet is provided below.

```
  spec:
   restartPolicy: Never
   containers:
   - name: ######
    image: ######:latest
    imagePullPolicy: Always
    resources:   ##### I ADDED THIS TO REQUEST RESOURCES
     requests:   ##### I ADDED THIS TO REQUEST RESOURCES
      cpu: 100m ##### I ADDED THIS TO REQUEST RESOURCES
```
The above manifest will not work and results in the error: `resources.requests.cpu > invalid type > got “map”, expected “string”`*,* These settings can cause organizations to encounter situations where resources are not being used effectively or efficiently.

### CauseDirect link to heading(cause)

This error is due to a known bug in Spinnaker Operator. The manifest field defined in the `KubernetesPreconfiguredJobProperties` class has `io.kubernetes.client.openapi.models.V1` Job type. This type is defined in the Kubernetes Open API models package. This package contains special JSON serializers e.g `io.kubernetes.client.custom.Quantity.QuantityAdapter`. The serializers must be used to get the correct JSON format.

| [Previous Resolve cluster-wide DockerHub Rate Limit Warning](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/resolve-cluster-wide-dockerhub-rate-limit-warning.md) | [Next Resources are duplicated in the UI when Migrating to Armory Agent](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/resources-are-duplicated-in-the-ui-when-migrating-to-armory-agent.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.