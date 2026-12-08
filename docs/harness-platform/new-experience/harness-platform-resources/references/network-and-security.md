---
title: "network-and-security"
path: /harness-platform/new-experience/harness-platform-resources/references/network-and-security.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
## Private resource accessDirect link to heading(private-resource-access)

When a Harness Cloud VM runs a workload, you may need to access internal resources that are not publicly accessible. Access those resources without exposing them to the public internet. Enterprise builds often depend on internal artifact repositories, artifact registries, Private source code management systems \(SCMs\), On-premises databases, and Internal APIs and services.

IP allowlisting is one option. Cloud Private Connectivity, PrivateLink, and VPN are separate alternatives. Cloud Private Connectivity is the recommended option for enterprise use.

### IP allowlistingDirect link to heading(ip-allowlisting)

Use IP allowlisting when the private resources are reachable through public endpoints and you permit access from Harness Cloud IP ranges.

Allowlist the published Harness Cloud IP ranges on your firewall or security group. Harness Cloud can then reach the resource from those addresses.

[IP allowlisting](../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/ip-allowlisting.md)

### Cloud Private ConnectivityDirect link to heading(cloud-private-connectivity)

**Recommended for enterprise use**

Harness Cloud Private Connectivity gives cloud-hosted builds secure access to private resources.

Use Cloud Private Connectivity when builds need secure access to private resources without public exposure, IP allowlisting, or a VPN client in the pipeline.

Cloud Private Connectivity connects a Harness Cloud VM to your private network. The resource stays off the public internet. You can move more CI workloads to managed infrastructure without giving up network control.

[Cloud Private Connectivity](../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/cloud-private-connectivity.md)

### AWS PrivateLink or Google Cloud Private Service ConnectDirect link to heading(aws-privatelink-or-google-cloud-private-service-connect)

Use PrivateLink when you need cloud-native private connectivity to private services in the same cloud provider. Harness Cloud supports AWS PrivateLink and Google Cloud Private Service Connect.

[PrivateLink for Harness Cloud](../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/private-link-connect.md)

### VPNDirect link to heading(vpn)

Use a VPN client when you can establish private network connectivity by running OpenVPN or WireGuard directly in the CI pipeline.

[VPN for Harness Cloud](../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/vpn-harness-cloud.md)
* * *

## Egress controlDirect link to heading(egress-control)

Egress control is separate from private connectivity. Use it to restrict what a Harness Cloud VM is allowed to reach on the way out.

Define outbound network policies for Harness Cloud in one place. Those policies restrict traffic to approved destinations, block unauthorized resources and artifacts, and give you visibility for security, compliance, and auditing.

[Egress Controls for Harness Cloud](../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/egress-controls-for-harness-cloud.md)
* * *

## Need helpDirect link to heading(need-help)

Go to [Harness Support](https://support.harness.io/) to get guidance on the right option for your requirements.

| [Previous Pipeline Infrastructure Setup](../../../../harness-platform/new-experience/harness-platform-resources/references/pipeline-infra.md) | [Next PrivateLink for Harness Cloud](../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/private-link-connect.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When you run pipelines on Harness Cloud, those pipelines often need private resources that are not available on the public internet. Typical resources include internal artifact registries and private source control providers.

Harness Cloud VMs run these workloads for Continuous Integration and for other modules, such as Infrastructure as Code Management \(IaCM\). This page explains how a Cloud VM reaches those resources, and how you control what the VM can reach on the way out.