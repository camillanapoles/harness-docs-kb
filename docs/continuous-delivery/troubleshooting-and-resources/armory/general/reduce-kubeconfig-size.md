---
title: "reduce-kubeconfig-size"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/reduce-kubeconfig-size.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

If you’re seeing issues with halyard taking forever or complaining that your kubeconfig is too large, it may be worth reducing your kubeconfig or removing unnecessary certificate authorities from your kubeconfig.

### CauseDirect link to heading(cause)

Kubeconfig file sizes can cause a long time to load because of the way kubeconfig yaml files are parsed

| [Previous Redis to SQL Migration- Can't see old history](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/redis-to-sql-migration-cant-see-old-history.md) | [Next Reducing AWS EKS get-token Calls Made by Kubectl](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/reducing-aws-eks-get-token-calls-made-by-kubectl.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.