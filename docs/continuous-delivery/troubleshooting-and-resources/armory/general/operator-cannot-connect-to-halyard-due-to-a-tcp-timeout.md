---
title: "operator-cannot-connect-to-halyard-due-to-a-tcp-timeout"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/operator-cannot-connect-to-halyard-due-to-a-tcp-timeout.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

While attempting to deploy Spinnaker using Operator, the process may fail with the following TCP timeout error message displayed in Operator's pod logs: `{"level":"error","ts":1636061223.53345,"logger":"controller-runtime.controller","msg":"Reconciler error","controller":"spinnakerservice-controller","request":"spinnaker-service/spinnaker","error":"Post http://localhost:/v1/config/deployments/manifests: dial tcp :: i/o timeout"`

### CauseDirect link to heading(cause)

The Spinnaker Operator container is based on an ***Alpine Linux*** distribution. Alpine does not, by default, include `/etc/nsswitch.conf`. Golang, in the absence of `/etc/nsswitch.conf`, defaults to a DNS-first lookup and will exhaust DNS lookups on any hostname, including `localhost`, before it falls back to using `/etc/hosts` for hostname lookup. If an entry for `localhost` is configured/mapped within the DNS server for the cluster in question, when Operator starts, it performs a DNS look-up for `localhost`. This catches the DNS entry for `localhost.`, which resolves to an IP address displayed in the timeout error message. This IP does not exist, and since it is not running Halyard, it results in a TCP timeout.

| [Previous OpenShift- How to supply the complete certificate chain](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/openshift-how-to-supply-the-complete-certificate-chain.md) | [Next Operator error when performing a Spinnaker upgrade in an air-gapped environment](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/operator-error-when-performing-a-spinnaker-upgrade-in-an-air-gapped-environment.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.