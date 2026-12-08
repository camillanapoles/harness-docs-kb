---
title: "app-engine-deployments"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/app-engine-deployments.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### Using Artifacts:Direct link to heading(using-artifacts)

Then for config files you need to create a new artifact using for example the github artifact file type. Point it to your `app.yaml` file with the configuration of your application and click Done. Then make sure to click Save.

### Using Text:Direct link to heading(using-text)

Click the `Add Config File` button and paste your configuration in the text box.**Notes:** On Armory 2.21.2, Artifact visuals on this UI is really buggy, when clicking the Server Group to edit it, it will not show any previous Artifacts saved. You can see them for edit purposes on the JSON view of the stage. A stage JSON looks like:

```
{
 "clusters": [
  {
   "account": "my-appengine-account",
   "application": "appenginetest",
   "branch": "master",
   "cloudProvider": "appengine",
   "configArtifacts": [
    {
     "artifact": {
      "artifactAccount": "github-for-terraform",
      "id": "ab4aac91-af2e-4fdf-b15f-e9c79cbe569a",
      "name": "app.yaml",
      "reference": "https://api.github.com/repos/armory-io/redblue/contents/app.yaml"",
      "type": "github/file",
      "version": "master"
     }
    }
   ],
   "configFiles": [],
   "fromArtifact": false,
   "gitCredentialType": "HTTPS_GITHUB_OAUTH_TOKEN",
   "interestingHealthProviderNames": [],
   "promote": true,
   "provider": "appengine",
   "region": "us-central",
   "repositoryUrl": "https://github.com/karlomendozaarmory/appengine.git"",
   "sourceType": "git",
   "stack": "nginx"
  }
 ],
 "name": "Deploy",
 "type": "deploy"
}
```
| [Previous An Explanation of MySQl/PostGres Tables Involved in Armory Agent for Kubernetes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/an-explanation-of-mysql-postgres-tables-involved-in-armory-agent-for-kubernetes.md) | [Next Applying Custom Sizes to Services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/applying-custom-sizes-to-services.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

To deploy to App Engine using different repositories for code and `app.yaml` file you need to configure the Git Repository Url pointing to your code repository.