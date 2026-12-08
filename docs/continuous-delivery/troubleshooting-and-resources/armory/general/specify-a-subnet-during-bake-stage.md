---
title: "specify-a-subnet-during-bake-stage"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/specify-a-subnet-during-bake-stage.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

There may be occasions where it’s useful to specify the subnet used in your Bake stage. Targeting a specific subnet can ensure your [Packer Builders](https://developer.hashicorp.com/packer/docs/builders) \(which Spinnaker relies on for baking images\) are assigned a subnet which meets the requirements of the network \(e.g. a subnet which does not auto-assign a public IP\). Specifying a subnet is handled through the `Extended Attributes` of the Bake stage’s Bake Configuration. You will need to know the `id` of your subnet and associate it with the `aws_subnet_id` key.

| [Previous sourceAMI Must be Defined in Two Areas if a template JSON is used in AWS bakes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/sourceami-must-be-defined-in-two-areas-if-a-template-json-is-used-in-aws-bakes.md) | [Next SpEL expression failure interpreting dollar sign bracket with Terraform Templates](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spel-expression-failure-interpreting-with-terraform-templates.md) |

Last updated 4 days ago

Was this helpful?