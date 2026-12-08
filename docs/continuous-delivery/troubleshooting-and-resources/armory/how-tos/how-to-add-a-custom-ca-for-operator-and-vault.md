---
title: "how-to-add-a-custom-ca-for-operator-and-vault"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-add-a-custom-ca-for-operator-and-vault.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

When Spinnaker attempts to fetch a Vault token, you encounter the following error:

`error fetching vault token - error logging into vault using kubernetes auth: Put https://spinnaker-vault.vault.svc.cluster.local/v1/auth/kubernetes/login: x509: certificate signed by unknown authority` `This happens because you are using a custom CA and the Operator.`

### PrerequisitesDirect link to heading(prerequisites)

Access to the relevant certificates in PEM format.

### InstructionsDirect link to heading(instructions)

Resolving this issue involves the following steps:
- Copy the original `cert.pem` file from `/etc/ssl/cert.pem`
- Append the custom ca for Vault
- Mount the `cert.pem` similar to the `/etc/ssl/certs/java/cacerts`

### Copy the System trust/key storeDirect link to heading(copy-the-system-trustkey-store)

Create a temporary copy of the system’s trust/key store and import your internal certificate. If you’re on a Mac, the Java truststore will be located at `$(/usr/libexec/java_home/)/jre/lib/security/cacerts`. It will be different on Linux.

```bash
$ mkdir /tmp/custom-trust-store
$ cp {path-to-cacerts} /tmp/custom-trust-store
$ keytool import -alias custom-ca -keystore /tmp/custom-trust-store/cacerts -file {your-internal-certificate}
```
#### HalyardDirect link to heading(halyard)

Make a copy of `/etc/ssl/cert.pem` and append the internal certificate to your copy of `cert.pem`. *Note: If you do not have a copy of the internal certificate - you can run the following command to retrieve it manually:* `openssl s_client -showcerts -connect host:port |openssl x509 -outform PEM >mycertfile.pem` Use `kubectl` to create a Secret from your copy of `cacerts` or `cert.pem`. `$ kubectl create secret generic -n {your-spinnaker-namespace} internal-trust-store --from-file /tmp/custom-trust-store/cacerts`

#### OperatorDirect link to heading(operator)

Copy `cert.pem` from the Operator to a local directory:

`kubectl cp -n spinnaker-operator -c spinnaker-operator spinnaker-operator-xxxxx:etc/ssl/cert.pem .`

Append your custom cert to `cert.pem`:

`cat myCA.crt >> cert.pem`

Append any other additional certs:

`cat myVault.crt >> cert.pem`

Create a Kubernetes secret for `cert.pem`:

`kubectl create secret generic spinop-certs -n spinnaker-operator --from-file cert.pem`

This secret then gets mounted into Spinnaker Operator.

### Mounting Secrets to the Operator deploymentDirect link to heading(mounting-secrets-to-the-operator-deployment)

Add volume and volume mounts to Spinnaker Operator:

| [Previous How To's](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos.md) | [Next How to Add a Custom SMTP Server to Send Notifications](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-add-a-custom-smtp-server-to-send-notifications.md) |

Last updated 1 month ago

Was this helpful?
```
spec:
 serviceAccountName: spinnaker-operator
 containers:
  - name: spinnaker-operator
   image: armory/armory-operator:0.4.0
   ...
   volumeMounts
    - mountPath: /etc/ssl
     name: internal-cert-pem
  - name: halyard
   image: armory/halyard-armory:operator-0.4.x
   imagePullPolicy: IfNotPresent
   ...
   volumeMounts:
    - mountPath: /etc/ssl/certs/java
     name: internal-trust-store
 volumes:
 - name: internal-trust-store
  secret:
   defaultMode: 420
   secretName: internal-trust-store
 - name: internal-cert-pem
  secret:
   defaultMode: 420
   secretName: internal-cert-pem
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.