---
title: "error-algorithm-hmacpbesha256-not-available-when-inserting-tls-certificates-into-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/error-algorithm-hmacpbesha256-not-available-when-inserting-tls-certificates-into-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When generating TLS certificates using the [Generate Certificates Armory Doc](https://docs.armory.io/continuous-deployment/armory-admin/generating-certificates/), after inserting these certificates into the Spinnaker configuration, Gate and other services are logging the below error `java.io.IOException: Integrity check failed: java.security.NoSuchAlgorithmException: Algorithm HmacPBESHA256 not available`

### CauseDirect link to heading(cause)

This is due to a mismatch of Java versions. Armory currently runs on Java 11 and the commands used in the [Generate Certificates Doc](https://docs.armory.io/continuous-deployment/armory-admin/generating-certificates/) will use the local Java version to generate certificates. Specifically, the SHA256 signing algorithm that newer Java versions are using will not always be backwards compatible with Java 11.

| [Previous Enabling the Managed Pipeline Templates UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enabling-the-managed-pipeline-templates-ui.md) | [Next Error calling module- error rendering imported module 'pipeline/....module.json'- invalid character](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/error-calling-module-error-rendering-imported-module-pipeline-module-json-invalid-character.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.