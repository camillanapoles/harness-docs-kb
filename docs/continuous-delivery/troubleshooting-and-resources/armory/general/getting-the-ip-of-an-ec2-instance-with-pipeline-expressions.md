---
title: "getting-the-ip-of-an-ec2-instance-with-pipeline-expressions"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/getting-the-ip-of-an-ec2-instance-with-pipeline-expressions.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Question How do I get the IP of an instance in an ASG through a Pipeline Expression in Spinnaker? Answer You can’t get the IP address of instance through pipeline expressions, however, you can get the Instance ID and pass it to something like Jenkins and script a job to get the IP Address. Generally speaking you should not be accessing an instance by IP address, because you never know when an IP address might change. Example Of Getting Instance ID With A Pipeline Expression `${#stage('stage name')['id']}`

| [Previous General Spinnaker Optimization Suggestions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/general-spinnaker-optimization-suggestions.md) | [Next GitHub Changed \(default\) Base Branch from "master" to "main"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/github-changed-default-base-branch-from-master-to-main.md) |

Last updated 1 month ago

Was this helpful?