---
title: "continuous-warning-messages-http-exception-streamexception-received-data-frame"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/continuous-warning-messages-http-exception-streamexception-received-data-frame.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization may encounter this warning upon upgrading the Armory Agent \+ Plugin. This article is based on an upgrade to Armory Agent 0.8.25 and Plugin version to 0.5.30.

```
WARN  --- [-worker-ELG-3-1] i.g.n.s.io.grpc.netty.NettyServerStream : [] Exception processing message
io.grpc.StatusRuntimeException: RESOURCE_EXHAUSTED: gRPC message exceeds maximum size 4194304: 6027014
```
This warning will continue and fill logs. This noise can be detrimental to other attempts to triage and resolve issues, as well as drain resources.

### CauseDirect link to heading(cause)

Armory is still determining the exact cause of this warning, but our research leads us to believe it is the verbosity from a `gRPC dependency`. This is being looked at from a deeper code level, and the work to prevent this warning from happening is in our backlog of work.

| [Previous Container Image cannot be selected](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/container-image-cannot-be-selected.md) | [Next Contributing to OSS Spinnaker \(Plugins and Donations of Code\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/contributing-to-oss-spinnaker-plugins-and-donations-of-code.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.