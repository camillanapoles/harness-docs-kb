---
title: "spinnaker-timesout-after-60000-milliseconds-when-updating-to-spinnaker-2-19-x-from-2-18-x-or-lower"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-timesout-after-60000-milliseconds-when-updating-to-spinnaker-2-19-x-from-2-18-x-or-lower.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Spinnaker errors out when upgrading to a new version. Issue occurs only when going to 2.19.x. It does not happen when downgrading below 2.18.x nor does it happen when going from a lower version than 2.18.x to 2.18.x Halyard log will show an error similar to: `Interrupting task [Generate config] (**************) - RUNNING that timed out after 60000 millis.`

### CauseDirect link to heading(cause)

There can be multiple reasons for this issue to occur. How Spinnaker handles kubeconfig files is different starting in 2.19.x. This is due to a regression bug found in Halyard 1.8.x, and it may only download one kubeconfig file because the decryption is not being done by Halyard. With Spinnaker 2.19.x forward, the bug may cause Halyard to attempt to download all kubeconfig files, increasing the chance of Network Latency Errors/Failures.

| [Previous Spinnaker Timeout Issues with Scale Agent- Increasing gRPC Message Size](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-timeout-issues-with-scale-agent-increasing-grpc-message-size.md) | [Next Splunk AMI Issues - IO WAIT Warning, Connection Lost/Splunk Crashed with Splunk Service](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/splunk-ami-issues-io-wait-warning-connection-lost-splunk-crashed-with-splunk-service.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.