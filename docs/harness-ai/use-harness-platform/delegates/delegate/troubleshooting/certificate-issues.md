---
title: "certificate-issues"
path: /harness-ai/use-harness-platform/delegates/delegate/troubleshooting/certificate-issues.md
depth: 5
in_degree: 1
out_degree: 3
images_b64: 0
---
## TroubleshootingDirect link to heading(troubleshooting)

### Delegate fails to registerDirect link to heading(delegate-fails-to-register)

In some scenarios, the delegate might start to register and then fail. There are two common exceptions that might occur: an `SSLHandshakeException` and a signature check failure.

#### Handshake exceptionDirect link to heading(handshake-exception)

You might experience a `javax.net.ssl.SSLHandshakeException: unable to find valid certification path to requested target` exception.

This typically means the Java truststore file doesn't have the required certificate to connect to Harness Manager because of a missing Certificate Authority \(CA\).

**Handshake exception solutions**

To resolve the handshake exception, do the following:
1. Run to the command below to test the certificate chain you used to install Harness Manager.
```
curl -cacerts path/to/ca-certs/file https://<MANAGER_HOST>/api/account/<ACCOUNT_ID>/status
```
2. Install the certificate on the delegate. Go to [Install delegates with custom certificates](../../../../../harness-ai/use-harness-platform/delegates/delegate/secure-delegates/install-delegates-with-custom-certs.md) to install it.
3. Follow the appropriate steps below, based on whether you use the OpenSSL tool.

Use the OpenSSL tool

To use the OpenSSL tool, do the following:
1. Exec into the delegate pod.
2. Run the command below to get all the certificates in the path.
```
openssl s_client -showcerts -servername <fqdn> -connect <fqdn>:443
```
The output will look similar to the example below.
```
CONNECTED(00000003)
depth=0 C = US, ST = CA, L = San Jose, O = Harness Test, OU = Test, CN = *.test.harness.io, emailAddress = test-no-reply@harness.io
verify error:num=18:self signed certificate
verify return:1
depth=0 C = US, ST = CA, L = San Jose, O = Harness Test, OU = Test, CN = *.test.harness.io, emailAddress = test-no-reply@harness.io
verify return:1
---
Certificate chain
0 s:C = US, ST = CA, L = San Jose, O = Harness Test, OU = Test, CN = *.test.harness.io, emailAddress = test-no-reply@harness.io
i:C = US, ST = CA, L = San Jose, O = Harness Test, OU = Test, CN = *.test.harness.io, emailAddress = test-no-reply@harness.io
-----BEGIN CERTIFICATE-----
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
-----END CERTIFICATE-----
1 s:C = US, ST = CA, L = San Jose, O = Harness Test, OU = Test, CN = *.test.harness.io, emailAddress = test-no-reply@harness.io
i:C = US, ST = CA, L = San Jose, O = Harness Test, OU = Test, CN = *.test.harness.io, emailAddress = test-no-reply@harness.io
-----BEGIN CERTIFICATE-----
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
-----END CERTIFICATE-----
---
Server certificate
subject=C = US, ST = CA, L = San Jose, O = Harness Test, OU = Test, CN = *.test.harness.io, emailAddress = test-no-reply@harness.io
issuer=C = US, ST = CA, L = San Jose, O = Harness Test, OU = Test, CN = *.test.harness.io, emailAddress = test-no-reply@harness.io
---
No client certificate CA names sent
Peer signing digest: SHA256
Peer signature type: RSA-PSS
Server Temp Key: X25519, 253 bits
---
SSL handshake has read 2443 bytes and written 397 bytes
Verification error: self signed certificate
---
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
Server public key is 2048 bit
Secure Renegotiation IS NOT supported
Compression: NONE
Expansion: NONE
No ALPN negotiated
Early data was not sent
Verify return code: 18 (self signed certificate)
---
connect to smp.test.harness.io
```
3. Copy the `BEGIN CERTIFICATE` and `END CERTIFICATE` blocks into a new `cacerts.pem` file.
4. Add the CA certificates to the delegate. Go to [Install delegates with custom certificates](../../../../../harness-ai/use-harness-platform/delegates/delegate/secure-delegates/install-delegates-with-custom-certs.md) to add them.

When the OpenSSL tool isn't present

To resolve the exception when OpenSSL tool isn't present, do the following:
1. Try to install OpenSSL.
  1. Exec into the delegate.
  2. Run the following.
Depending on your environment, OpenSSL installation may not succeed.
  3. If the installation succeeds, following the OpenSSL steps above. If the installation fails, continue with the steps below.
2. Use the cURL commands below to find the issuers that are missing in your CA bundle. Find the certificate for each issuer by going to the domain in your browser and downloading the certificate.
3. Turn on the SSL debug log by setting the `JAVA_OPTS` environment variable when installing delegate.

#### Signature check failureDirect link to heading(signature-check-failure)

In some scenarios, you might experience a `signature check failed: Signature length not correct: got 512 but was expecting 256` exception.

This exception occurs because the length of the public key is not the same as the length of the signature. During the TLS handshake, the signature received by the delegate \(client side\) is the certificate sent by the server. The public key is from the truststore file where the delegate loads during startup. The issue can occur when the delegate is not installed with CA certificates that match the server side correctly.

**Signature check failure solution**

The solution is similar to resolving the handshake exception. Follow the to find the correct CA certs to install.

### Certificate inspection commandsDirect link to heading(certificate-inspection-commands)

The following commands can help you inspect your certificates.

#### Inspect a certificate chain - x509 PEM fileDirect link to heading(inspect-a-certificate-chain-x509-pem-file)

#### Inspect a truststore fileDirect link to heading(inspect-a-truststore-file)

### Import x509 certs into a truststore fileDirect link to heading(import-x509-certs-into-a-truststore-file)

Keytool cannot import an entire PEM file with multiple certs. If a CA bundle file has multiple PEM blocks, you must divide each block into an individual file, and run the command below.

To divide a CA bundle file into individual files, run the command below.

### Certificate issues when using vanity URLsDirect link to heading(certificate-issues-when-using-vanity-urls)

If you encounter certificate errors with a vanity URL \(`*.harness.io`\) that was working fine with `app.harness.io`, follow these steps:
1. **Generate Certificates for the Vanity URL:**
  - Generate SSL/TLS certificates for the specific vanity URL \(`*.harness.io`\).
  - Ensure they are correctly signed by a trusted Certificate Authority \(CA\) or configured as trusted if self-signed.
2. **Mount the Certificates:**
  - Use the [Harness documentation](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/configure-a-kubernetes-build-farm-to-use-self-signed-certificates.md) to mount the certificates in your Kubernetes build infrastructure.
3. **Override Configuration in Delegate YAML:**
  - Update the delegate YAML to override `MANAGER_HOST_AND_PORT` URL:
  - Ensure that the delegate is restarted after making these changes to apply the new configuration.

Following these steps should resolve the certificate errors with your vanity URL.

| [Previous Troubleshooting](../../../../../harness-ai/use-harness-platform/delegates/delegate/troubleshooting.md) | [Next Delegate 3.x \(Closed Beta\)](../../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta.md) |

Last updated 1 month ago

Was this helpful?
```
microdnf install openssl
```
```bash
curl -vk <YOUR_URL>
```
```
JAVA_OPTS="-Djavax.net.debug=all"
```
```bash
Keytool -printcert -file /path/to/cert
```
```bash
openssl x509 -text -noout -in certificate.pem
```
```bash
keytool -list -v -keystore /path/to/truststore
```
```bash
keytool -noprompt -import -trustcacerts -file <path/to/cert/file> -alias <UNIQUE_NAME> -keystore <path/to/truststore/file> -storepass changeit
```
```bash
csplit -z ca-bundle.crt /#/ '{*}'.   # split to multiple files\
sed -i '/^$/d' xx*           # remove blank lines
```
```
MANAGER_HOST_AND_PORT: https://YOUR_SUBDOMAIN.harness.io/gratis
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides solutions for common delegate certificate issues.