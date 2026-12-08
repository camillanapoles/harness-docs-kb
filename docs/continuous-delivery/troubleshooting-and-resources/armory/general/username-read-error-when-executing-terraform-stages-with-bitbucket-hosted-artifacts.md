---
title: "username-read-error-when-executing-terraform-stages-with-bitbucket-hosted-artifacts"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/username-read-error-when-executing-terraform-stages-with-bitbucket-hosted-artifacts.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When executing a Terraform plan or apply, the stage fails and an error similar to the below displayed: `failed to stage directory for terraform execution: There was a problem downloading an artifact type: git/repo, reference: https://bitbucket.org// - failed to fetch artifact. Status 500 - git clone --branch --depth 1 https://bitbucket.org// failed. Error: Cloning into ''... fatal: could not read Username for 'https://bitbucket.org': No such device or address Output:`

### CauseDirect link to heading(cause)

Assuming that the credentials, artifacts and gitRepo have been configured per [Enable the Terraform Integration Stage in Armory Enterprise](https://docs.armory.io/plugins/terraform/install/armory-cd/), the problem is caused by the BitBucket repository being set to private whilst having to use a username/password combination for authentication.

| [Previous Using Custom Resource Status Plugin and Scale Agent leads to An attempt was made to call a method th](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/use-custom-resource-status-plugin-attempt.md) | [Next Users are Unable to Unlock a Spinnaker Pipeline through the Console - Unlock via UI unchecked](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/users-are-unable-to-unlock-a-spinnaker-pipeline-through-the-console-unlock-via-ui-unchecked.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.