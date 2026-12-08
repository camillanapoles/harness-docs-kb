---
title: "ip-allowlisting"
path: /harness-platform/new-experience/harness-platform-resources/references/network-and-security/ip-allowlisting.md
depth: 5
in_degree: 4
out_degree: 3
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will understand:
- How IP allowlisting works with Harness Cloud.
- When to use IP allowlisting compared to other private connectivity options.
- How to retrieve current Harness Cloud IP ranges.

## Before you beginDirect link to heading(before-you-begin)

Before you allowlist Harness Cloud IP ranges, ensure you have the following:
- Access to your organization's firewall or cloud security group configuration.
- Permissions to modify inbound/outbound rules for the resources you want to reach.
- Familiarity with [Allowlist Harness domains and IPs](../../../../../harness-platform/new-experience/harness-platform-resources/references/allowlist-harness-domains-and-ips.md).

### How it worksDirect link to heading(how-it-works)
1. Retrieve the current Harness Cloud IP ranges
2. Configure your firewall or security groups to allow traffic from these IP addresses
3. Ensure proper access controls are in place for your private resources

### When to use IP allowlistingDirect link to heading(when-to-use-ip-allowlisting)

Use IP allowlisting when:
- Your security policy permits allowlisting external IP ranges
- You need a straightforward connectivity solution without additional client deployment
- Your resources are accessible via standard firewall rules
- You want minimal setup and configuration overhead

### Getting Harness Cloud IP addressesDirect link to heading(getting-harness-cloud-ip-addresses)

To retrieve allowlisted IPs for Harness Cloud via API, go to .

For comprehensive information about IP allowlisting or to request the current IP ranges, go to [Allowlist Harness Platform IPs and CIDR](../../../../../harness-platform/new-experience/harness-platform-resources/references/allowlist-harness-domains-and-ips.md) or [contact Harness Support](https://support.harness.io/).

### Need help?Direct link to heading(need-help)

For assistance with private network connectivity options:
- Go to [Allowlist Harness Platform IPs and CIDR](../../../../../harness-platform/new-experience/harness-platform-resources/references/allowlist-harness-domains-and-ips.md) to review IP ranges
- Consult your cloud provider's documentation for PrivateLink or Private Service Connect
- [Contact Harness Support](https://support.harness.io/) for guidance on choosing the right solution for your requirements

| [Previous VPN for Harness Cloud](../../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/vpn-harness-cloud.md) | [Next Cloud Private Connectivity](../../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/cloud-private-connectivity.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Your networking or security team can allowlist the IP ranges used by Harness Cloud to permit traffic from Harness-managed Cloud VMs to your private resources.