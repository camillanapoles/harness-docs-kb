---
title: "openshift-how-to-supply-the-complete-certificate-chain"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/openshift-how-to-supply-the-complete-certificate-chain.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Validator error when attempting to apply changes: `certificate signed by unknown authority`

### CauseDirect link to heading(cause)

OpenShift is not supplying the full certificate chain for verifying the certificate from the server.The issue occurs when a user's certificate originates from Kubernetes in the `kubeconfig` file \(base64 encoded PEM format certs\).The **OpenShift cluster** includes the **leaf cert**, which is used by the API server. A number of supporting certs in the `kubeconfig` file are also provided, but not the certificates needed to verify the **leaf cert**.

| [Previous Opa Policy Deployment Error- Failed to shutdown server gracefully](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/opa-policy-deployment-error-failed-to-shutdown-server-gracefully.md) | [Next Operator cannot connect to Halyard due to a TCP timeout](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/operator-cannot-connect-to-halyard-due-to-a-tcp-timeout.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.