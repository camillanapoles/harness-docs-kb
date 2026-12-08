---
title: "enable-external-spring-cloud-config-server"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/enable-external-spring-cloud-config-server.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Ever since Spinnaker version 1.15 there has been an ability for dynamic account configuration through an embedded spring cloud config server in each of the Spinnaker microservices. However, there are some drawbacks: What if you want to use an existing spring cloud config server?
- Since each microservice has it's own spring cloud config server embedded and the embedded config server automatically disables the spring cloud **client** functionality this can be very difficult to setup What if you want to use a supported backend to spring cloud config server like credhub or JDBC?
- The embedded spring cloud config server is only a subset of the spring cloud config server functionality and can only use the git and/or vault backend

### CauseDirect link to heading(cause)

N/A

| [Previous Enable Detailed Logging / Debugging Mode in Spinnaker Environment Service](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enable-detailed-logging-debugging-mode-in-spinnaker-environment-service.md) | [Next Enable two pipelines to run as Mutually Exclusive](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enable-two-pipelines-to-run-as-mutually-exclusive.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.