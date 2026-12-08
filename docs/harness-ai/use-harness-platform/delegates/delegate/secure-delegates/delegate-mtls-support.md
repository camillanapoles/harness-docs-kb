---
title: "empty"
path: /harness-ai/use-harness-platform/delegates/delegate/secure-delegates/delegate-mtls-support.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
# empty
EOF
```
```bash
openssl req -new -config "client.cnf" -nodes -out "client.csr" -keyout "client.key"
```
```bash
openssl x509 -req -sha256 -days 9999 -extfile client.cnf -extensions v3_req \
-CAcreateserial -CA "ca.crt" -CAkey "ca.key" \
-in "client.csr" -out "client.crt"
```
```bash
kubectl create secret -n <delegate namespace> generic client-certificate \

--from-file client.crt=client.crt \

--from-file client.key=client.key
```
```
    - name: DELEGATE_CLIENT_CERTIFICATE_PATH
value: "/etc/mtls/client.crt"
    - name: DELEGATE_CLIENT_CERTIFICATE_KEY_PATH
value: "/etc/mtls/client.key"
```
```
volumeMounts:
     - mountPath: /etc/mtls
name: client-certificate
readOnly: true
```
```
volumes:
    - name: client-certificate
secret:
secretName: client-certificate
defaultMode: 400
```
```
clientCertificateFilePath: /etc/mtls/client.crt
clientCertificateKeyFilePath: /etc/mtls/client.key
```
```
       - name: client-certificate
mountPath: /etc/mtls
readOnly: true
```
```
      - name: client-certificate
secret:
secretName: client-certificate
```
```bash
helm upgrade -i helm-delegate --namespace <delegate namespace> --create-namespace \

harness-delegate/harness-delegate-ng \

--set delegateName=<delegate name> \

--set accountId=<account ID> \

--set delegateToken=<delegate token> \

--set managerEndpoint=https://<vanity_url>.harness.io:8443 \

--set delegateDockerImage=harness/delegate:yy.mm.verno \

--set mTLS.secretName=client-certificate \

--set replicas=1 \

--set upgrader.enabled=true
```
```bash
docker run -d --cpus=1 --memory=2g -u root -v <path to client certificate>:/etc/mtls/client.crt -v <path to client key>:/etc/mtls/client.key \

-e DELEGATE_NAME=docker-delegate \

-e NEXT_GEN="true" \

-e DELEGATE_TYPE="DOCKER" \

-e ACCOUNT_ID=<account ID> \

-e DELEGATE_CLIENT_CERTIFICATE_PATH=/etc/mtls/client.crt \

-e DELEGATE_CLIENT_CERTIFICATE_KEY_PATH=/etc/mtls/client.key \

-e DELEGATE_TOKEN=<delegate token> \

-e MANAGER_HOST_AND_PORT=https://<vanity_url>.harness.io:8443 harness/delegate:yy.mm.verno
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Mutual TLS \(mTLS\) secures communication between Harness delegates and the Harness platform by requiring both the client and server to verify each other's identity. This page explains how to generate the required certificates, configure mTLS on your Harness account, and enable mTLS on Kubernetes, Helm, and Docker delegates.
* * *

### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you configure mTLS on a delegate, ensure you have the following:
- **Harness account with mTLS enabled**: Contact [Harness Support](mailto:support@harness.io) to enable mTLS for your account. This is an advanced feature that requires configuration by Harness.
- **Delegate with modern image format**: The delegate must use an image tag in `yy.mm.xxxxx` format. Legacy delegates are not supported. Go to [Delegate image types](../../../../../harness-ai/use-harness-platform/delegates/delegate/delegate-concepts/delegate-image-types.md) to understand delegate image formats.
- **Access to delegate YAML**: Ability to edit the delegate manifest \(Kubernetes\), Helm values, or Docker run command.
- **OpenSSL installed**: Generated CA and client certificates.
- **Account vanity URL**: Your Harness account's custom vanity URL \(for example, `customer-acme.harness.io`\). Contact Harness Support if you do not know your vanity URL.
* * *

### Understand mTLSDirect link to heading(understand-mtls)

mTLS is part of the TLS \(Transport Layer Security\) protocol, which allows the server to verify the authenticity of the client. To achieve that, the client has to provide a client certificate during the TLS handshake, which is verified by the server using a previously configured CA certificate.

Due to security reasons, every customer must create their own CA certificate and signed client certificates. Harness verifies the client certificate at your account's mTLS endpoint, which is your account's vanity URL on port `8443` \(for example, `https://<vanity_url>.harness.io:8443`\).

Harness supports the following mTLS modes:
- **LOOSE**: Both non-mTLS and mTLS delegates are accepted.
- **STRICT**: Only mTLS delegates are accepted. Any non-mTLS delegates are blocked.

**LEGACY**`*.AGENT.HARNESS.IO`**ENDPOINTS**

Accounts onboarded before the current rollout use a dedicated per-account endpoint of the form `<subdomain>.agent.harness.io` \(for example, `customer1.agent.harness.io`\), without the `:8443` port. These endpoints continue to work, so **existing setups do not need to change**. However, **all new mTLS setups use your account's vanity URL on port**`8443` \(`https://<vanity_url>.harness.io:8443`\) and no longer require a dedicated `*.agent.harness.io` subdomain. If you have a legacy `.agent.harness.io` setup, keep using it unless Harness Support advises you to migrate.
* * *

### Create a CA certificate and a client certificateDirect link to heading(create-a-ca-certificate-and-a-client-certificate)

Harness does not create or distribute the CA and client certificates that are used for mTLS. You must set up the certificates and configure your delegate to use them as part of an mTLS connection.

Project-level certificates are not supported for mTLS delegates. Only one CA certificate is supported per account. This means you cannot have multiple project or organization level CA certificates.

The one-certificate-per-account restriction applies to the CA certificate \(the trust anchor you register with Harness\), not to individual client certificates. You can generate as many distinct `client.crt`/`client.key` pairs as you need from the same CA. For example, you can issue one pair per delegate or per zone. Harness verifies only that each presented client certificate was signed by your registered CA.

In the following examples, OpenSSL is used to create the required certificates. For the `Subject`, use the text of your choice. It does not have to match the mTLS DNS name or contain `harness.io`.

#### Create a CA certificateDirect link to heading(create-a-ca-certificate)

Use the following OpenSSL command to create a test CA certificate with no password and 25\+ years of validity. You must provide the public portion of the CA certificate \(`ca.crt`\) to Harness to enable mTLS.

#### Create a client certificateDirect link to heading(create-a-client-certificate)

Follow these steps to create a client certificate signed by your CA certificate.
1. Create the configuration used to create the client certificate:
2. After the configuration file has been created, create a new certificate signing request together with the key pair:
3. Using the previously created CA certificate with the certificate signing request, create the final signed client certificate:
  Provide the `client.crt` and `client.key` to the delegate YAML when you install the delegate.
4. After you create the certificates, provide the public cert of the CA certificate to Harness Support. Harness enables mTLS on your account's vanity URL, and your delegates connect to `https://<vanity_url>.harness.io:8443`.
  After this, Harness will perform the steps to enable the mTLS.
* * *

### Enable mTLS on delegateDirect link to heading(enable-mtls-on-delegate)

You can enable mTLS on delegates with the image tag in `yy.mm.xxxxx` format. Legacy delegates are not supported. Go to [Delegate image types](../../../../../harness-ai/use-harness-platform/delegates/delegate/delegate-concepts/delegate-image-types.md) to understand the supported delegate image types.

#### Configure mTLS on Kubernetes, Helm, or Docker delegatesDirect link to heading(configure-mtls-on-kubernetes-helm-or-docker-delegates)

Select the appropriate tab below based on your delegate deployment method.

To enable mTLS on a Kubernetes delegate, create a secret and update the delegate YAML. For an example Kubernetes manifest, go to [Sample Kubernetes manifest](https://github.com/harness/delegate-kubernetes-manifest/blob/main/harness-delegate.yaml).
1. From the same folder where you have your `client.crt` and `client.key` files, run the following command to create the secret.
2. In the `Deployment` resource of manifest YAML file, make the following updates:
  1. Under `spec.template.spec.containers[0].env`, update the value for `MANAGER_HOST_AND_PORT` to `https://<vanity_url>.harness.io:8443`.
  2. Under `spec.template.spec.containers[0].env`, update the value for `TI_SERVICE_URL` to `https://<vanity_url>.harness.io:8443/ti-service/`.
  If you do not want to update the service URLs \(`TI_SERVICE_URL`\), enable the feature flag `CI_OVERRIDE_SERVICE_URLS` by contacting [Harness Support](mailto:support@harness.io). Additionally, enable this feature flag if you wish to use this feature with STO and SCS steps.
  1. Under `spec.template.spec.containers[0].env`, add the following YAML.
  2. Under `spec.template.spec.containers`, add the following YAML.
  3. Under `spec.template.spec`, add the following YAML.
3. In the `ConfigMap` resource of manifest YAML file, make the following updates:
  1. Under `data.config.yaml`, update the value for `managerHost` to `https://<vanity_url>.harness.io:8443`.
  2. Under `data.config.yaml`, add the following YAML.
4. In the `CronJob` resource of manifest YAML file, make the following updates:
  1. Under `jobTemplate.spec.template.spec.containers.volumeMounts`, add the following YAML.
  2. Under `jobTemplate.spec.template.spec.volumes`, add the following YAML.
5. Save and apply the manifest.

To enable mTLS on a Kubernetes delegate, create a secret that will store `client.crt` and `client.key` files.
1. From the same folder where you have your `client.crt` and `client.key` files, run the following command to create the secret.
2. In your helm command add the `mTLS.secretName` flag to enable the mTLS feature. Setting this flag will mount the secret as a volume to both Delegate and Upgrader components and configure appropriate config options. For example:

To enable mTLS on a Docker delegate, configure the Docker run command with certificate volume mounts and environment variables.
1. Copy the following example command.
2. Update all of the placeholders: `<path to client certificate>`, `<path to client key>`, `<account ID>`, `<delegate token>`, and `<vanity_url>`.
3. Run the command.
* * *

### Next stepsDirect link to heading(next-steps)

Continue with these related tasks:
- [Install delegates](../../../../../harness-ai/use-harness-platform/delegates/delegate/install-delegates/overview.md): Learn how to install delegates in different environments.
- [Delegate metrics and auto-scaling](../../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/delegate-metrics.md): Monitor delegate health and configure auto-scaling.
- [Secure delegates with tokens](../../../../../harness-ai/use-harness-platform/delegates/delegate/secure-delegates/secure-delegates-with-tokens.md): Understand how to rotate delegate tokens for enhanced security.

| [Previous Custom Certificates](../../../../../harness-ai/use-harness-platform/delegates/delegate/secure-delegates/install-delegates-with-custom-certs.md) | [Next Delegate on a Read-Only File System](../../../../../harness-ai/use-harness-platform/delegates/delegate/secure-delegates/delegate-read-only-file-system-config-guide.md) |

Last updated 1 month ago

Was this helpful?
```bash
openssl req -x509 -sha256 -nodes -days 9999 -newkey rsa:2048 \
-subj "/O=Example ORG/CN=CA Cert" -keyout "ca.key" -out "ca.crt"
```
```
cat << EOF > "client.cnf"
[req]
default_bits = 2048
prompt = no
default_md = sha256
x509_extensions = v3_req
distinguished_name = dn

[dn]
O = Example ORG
CN = Client

[v3_req]