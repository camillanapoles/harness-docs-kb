---
title: "dinghy-fails-to-create-pipelines-in-armory-2-19-8-and-prior"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-fails-to-create-pipelines-in-armory-2-19-8-and-prior.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Dinghy is failing to create pipelines in Spinnaker version 2.19.8, but the same Dinghyfile is creating applications on Spinnaker version 2.20.5 or above. The organization has restrictions to stay on 2.19.x for the near future and needs Dinghy to work. Errors in logs will look something like this `time=“******************” level=error msg="Failed to parse dinghyfile Dinghyfile: invalid character '{' looking for beginning of object key string"`

### CauseDirect link to heading(cause)

Local modules were added into dinghy on Armory version 2.19.9.2.19.8 and below will fail to properly parse the dinghy file leading to failure. Dinghy modules can be updated individually as a stopgap measure before upgrading beyond 2.19.x Dinghy image for 2.19.9 is \*[docker.io/armory/dinghy:2.19.13](http://docker.io/armory/dinghy:2.19.13) \*

| [Previous Dinghy Crashloop When Using Redis \(Loss of connectivity/Loss of relationship\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-crashloop-when-using-redis-loss-of-connectivity-loss-of-relationship.md) | [Next Dinghy file does not update pipelines in Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-file-does-not-update-pipelines-in-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.