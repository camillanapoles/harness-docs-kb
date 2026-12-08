---
title: "leverage-spinnaker-api-to-pull-a-list-of-pipelines"
path: /continuous-delivery/troubleshooting-and-resources/armory/leverage-spinnaker-api-to-pull-a-list-of-pipelines.md
depth: 3
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The following is a walk through of a general concept of how to leverage Spinnaker API calls \([https://spinnaker.io/reference/api/](https://spinnaker.io/docs/reference/api/)\) to pull a list of Running Pipelines. The output of the call would then need to be interpreted as needed, or it can be used to provide a single snapshot of this information.

The process is repeatable and is useful for tasks such as checking for pipelines that have not completed/stopped before performing maintenance on the environment, or checking for pipelines before performing upgrades to the environment

| [Previous How to utilize Canary analysis in other Applications within Spinnaker](../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-utilize-canary-analysis-in-other-appications-within-spinnaker.md) | [Next Troubleshooting Harness](../../../continuous-delivery/troubleshooting-and-resources/troubleshooting-nextgen.md) |

Last updated 4 days ago

Was this helpful?