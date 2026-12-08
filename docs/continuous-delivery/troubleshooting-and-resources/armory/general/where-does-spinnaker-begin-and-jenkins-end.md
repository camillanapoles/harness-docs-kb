---
title: "where-does-spinnaker-begin-and-jenkins-end"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/where-does-spinnaker-begin-and-jenkins-end.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
#### Question:Direct link to heading(question)

Where does Spinnaker begin and Jenkins end?

#### Answer:Direct link to heading(answer)

Spinnaker is not a build server. It was never designed that way. While in theory Spinnaker could implement its own service that acts as a build server, there is no need to do this. Spinnaker takes advantage of the existing Jenkins ecosystem and uses Jenkins behinds the scenes. Spinnaker was designed from the ground up to be a cloud deployment tool combining Continuous Integration and Continuous Delivery. This means that instead of just executing arbitrary tasks, it has first class support for cloud concepts.

| [Previous When deploying ECS, Subnets and VPC will not populate in the UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/when-deploying-ecs-subnets-and-vpc-will-not-populate-in-the-ui.md) | [Next While using Armory ARM-CLI, Cannot Refer to PipelineID](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/while-using-armory-arm-cli-cannot-refer-to-pipelineid.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.