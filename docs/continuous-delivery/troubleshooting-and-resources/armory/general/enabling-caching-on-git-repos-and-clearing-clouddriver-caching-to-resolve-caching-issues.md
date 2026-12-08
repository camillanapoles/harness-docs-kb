---
title: "enabling-caching-on-git-repos-and-clearing-clouddriver-caching-to-resolve-caching-issues"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/enabling-caching-on-git-repos-and-clearing-clouddriver-caching-to-resolve-caching-issues.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

In Spinnaker From Spinnaker 1.26, support was added for "caching" git repositories. This allows the behavior only to clone the repo the first time it is needed. In subsequent updates, Clouddriver completes a `git pull` only download updates. This is expected to dramatically improve execution times and reliability when working with big repositories.

### PrerequisitesDirect link to heading(prerequisites)

A valid Github account connection to the Spinnaker environment

### InstructionsDirect link to heading(instructions)

This is an opt-in feature that is disabled by default. To enable it, administrators need to add the following change to the Clouddriver profile configuration:

```bash
apiVersion: spinnaker.armory.io/v1alpha2
kind: SpinnakerService
metadata:
 name: spinnaker
spec:
 spinnakerConfig:
  profiles:
   clouddriver:
    artifacts:
     gitrepo:
      clone-retention-max-bytes: 5221225472
      clone-retention-minutes: -1
``` 
Please note:
A Git error can happen when the local repository (e.g., the cloned version in Clouddriver) has an entirely different history from the remote one.
Sometimes the repo/branch deployed and then pushed in the remote has a commit that involves changing the history of the commits etc. In such a case, an error can occur caused by an irreconcilable change. A Clouddriver restart will fix the issue since all the local repositories (in the Clouddriver pods) will be purged from the local storage. They will undergo an initial caching routine again upon restart.
```
| [Previous Enable two pipelines to run as Mutually Exclusive](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enable-two-pipelines-to-run-as-mutually-exclusive.md) | [Next Enabling the Managed Pipeline Templates UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enabling-the-managed-pipeline-templates-ui.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.