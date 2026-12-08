---
title: "uninstall"
path: /web-application-and-api-protection/installation/platform-agent/kubernetes/uninstall.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## HelmDirect link to heading(helm)

If you have installed Traceable using Helm chart, enter the following command to uninstall Traceable:

```bash
helm uninstall traceable-agent --namespace traceableai
```
* * *

## YAMLDirect link to heading(yaml)

If you have installed Traceable using a YAML file, enter the following command to uninstall Traceable:
1. Enter the following command to delete the traceable YAML file:

```bash
kubectl delete -f traceableai.yaml
```
1. Enter the following command to delete the Traceable namespace:

```
kubectl delete ns traceableai
```
**Namespace**
Enter the following command to remove the Traceable label:

```php
kubectl label namespace $NAMESPACE traceableai-inject-proxy
```
* * *

## TerraformDirect link to heading(terraform)

Enter the following command to uninstall `traceable-agent`. It is important that you run this command from the same directory from where you ran the `terraform apply` command. You can also run this command from the directory where you have the `terraform.tfstate` file that is created after you ran `terraform apply` command.
* * *

## Next stepsDirect link to heading(next-steps)

Go to [Introduction](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/introduction.md) for details.

Go to [Helm](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm.md) for details.

Go to [YAML](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/yaml.md) for details.

| [Previous Custom labels, annotations, and fields](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/custom-labels-annotations-and-fields.md) | [Next ECS](../../../../web-application-and-api-protection/installation/platform-agent/ecs.md) |

Last updated 1 month ago

Was this helpful?
```
terraform destroy
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The topic describes various commands to uninstall traceable-agent
* * *

You can uninstall Traceable components by completing the following steps: