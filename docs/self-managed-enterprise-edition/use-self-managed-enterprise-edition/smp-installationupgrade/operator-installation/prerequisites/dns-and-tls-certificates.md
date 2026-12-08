---
title: "dns-and-tls-certificates"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/dns-and-tls-certificates.md
depth: 5
in_degree: 5
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Decide on your DNS hostname and whether you will use a self-signed or your own TLS certificate before you continue.

### DNS configurationDirect link to heading(dns-configuration)

The Harness Installer requires an externally resolvable DNS hostname that points to your load balancer or ingress controller.

#### RequirementsDirect link to heading(requirements)

Your DNS hostname must meet both of the following conditions.
- DNS must be **externally resolvable** from client browsers
- Points to a **load balancer** configured for TLS pass-through \(port 443\)

#### Set the DNSDirect link to heading(set-the-dns)

Set the DNS hostname with whichever method you use to install.

```
cluster:
 tfi:
  dns: platform.example.com
```
```bash
--dns platform.example.com
```
### TLS certificatesDirect link to heading(tls-certificates)

You either let the operator generate a self-signed certificate or supply your own.

#### Auto-generated self-signed certificates \(default\)Direct link to heading(auto-generated-self-signed-certificates-default)

By default, the operator generates a self-signed TLS certificate with the following characteristics.
- Stored as a Kubernetes Secret named after the DNS hostname \(e.g., `platform.example.com`\)
- Used for TLS termination at the ingress controller

#### Bring your own certificatesDirect link to heading(bring-your-own-certificates)

To use your own TLS certificate, provide the certificate and private key:

#### Istio TLS considerationsDirect link to heading(istio-tls-considerations)

If you use Istio ingress, the TLS secret must be in the **same namespace as the Istio ingress gateway pod**.

**Scenario 1: Harness SMP Operator installs Istio**

When the operator deploys Istio, it manages the TLS secret automatically.
- The TLS secret is created in the operator namespace \(e.g., `harness`\)
- The Istio ingress gateway pod also runs in the operator namespace

The operator creates a TLS secret named `platform.example.com` in the `harness` namespace.

Go to for details.

**Scenario 2: You have existing Istio**

If you use an existing Istio deployment, the operator does **not** manage the TLS secret. Ensure the following:
- A TLS secret exists in the namespace where the Istio ingress gateway pod runs
- The TLS secret name must match the DNS value only when the operator creates the Istio Gateway. Go to for details.
- In , the operator creates only the VirtualService, so TLS secret naming is handled by your existing Gateway configuration

### TroubleshootingDirect link to heading(troubleshooting)

If the Installer UI is not accessible due to a DNS or TLS certificate issue, go to [Troubleshooting and support](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) to diagnose and resolve the issue.

| [Previous Storage Classes](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/storage-classes.md) | [Next Registry Setup](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/registry-setup.md) |

Last updated 1 month ago

Was this helpful?
```bash
 --set-file cluster.tfi.private_key=/path/to/tls_private_key.pem
 --set-file cluster.tfi.tls_cert=/path/to/tls_cert.crt
 --set-file cluster.tfi.root_ca_cert=/path/to/root_ca.crt
```
```bash
 --pi-set-file cluster.tfi.private_key="</path/to/tls_private_key.pem>"
 --pi-set-file cluster.tfi.tls_cert="</path/to/tls_cert.crt>"
 --pi-set-file cluster.tfi.root_ca_cert="</path/to/root_ca.crt>"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.