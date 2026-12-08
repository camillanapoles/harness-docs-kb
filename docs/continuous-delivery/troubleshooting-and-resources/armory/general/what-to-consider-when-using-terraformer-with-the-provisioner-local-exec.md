---
title: "what-to-consider-when-using-terraformer-with-the-provisioner-local-exec"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/what-to-consider-when-using-terraformer-with-the-provisioner-local-exec.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

In a local environment, users would usually include the `local-exec` provisioner to run operations on their local machine. [https://www.terraform.io/docs/provisioners/local-exec.html](https://developer.hashicorp.com/terraform/language/provisioners) This is usually because they have other operations like doing a Git Pull Request from a repository, or running an **Ansible / Chef / Puppet** script from the same system. In a Spinnaker environment, this needs to be adjusted

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

Since most users/customers run their Spinnaker environment either in Kubernetes \(e.g. EKS\) or in containerized services \(e.g. ECS\) in the cloud, it will mean a change needs to be made to the scripts that are pre-existing. Because the Terraformer service is not running on an instance like EC2 or a VM where additional modules can be installed, users should instead look to leverage the Terraform provisioner, `remote-exec`\*. \*[https://www.terraform.io/docs/provisioners/remote-exec.html](https://developer.hashicorp.com/terraform/language/provisioners) Since `local-exec` invokes a local executable, it would in essence be executing the command on the container/pod, which is local to Terraformer. As an example re-working the Terraform Code and using Spinnaker, instead of running the Git Pull Request and subsequent Ansible / Chef / Puppet execution on the same container with `local-exec,` a separate instance should be set up to execute what is required. One possible way would be to bake and then deploy an instance in Spinnaker with the services you need installed and then use that instance in Terraformer's `remote-exec` provisioner to execute the reset of your Terraform Code.While it may be possible to add services to your existing Pod/Container, in general, Armory does not recommend for our customers to make modifications to add additional services to the preexisting Spinnaker containers/pods as they can be removed upon upgrade or re-deployment.

| [Previous What Spinnaker Services can be Affected Apply OPA Policy](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/what-spinnaker-services-can-be-affected-apply-opa-policy.md) | [Next When and why to enable the High Availability \(HA\) mode](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/when-and-why-to-enable-the-high-availability-ha-mode.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.