---
title: "initiated-login-does-not-work-with-saml-2-0"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/initiated-login-does-not-work-with-saml-2-0.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If you’ve set up SAML 2.0 authentication for your Spinnaker cluster and are able to login when your Identity Provider \(iDP, ADFS/okta/etc.\), but aren’t able to login when the Service Provider \(SP, Spinnaker\) initiates the login, try the following:y `keytool -export -keystore saml.jks -alias saml -file spinnaker-saml.cer` Then import/configure the exported `spinnaker-saml.cer` in your iDP for the SAML application you created. Essentially, Gate is signing the requests with the Java Keystore and the iDP doesn’t know how to understand the signed requests until it is aware of the signing certificate. This is somewhat documented [here](https://spinnaker.io/docs/setup/other_config/security/authentication/saml/#identity-provider-setup).

| [Previous Ingesting Metrics from Observability Plugin to Datadog](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ingesting-metrics-from-observability-plugin-to-datadog.md) | [Next Instance is not healthy but the deployment shows as succeeded](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/instance-is-not-healthy-but-the-deployment-shows-as-succeeded.md) |

Last updated 4 days ago

Was this helpful?