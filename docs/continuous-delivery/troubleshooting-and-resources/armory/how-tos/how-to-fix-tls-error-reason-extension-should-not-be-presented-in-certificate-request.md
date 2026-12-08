---
title: "how-to-fix-tls-error-reason-extension-should-not-be-presented-in-certificate-request"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-fix-tls-error-reason-extension-should-not-be-presented-in-certificate-request.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When Spinnaker attempts to connect to any client services behind a TLS endpoint, you receive the following error: `Reason: extension (5) should not be presented in certificate_request`

### CauseDirect link to heading(cause)

It may be related to a Java and Go bug mentioned here: [https://github.com/golang/go/issues/35722\#issuecomment-557209799](https://github.com/golang/go/issues/35722#issuecomment-557209799).

| [Previous How to Find the TAM/Account Executive/Sales Engineer/Solutions Architect for an Account](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-find-the-tam-account-executive-sales-engineer-solutions-architect-for-an-account.md) | [Next How to get a list of all executions of a given application via API calls](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-get-a-list-of-all-executions-of-a-given-application-via-api-calls.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.