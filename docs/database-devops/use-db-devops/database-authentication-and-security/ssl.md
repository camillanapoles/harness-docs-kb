---
title: "ssl"
path: /database-devops/use-db-devops/database-authentication-and-security/ssl.md
depth: 3
in_degree: 5
out_degree: 11
images_b64: 1
---
## TroubleshootingDirect link to heading(troubleshooting)

### Connection fails with certificate validation errorDirect link to heading(connection-fails-with-certificate-validation-error)

Verify the certificate file is correctly mounted at `/etc/ssl/certs/dbops/root_ca.crt` in the delegate pod. Check the `CI_MOUNT_VOLUMES` environment variable configuration. Ensure the certificate is in PEM format and contains the complete certificate chain.

### SSL handshake failure during pipeline executionDirect link to heading(ssl-handshake-failure-during-pipeline-execution)

Confirm the JDBC URL includes the correct SSL parameters for your database type. Verify the certificate is not expired using `openssl x509 -in certificate.crt -noout -dates`. Check that the certificate Common Name or Subject Alternative Name matches the database hostname.

### Database connection timeout with SSL enabledDirect link to heading(database-connection-timeout-with-ssl-enabled)

Verify the database server is configured to accept SSL connections. Check firewall rules allow traffic on the SSL port. Ensure the delegate pod can reach the database endpoint using `telnet` or `nc` from within the delegate container.

### mTLS authentication fails with certificate errorDirect link to heading(mtls-authentication-fails-with-certificate-error)

For mutual TLS scenarios, verify both the client certificate and private key are correctly mounted. Ensure the server trusts the client certificate's CA. Check that the private key is not password-protected, as automated systems cannot provide interactive passwords.

### ReferencesDirect link to heading(references)

For additional information on delegate security and certificate management, refer to the following resources:
- Go to [Installing delegates with custom certificates](../../../harness-platform/use-harness-platform/delegates/delegate/secure-delegates/install-delegates-with-custom-certs.md) to add certificates to the delegate image.
- Go to [Delegate mTLS support](../../../harness-platform/use-harness-platform/delegates/delegate/secure-delegates/delegate-mtls-support.md) to configure mutual TLS for your delegate.
- Go to [Proxy configuration guide](../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/proxy/configure-delegate-proxy-settings.md) to configure delegate proxy settings.
- Go to [Delegate environment variables](../../../harness-platform/use-harness-platform/delegates/delegate/delegate-reference/delegate-environment-variables.md) to review the full list of delegate variables, including `PROXY_*`.

### Next stepsDirect link to heading(next-steps)
- Go to [Setting up JDBC connectors](../../../database-devops/setup-db-devops/jdbc-connection-string/set-up-connectors.md) to configure SSL-enabled JDBC connection strings for your database.
- Go to [Set up IBM DB2 connector](../../../database-devops/setup-db-devops/jdbc-connection-string/set-up-db2-connector.md) to enable SSL for DB2 LUW and DB2 z/OS connections.
- Go to [Deployment architecture](../../../database-devops/use-db-devops/understanding-state-of-database/deployment-architecture.md) to understand how the Delegate and build pods communicate with your infrastructure.

| [Previous Kerberos Authentication](../../../database-devops/use-db-devops/database-authentication-and-security/kerberos-authentication.md) | [Next Runtime Secrets for DBOps](../../../database-devops/use-db-devops/database-authentication-and-security/runtime-secrets.md) |

Last updated 1 month ago

Was this helpful?
```
- name: MANAGER_HOST_AND_PORT
 value: "https://<your-subdomain>.agent.harness.io"
- name: DELEGATE_CLIENT_CERTIFICATE_PATH
 value: "/etc/mtls/client.crt"
- name: DELEGATE_CLIENT_CERTIFICATE_KEY_PATH
 value: "/etc/mtls/client.key"
- name: ADDITIONAL_CERTS_PATH
 value: "/etc/mtls/ca.crt"
- name: CI_MOUNT_VOLUMES
 value: "/etc/mtls/client.crt:/etc/mtls/client.crt,/etc/mtls/client.key:/etc/mtls/client.key"
```
```bash
kubectl exec -it <build-pod> -n <namespace> -- ls -l /etc/mtls/
kubectl exec -it <delegate-pod> -n <namespace> -- printenv | grep -E 'DELEGATE_CLIENT_CERTIFICATE_PATH|DELEGATE_CLIENT_CERTIFICATE_KEY_PATH|MANAGER_HOST_AND_PORT'
```
```bash
kubectl create secret -n <namespace> generic dbops-ssl-secret \

 --from-file=ca.bundle \

 --from-file=client.crt \

 --from-file=client.key
```
--from-file=ca.crt=ca.bundle \

```
volumeMounts:
 - mountPath: /opt/harness-delegate/ca-bundle/
  name: custom-certs
  readOnly: true
```
```
securityContext:
 fsGroup: 1001
volumes:
 - name: custom-certs
  secret:
   secretName: dbops-ssl-secret
   defaultMode: 0440
```
```
- name: ADDITIONAL_CERTS_PATH
 value: "/opt/harness-delegate/ca-bundle/ca.bundle"
- name: CI_MOUNT_VOLUMES
 value: "/opt/harness-delegate/ca-bundle/ca.bundle:/etc/ssl/certs/dbops/root_ca.crt,/opt/harness-delegate/ca-bundle/client.key:/etc/ssl/certs/dbops/client.key,/opt/harness-delegate/ca-bundle/client.crt:/etc/ssl/certs/dbops/client.crt"
```
```bash
- name: INIT_SCRIPT
 value: |-

  openssl pkcs12 -export -in /opt/harness-delegate/ca-bundle/client.crt -inkey /opt/harness-delegate/ca-bundle/client.key -out client.p12 -name client_pkcs12 -password pass:changeit

  keytool -importkeystore -destkeystore $JAVA_HOME/lib/security/jssecacerts -srckeystore client.p12 -srcstoretype PKCS12 -alias client_pkcs12 -storepass changeit -srcstorepass changeit -noprompt
```
```bash
kubectl exec -it <delegate-pod> -n <namespace> -- printenv | grep -E 'ADDITIONAL_CERTS_PATH|CI_MOUNT_VOLUMES|DESTINATION_CA_PATH'
kubectl exec -it <delegate-pod> -n <namespace> -- ls -l /opt/harness-delegate/ca-bundle/
```
```
- name: PROXY_HOST
 value: "proxy.example.com"
- name: PROXY_PORT
 value: "3128"
- name: PROXY_SCHEME
 value: "http"
- name: PROXY_MANAGER
 value: "true"
- name: NO_PROXY
 value: "<cluster-master-ip>,<internal-db-host>"
- name: PROXY_USER
 valueFrom:
  secretKeyRef:
   name: dbops-proxy
   key: PROXY_USER

- name: PROXY_PASSWORD
 valueFrom:
  secretKeyRef:
   name: dbops-proxy
   key: PROXY_PASSWORD
```
- name: CI_MOUNT_VOLUMES
value: "/opt/harness-delegate/ca-bundle/ca.bundle:/etc/ssl/certs/dbops/root_ca.crt"
```
```
- name: CI_MOUNT_VOLUMES
value: "/opt/harness-delegate/ca-bundle/ca.bundle:/etc/ssl/certs/dbops/root_ca.crt,/opt/harness-delegate/ca-bundle/client.crt:/etc/ssl/certs/dbops/client.crt,/opt/harness-delegate/ca-bundle/client.key:/etc/ssl/certs/dbops/client.key,/etc/mtls/client.crt:/etc/mtls/client.crt,/etc/mtls/client.key:/etc/mtls/client.key"
```
```bash
kubectl exec -it <delegate-pod> -n <namespace> -- printenv | grep -E 'PROXY_HOST|PROXY_PORT|PROXY_SCHEME|PROXY_MANAGER|NO_PROXY|ADDITIONAL_CERTS_PATH|CI_MOUNT_VOLUMES'
kubectl exec -it <delegate-pod> -n <namespace> -- ls -l /opt/harness-delegate/ca-bundle/
kubectl exec -it <build-pod> -n <namespace> -- ls -l /etc/ssl/certs/dbops/
```
```bash
kubectl exec -it <delegate-pod> -n <namespace> -- openssl s_client -connect <db-host>:<port> -proxy <proxy-host>:<proxy-port> -CAfile /opt/harness-delegate/ca-bundle/ca.bundle
```
```
jdbc:postgresql://<host>:5432/<db>?ssl=true&sslmode=verify-full&sslrootcert=/etc/ssl/certs/dbops/root_ca.crt
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This document explains how to configure SSL certificates for Harness Database DevOps. There are three distinct connectivity scenarios you may need to configure, depending on your infrastructure.

### Which SSL configuration do you need?Direct link to heading(which-ssl-configuration-do-you-need)

Database DevOps uses independent SSL layers. Most customers need only one, but you may need more than one:

Your Situation

What You Need

Go To

Default Harness URL \(`app.harness.io`\) \+ public certificates everywhere

No SSL configuration needed

You are all set

Custom vanity URL \(for example, `yourcompany.harness.io`\)

**Scenario 1:** mTLS configuration

Git or database uses self-signed certificates

**Scenario 2:** Third-party SSL

Outbound traffic from the delegate goes through a proxy

**Scenario 3:** Proxy \+ CA bundle

Vanity URL AND self-signed certificates

**Both scenarios**

Configure both sections in order

### SSL architecture overviewDirect link to heading(ssl-architecture-overview)

**Scenario 1 - mTLS \(Harness SaaS Connectivity\):**
- Only required when using a custom vanity URL instead of `app.harness.io`
- Authenticates your delegate and build pods to Harness SaaS using client certificates
- Certificates mounted at `/etc/mtls/client.crt` and `/etc/mtls/client.key`
- Requires `MANAGER_HOST_AND_PORT`, `DELEGATE_CLIENT_CERTIFICATE_PATH`, and `DELEGATE_CLIENT_CERTIFICATE_KEY_PATH` environment variables

**Scenario 2 - Third-Party SSL \(Git and Database Connectivity\):**
- Only required when Git repositories or databases use self-signed certificates
- Makes build pods trust your self-signed CAs
- Certificates mounted at `/etc/ssl/certs/dbops/`
- Requires `CI_MOUNT_VOLUMES` to copy certificates from delegate to build pods

**Scenario 3 - Outbound Proxy \(Delegate and Build Pod Egress\):**
- Only required when delegate egress traffic passes through an HTTP or HTTPS proxy
- The proxy terminates TLS and presents its own certificate, so its CA must be trusted
- CA bundle mounted at `/etc/ssl/certs/dbops/root_ca.crt`
- Requires the `PROXY_*` environment variables plus `ADDITIONAL_CERTS_PATH` and `CI_MOUNT_VOLUMES`

**COMMON MISTAKE**

Many customers configure the wrong scenario. The scenarios are independent:
- Vanity URL issues → Configure Scenario 1 \(mTLS\)
- Git or database certificate errors → Configure Scenario 2 \(third-party SSL\)
- Proxy in front of the delegate → Configure Scenario 3 \(proxy with a CA bundle\)
- Connection works from delegate but not in pipeline → Likely missing `CI_MOUNT_VOLUMES` in any scenario

### Configure mTLS certificates for Database DevOps \(scenario 1\)Direct link to heading(configure-mtls-certificates-for-database-devops-scenario-1)

**When to use:** You have a custom vanity URL \(for example, `yourcompany.harness.io`\) instead of `app.harness.io`.

**Before you begin**

Complete delegate mTLS setup. Go to [mTLS Support via Delegates](../../../harness-platform/use-harness-platform/delegates/delegate/secure-delegates/delegate-mtls-support.md) and configure:
- CA and client certificates
- Certificates mounted at `/etc/mtls/` on the delegate
- `MANAGER_HOST_AND_PORT` environment variable
- `DELEGATE_CLIENT_CERTIFICATE_PATH` and `DELEGATE_CLIENT_CERTIFICATE_KEY_PATH` environment variables, which tell the delegate which client certificate and private key to present to Harness SaaS

Verify the delegate connects to your vanity URL before proceeding.

**Add Database DevOps configuration**

Database DevOps runs in ephemeral build pods that do not inherit the delegate's mTLS certificates. Add these environment variables to the delegate:

Variable

What It Does

`MANAGER_HOST_AND_PORT`

Directs build pods to your vanity URL

`DELEGATE_CLIENT_CERTIFICATE_PATH`

Path to the client certificate the delegate presents to Harness SaaS

`DELEGATE_CLIENT_CERTIFICATE_KEY_PATH`

Path to the private key that matches the client certificate

`ADDITIONAL_CERTS_PATH`

Makes delegate trust the mTLS CA

`CI_MOUNT_VOLUMES`

Copies `client.crt` and `client.key` from delegate to build pods at `/etc/mtls/`

**KEEP THE CERTIFICATE PATHS IDENTICAL ON BOTH SIDES**

`DELEGATE_CLIENT_CERTIFICATE_PATH` and `DELEGATE_CLIENT_CERTIFICATE_KEY_PATH` are read inside the delegate container, and the destination paths in `CI_MOUNT_VOLUMES` are where the same files land inside the build pod. Use the same paths on both sides, as in the example above, so that a single pair of values is valid in both runtimes.

If the files are mounted on the delegate at a different location, point both variables at that location and keep `/etc/mtls/client.crt` and `/etc/mtls/client.key` as the `CI_MOUNT_VOLUMES` destinations. For example, `/opt/harness-delegate/mtls/client.crt:/etc/mtls/client.crt`.

**WHY CI\_MOUNT\_VOLUMES IS CRITICAL**

Without `CI_MOUNT_VOLUMES`, build pods cannot authenticate to your vanity URL. You will see "Connection Reset" errors even though the delegate works fine.

Cannot use `DESTINATION_CA_PATH`: That variable only mounts CA bundles. mTLS requires both certificate and key files at `/etc/mtls/`, which requires `CI_MOUNT_VOLUMES`.

**Verify the configuration:**

You should see `client.crt` and `client.key`. If missing, check that `CI_MOUNT_VOLUMES` is set on the delegate. If the delegate registers but every connection fails with a TLS handshake error, confirm that `DELEGATE_CLIENT_CERTIFICATE_PATH` and `DELEGATE_CLIENT_CERTIFICATE_KEY_PATH` resolve to files that exist inside the delegate container.

Go to for additional troubleshooting guidance.

### Configure SSL for third-party services \(Git and databases - scenario 2\)Direct link to heading(configure-ssl-for-third-party-services-git-and-databases-scenario-2)

**When to use:** Your Git repositories or databases use self-signed certificates.

This section covers mounting third-party SSL certificates into Database DevOps build pods. If you also use a vanity URL, combine this with by merging both `CI_MOUNT_VOLUMES` values with commas.
* * *

### 1. SSL support by third-party integration typeDirect link to heading(id-1.-ssl-support-by-third-party-integration-type)

The following table shows which third-party services support SSL when using self-signed certificates with Database DevOps:

Service Type

SSL Support

Transport Layer

Certificate Mounting

Notes

Git \(Schema Cloning\)

✅ Yes

HTTPS

`/etc/ssl/certs/ca-bundle.crt` in build pod

Requires `CI_MOUNT_VOLUMES` configuration

Artifactory \(Schema Cloning\)

❌ No

HTTP

N/A

SSL not supported for Artifactory-based schema cloning

Database Connections \(JDBC\)

JDBC over SSL

Certificates imported into Java truststore

Requires `INIT_SCRIPT` configuration. Go to [Connector Setup Guide](../../../database-devops/setup-db-devops/jdbc-connection-string/set-up-connectors.md)

**HOW DATABASE DEVOPS HANDLES CERTIFICATES**

Harness Database DevOps reuses the same Kubernetes build infrastructure mechanisms as Harness CI for certificate handling. Certificates must be mounted from the delegate into ephemeral build pods.

If you are unfamiliar with certificate mounting in Kubernetes build pods, go to [Configure a Kubernetes build farm to use self-signed certificates](../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/configure-a-kubernetes-build-farm-to-use-self-signed-certificates.md) to understand the underlying architecture.

### 2. Prepare required certificatesDirect link to heading(id-2.-prepare-required-certificates)

Before configuring SSL, ensure you have the following certificate files for your third-party services \(Git and databases\):

**Required Certificates:**
- **CA Bundle** \(`ca.bundle` or `ca.crt`\): Root and intermediate CA certificates that sign your Git server or database server certificates
 - In most environments, a single CA signs both client and server certificates
 - If separate CAs are used, concatenate both into a single bundle file
 - For databases such as Microsoft SQL Server, ensure you include the complete certificate chain \(root \+ intermediate\). A server/leaf certificate alone will result in PKIX path building failures.
- **Client Certificate** \(`client.crt`\): Your client authentication certificate \(required only if your Git or database server requires client certificate authentication\)
- **Client Key** \(`client.key`\): The private key corresponding to the client certificate

**CERTIFICATE SOURCE**

These certificates come from your Git server or database administrator, **not from Harness**. If you need help generating certificates, contact your infrastructure team or go to for OpenSSL examples.

Do not confuse these with mTLS certificates used to connect to Harness SaaS. Those are separate and documented at [mTLS Support via Delegates](../../../harness-platform/use-harness-platform/delegates/delegate/secure-delegates/delegate-mtls-support.md).

**NOTE**

**Minimum versions**
- **db-devops-service** - `1.32.x`
- **drone-liquibase** - `plugins/drone-liquibase:1.1.0-4.27`
- **drone-liquibase-mongo** - `plugins/drone-liquibase:1.1.0-4.27-mongo`
- **drone-liquibase-spanner** - `plugins/drone-liquibase:1.1.0-4.27-spanner`

**HOW SSL TRUST IS APPLIED**

There are three places where certificate configuration can matter:
- **Delegate container trust**: controlled by `ADDITIONAL_CERTS_PATH`
- **Ephemeral build pod / Database DevOps step trust**: controlled by `CI_MOUNT_VOLUMES`
- **JDBC test connection inside the delegate**: may additionally require `INIT_SCRIPT` if client certificates need to be imported into the Java truststore

If SSL works in one place but fails in another, verify which runtime is failing before changing the certificate configuration.

### 3. Create the Kubernetes secretDirect link to heading(id-3.-create-the-kubernetes-secret)

Create a Kubernetes secret containing all certificates.

Ensure that the key names \(`ca.bundle`, `client.crt`, `client.key`\) match exactly with what your database client expects. If your database client expects ca.crt instead of ca.bundle:

### 4. Mount certificates into the DelegateDirect link to heading(id-4.-mount-certificates-into-the-delegate)

To mount the certificates into your delegate pod, modify the delegate manifest:
1. Modify the delegate manifest file to include a volume mount. Add the following YAML under `spec.template.spec.containers`
1. Add the following under `spec.template.spec`. Add the secret name with the value you used when you created the kubernetes secret.

`dbops-ssl-secret` is the name of the secret created in the previous step. Ensure that the secret name matches.
1. Set Environment Variables
- `ADDITIONAL_CERTS_PATH` ensures the delegate trusts the CA
- `CI_MOUNT_VOLUMES` injects certs into ephemeral build pods
- `DESTINATION_CA_PATH`**cannot be used because multiple certs must be mounted independently**

**WARNING**

**Do not use**`DESTINATION_CA_PATH`**when using**`CI_MOUNT_VOLUMES`**to mount certificates into build pods. Instead, use the**`ADDITIONAL_CERTS_PATH`**environment variable to specify the path to the certificates on the delegate.**

Add the following environment variables to the delegate:

When using `CI_MOUNT_VOLUMES`, the mounted file paths must be:
- `/etc/ssl/certs/dbops/root_ca.crt`
- `/etc/ssl/certs/dbops/client.crt`
- `/etc/ssl/certs/dbops/client.key`

These destination paths are required for the Database DevOps step and should not be changed.

Also, you must set the `ADDITIONAL_CERTS_PATH` environment variable when using `CI_MOUNT_VOLUMES`.

**MOUNT PATH GUIDANCE**

Avoid mounting additional certificate secrets as nested directories under `/opt/harness-delegate/ca-bundle/` \(for example, `/opt/harness-delegate/ca-bundle/mssql/`\) when the delegate is expected to scan/import certificates from that location.

Prefer exposing certificate files directly under `/opt/harness-delegate/ca-bundle/`, or add the required certificate into the existing secret already mounted there.

**Why this matters:**
- `ADDITIONAL_CERTS_PATH` ensures the delegate trusts the database CA
- `CI_MOUNT_VOLUMES` injects certs into ephemeral build pods
- `DESTINATION_CA_PATH`**is not used because multiple certs must be mounted independently**

Restart the delegate after applying all changes.

**IF USING A VANITY URL**

If you also use a custom vanity URL \(Scenario 1\), combine these third-party SSL certificates with your mTLS configuration. Go to for instructions on combining both scenarios.

### 5. Enable JDBC SSL truststore supportDirect link to heading(id-5.-enable-jdbc-ssl-truststore-support)

Add the following to the delegate environment:

**What this does ?**
- Combines client cert and key into a PKCS12 file
- Imports it into the Java truststore
- Enables JDBC SSL authentication during test connections
- `INIT_SCRIPT` is required because the JDBC Test Connection runs inside the delegate container.
- The delegate automatically imports `ca.bundle` into the default trust store \(`$JAVA_HOME/lib/security/cacerts`\).
- Go to [Override trust store for delegates](../../../harness-platform/use-harness-platform/delegates/delegate/secure-delegates/trust-store-override-for-delegates.md) to configure a custom truststore.

**Verification**

If the setup is successful, logs in the step will look like below:

![][img-1]

You can also validate the mounted files inside the delegate pod:
* * *

### Configure an outbound proxy for Database DevOpsDirect link to heading(configure-an-outbound-proxy-for-database-devops)

**When to use:** Outbound traffic from the delegate, to Harness SaaS or to your Git provider and databases, must pass through an HTTP or HTTPS proxy.

**Scenario 3** is the proxy configuration. It layers on the certificate mounting from Scenario 2, because a proxy that terminates TLS presents a certificate signed by your internal CA rather than the certificate of the origin server.

**A CA BUNDLE IS MANDATORY WHEN A PROXY IS CONFIGURED**

If a proxy is configured, a CA bundle must be present. The proxy terminates the TLS session and re-signs traffic with its own CA, so every TLS connection made through it fails certificate validation until that CA is trusted by both the delegate and the ephemeral build pod.

Mount the bundle at `/etc/ssl/certs/dbops/root_ca.crt`, which is the destination path the Database DevOps step reads.

**1. Configure the proxy variables on the delegate**

Add the proxy environment variables to the delegate manifest under `spec.template.spec.containers[0].env`:

`PROXY_HOST`, `PROXY_PORT`

Address of the proxy

`PROXY_SCHEME`

`http` or `https`

`PROXY_MANAGER`

`true` routes delegate traffic to Harness Manager through the proxy. Set to `false` to bypass the proxy.

`NO_PROXY`

Comma-separated hosts that bypass the proxy. For an in-cluster delegate, include the cluster master IP address.

`PROXY_USER`, `PROXY_PASSWORD`

Credentials for a proxy that uses Basic authentication. Omit both for an unauthenticated proxy.

Go to [Proxy configuration guide](../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/proxy/configure-delegate-proxy-settings.md) to review the full delegate proxy reference, including Docker delegates, the delegate upgrader, and Kerberos or SPNEGO authentication.

**EXCLUDE IN-CLUSTER AND DATABASE TRAFFIC FROM THE PROXY**

Add the Kubernetes cluster master IP address to `NO_PROXY` so that the delegate reaches the cluster API directly and can create build pods. Add any database host that is reachable without the proxy as well, otherwise JDBC connections are routed through the proxy and fail with a connection timeout.

`NO_PROXY` does not accept subnet masks or CIDR notation. List the hosts individually.

**2. Mount the proxy CA bundle**

Add the proxy CA to the same Kubernetes secret and delegate volume mount used in and , then set the certificate variables:
- `ADDITIONAL_CERTS_PATH` makes the delegate container trust the proxy CA.
- `CI_MOUNT_VOLUMES` copies the bundle into the build pod at `/etc/ssl/certs/dbops/root_ca.crt`.

If the proxy CA is not the same CA that signs your Git or database server certificates, concatenate every required root and intermediate certificate into the single `ca.bundle` file. Both variables accept one bundle path, and a bundle may contain multiple certificates.

Restart the delegate after applying the changes.

**COMBINING SCENARIO 3 WITH THE OTHER SCENARIOS**

`CI_MOUNT_VOLUMES` takes one comma-separated list. When a proxy is combined with client certificates or with mTLS, merge all of the pairs into a single value rather than declaring the variable twice:

The last two pairs apply only when you also use a custom vanity URL. In that case keep `DELEGATE_CLIENT_CERTIFICATE_PATH` and `DELEGATE_CLIENT_CERTIFICATE_KEY_PATH` set as described in , and set `PROXY_MANAGER` to `true` only if traffic to Harness SaaS is also expected to traverse the proxy.

**3. Verify the proxy configuration**

The build pod must show `root_ca.crt`. To confirm that the bundle contains the CA presented by the proxy, inspect the chain from the delegate with `openssl` 1.1.1 or later:

A result of `Verify return code: 0 (ok)` confirms that the bundle validates the certificate returned through the proxy.

### Troubleshoot common issuesDirect link to heading(troubleshoot-common-issues)

**Issue**

**Likely Cause**

**Resolution**

SSL handshake failure

CA not trusted

Verify `ADDITIONAL_CERTS_PATH` points to the correct CA bundle

JDBC test fails

Client cert not imported

Check `INIT_SCRIPT` configuration

Works locally, fails in pipeline

Certs not mounted in build pod

Verify `CI_MOUNT_VOLUMES` and confirm the files exist at `/etc/ssl/certs/dbops/...`

Connection reset error with vanity URL

`MANAGER_HOST_AND_PORT` not set or mTLS certs not copied to build pods

Verify `MANAGER_HOST_AND_PORT` is set to `https://<your-subdomain>.agent.harness.io` AND verify `CI_MOUNT_VOLUMES` copies mTLS certificates to `/etc/mtls/` in build pods

Build pod connects to wrong Harness endpoint

Missing or incorrect `MANAGER_HOST_AND_PORT`

Ensure `MANAGER_HOST_AND_PORT` is set on the delegate and copies to build pods via environment propagation

`keytool` reports `Is a directory`

Mounted path resolves to a directory instead of a file

Check the secret mount layout and avoid nested directory mounts under `/opt/harness-delegate/ca-bundle/`

PKIX error persists after mounting certs

Wrong certificate type or incomplete certificate chain

Confirm you are using the correct CA/root/intermediate certificate chain, not only the server certificate

TLS handshake fails only when a proxy is configured

Proxy CA is not trusted

Mount the proxy CA bundle at `/etc/ssl/certs/dbops/root_ca.crt` and set `ADDITIONAL_CERTS_PATH`, as described in

`unable to get local issuer certificate` through the proxy

CA bundle is missing the proxy root or intermediate certificate

Concatenate the proxy root and intermediate certificates into the bundle, then restart the delegate

Delegate registers but build pods cannot be created

Cluster API traffic is routed through the proxy

Add the cluster master IP address to `NO_PROXY`

JDBC connection times out after enabling the proxy

Database traffic is routed through the proxy unnecessarily

Add the database host to `NO_PROXY`

mTLS handshake fails although the certificates are mounted

`DELEGATE_CLIENT_CERTIFICATE_PATH` or `DELEGATE_CLIENT_CERTIFICATE_KEY_PATH` is unset or points to a missing file

Set both variables on the delegate and confirm the files exist at those paths inside the delegate container

Confused which SSL scenario applies

Misunderstanding of mTLS vs third-party SSL

Review the decision guide at the top of this document to identify which scenario applies to your setup

Changes not applied

Delegate not restarted

Restart delegate after any configuration changes

### PostgreSQL SSL configurationDirect link to heading(postgresql-ssl-configuration)

PostgreSQL JDBC connections require `ssl=true` and use `sslmode` to control certificate verification:
- `sslmode=require` - encrypts connection without verifying server certificate
- `sslmode=verify-full` - verifies server certificate using CA bundle

**When using**`sslmode=verify-full`**:**

PostgreSQL JDBC driver defaults to `/root/.postgresql/root.crt` for certificate lookup, ignoring Java's truststore. Add `sslrootcert` to your JDBC URL to specify the mounted certificate location:

The certificate file must be mounted at `/etc/ssl/certs/dbops/root_ca.crt` in the delegate using `CI_MOUNT_VOLUMES` as described in . This path is required and should not be changed.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
