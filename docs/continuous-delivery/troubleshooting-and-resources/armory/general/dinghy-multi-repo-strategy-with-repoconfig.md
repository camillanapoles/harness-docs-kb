---
title: "dinghy-multi-repo-strategy-with-repoconfig"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-multi-repo-strategy-with-repoconfig.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## ... other config ...Direct link to heading(other-config)

repoConfig:
- provider: github repo: my-repository branch: my-branch
- provider: github repo: another-repository branch: another-branch

## ... other config ...Direct link to heading(other-config-1)

**This feature assumes that elements of**`**repoConfig**`**are unique over the union of**`**provider**`**and**`**repository**`**keys**. In other words, if duplicate pairs of `provider` and `repo` keys are defined, the user will see unexpected behavior. Let's consider the following config:

## ... other config ...repoConfig: - provider: github repo: my-repository branch: my-branch - provider: github repo: my-repository branch: another-branch\ ... other config ...Direct link to heading(other-config-repoconfig-provider-github-repo-my-repository-branch-my-branch-provider-github-repo-my)

In this example, Dinghy would read `repoConfig` and *always choose the first definition* because it will match `github` and `my-repository` in the first element. Since YAML lists are order preserving, the user will never see `another-branch` events processed, only validated.

### PrerequisitesDirect link to heading(prerequisites)

Users have Dinghy configured and are trying to make use of RepoConfig correctly.

### InstructionsDirect link to heading(instructions)

As most organizations would be utilizing different applications for different environments, the solution might look like the following:

└── my-github-organization \# the webhook on this repository points to the users dev Spinnaker instance ├── dinghy-dev │ ├── app4 \# this app passes "dev" and "dev-account" variables to modules │ ├── app5 │ └── app6 \# modules are parameterized over environment \# and Spinnaker account ├── dinghy-modules │ ├── bake.stage │ ├── canary.stage │ └── deploy.stage \# the webhook on this repo points to the users nonprod Spinnaker instance ├── dinghy-nonprod │ ├── app1 \# this app passes "nonprod" and "nonprod-account" variables to modules │ ├── app2 │ └── app3 \# the webhook on this repo points to the users prod Spinnaker instance └── dinghy-prod ├── app7 \# this app passes "prod" and "prod-account" variables to modules ├── app8 └── app9

With this setup the organization can break up their instances but still point to the same dinghy-modules within the organization.

| [Previous Dinghy in 2.26 tries to validate README.md as a module](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-in-2-26-tries-to-validate-readme-md-as-a-module.md) | [Next Dinghy rendering failures - Forbidden- Access denied to application \(Access Rights Verified\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-rendering-failures-forbidden-access-denied-to-application-access-rights-verified.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### IntroductionDirect link to heading(introduction)

`RepoConfig` is intended to allow users to configure repositories to use a branch other than `master` or `main`. A sample is provided below: