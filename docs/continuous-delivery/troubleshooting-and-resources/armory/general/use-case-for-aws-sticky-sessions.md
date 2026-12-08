---
title: "use-case-for-aws-sticky-sessions"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/use-case-for-aws-sticky-sessions.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When using a \*\*Red/Black \(Blue/Green\) deployment strategy \*\*all new AWS EC2 instances are added to the same load balancer target group and traffic equally distributes across new and old versions, then the old version deletes as expected.Then the following happens:
- An instance from the new Auto Scaling Group \(ASG\) becomes healthy.\* The load balancer sends traffic to it.\* It responds with the link to a JavaScript file.\* The load balancer chooses an instance from the old ASG and sends traffic to it, but this instance does not have this script.\* Users get `404 errors` in their browser.

### CauseDirect link to heading(cause)

The sessions on the load balancer drop, causing the errors.

| [Previous Upgrading an EKS Cluster](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/upgrading-an-eks-cluster.md) | [Next Use Custom Images with Halyard \(Public and Private Docker Registry\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/use-custom-images-with-halyard-public-and-private-docker-registry.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.