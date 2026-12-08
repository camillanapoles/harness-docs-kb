---
title: "uninstalling-armory-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/uninstalling-armory-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

The following information explains how uninstall Armory Spinnaker from an environment.

### PrerequisitesDirect link to heading(prerequisites)

Administration access

### InstructionsDirect link to heading(instructions)

**Uninstall Armory Spinnaker installed using Armory Operator** All Armory Spinnaker components are installed inside the namespace specified by the user during installation. To uninstall Armory Spinnaker, simply delete the namespace using the following commands:

`kubectl -n delete spinnakerservice spinnaker`

More information in the link below: [https://docs.armory.io/docs/installation/armory-operator/op-manage-spinnaker/\#delete-armory-enterprise](https://docs.armory.io/continuous-deployment/installation/armory-operator/op-manage-spinnaker/#delete-armory-enterprise) Please note that resources deployed with Armory Spinnaker may continue to remain even after removal. Admins should seek to remove all pipelines and resources, or transfer their management before removing Spinnaker. **Uninstall Armory Spinnaker installed using Halyard** If Halyard was installed on Linux/MacOS, run the following commands:

`hal deploy clean`

`sudo ~/.hal/uninstall.sh`

If Halyard was installed using Docker, simple delete the running halyard Docker container using the following commands:

`docker rm halyard`

More information in the link below: [https://spinnaker.io/docs/setup/install/halyard/\#uninstall-halyard-from-debianubuntu-or-macos](https://spinnaker.io/docs/setup/install/halyard/#uninstall-halyard-from-debianubuntu-or-macos) [https://spinnaker.io/docs/setup/install/halyard/\#uninstall-halyard-from-docker](https://spinnaker.io/docs/setup/install/halyard/#uninstall-halyard-from-docker) Please note that resources deployed with Armory Spinnaker may continue to remain even after removal. Admins should seek to remove all pipelines and resources, or transfer their management before removing Spinnaker.

| [Previous Unexpected stale read warning-level messages in Front50 logs](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unexpected-stale-read-warning-level-messages-in-front50-logs.md) | [Next Unlock the DATABASECHANGELOGLOCK Table](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unlock-the-databasechangeloglock-table.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.