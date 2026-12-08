---
title: "add-manage-ip-allowlist"
path: /harness-platform/new-experience/harness-platform-resources/security/add-manage-ip-allowlist.md
depth: 4
in_degree: 0
out_degree: 3
images_b64: 0
---
### ImportantDirect link to heading(important)
- Make sure you have **View**, **Create/Edit**, and **Delete** permissions for **Authentication Settings** to add and manage IP allowlists.
- Ensure that your IP is added first when configuring IP allowlist else you'll lose access
- Harness returns a status code of HTTP 401 if an IP address is not allowlisted but tries to access Harness.
- An allowlist can be based on IPv4 or IPv6 or a mix of both.
- The following are the exceptions to the IP allowlist in Harness:
 - Calls corresponding to SCIM.
 - Calls corresponding to Identity providers.
 - API calls corresponding to Harness admin.
- Harness uses an in-memory cache. All caches expire after 5 minutes. Every update takes 5 minutes because there are no manual cache updates.
- Go to the [full allowlist for IP addresses and CIDR block](../../../../harness-platform/new-experience/harness-platform-resources/references/allowlist-harness-domains-and-ips.md) to review Harness IP ranges.

**Avoid blocking API automation**

Before you enable an API allowlist, inventory the API keys used by service accounts, pipelines, CLI tools, and other automation. UI entries do not cover API calls, and API entries do not cover UI access. Self-managed pipeline infrastructure uses your own public egress IP addresses, not Harness Cloud egress addresses. Add every required NAT gateway or proxy CIDR to the API allowlist, then validate an isolated operation after the cache expires. An omitted egress IP receives HTTP 401 and can interrupt every pipeline or IaCM workspace that uses that path.

### Add an allowlistDirect link to heading(add-an-allowlist)

To create an allowlist and add IP addresses to it, do the following:
1. Select **ACCOUNT SETTINGS**, and then select **Authentication**.
2. Select **Allowlist**.
3. Select **Add IP Addresses**.
The **IP Allowlist** settings appear.
4. Enter a **Name** for the allowlist, and then select **Continue**.

### Define the IP rangeDirect link to heading(define-the-ip-range)
1. In **IP Address/CIDR**, enter a CIDR, an individual IP address, or a block of IP addresses.
2. Select one of the following for the allowlist application:
- **UI**: Harness allows or blocks the IP address based on the UI request.
- **API**: Harness checks the API key in the request and allows or blocks the IP address.
1. Select **Save and Continue**.

### Test IPDirect link to heading(test-ip)
1. Enter an IP address to check if it falls within the IP address range configured in the previous step.
2. Select **Test**.
3. Select **Finish**.
You can create multiple allowlists and enable or disable them as needed.

### Manage IP allowlistDirect link to heading(manage-ip-allowlist)

The IP addresses configured in the allowlist now appear in the **IP Allowlist**.
1. Toggle enable or disable beside the allowlist to enable or disable an allowlist.
2. Select the three-dot menu to edit or delete an allowlist. Select **Check any IP for allowlist** to check if an IP address is allowed.
Enter an IP address or a range of IP addresses and select **Check**.
**IMPORTANT**
Make sure that your current IP address is allowlisted in all enabled configurations, otherwise, they may get locked out.

| [Previous Security](../../../../harness-platform/new-experience/harness-platform-resources/security.md) | [Next Certificates](../../../../harness-platform/new-experience/harness-platform-resources/certificates.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Management of the IP allowlist involves reviewing and updating the list of approved IP addresses regularly to ensure that only authorized users are granted access. After you enable IP allowlist, Harness accepts only UI or API traffic from the configured IP address/[CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) block, depending on the rule type.

A key benefit of IP allowlist management is **increased security**: by limiting access to approved IP addresses only, you can prevent unauthorized access to sensitive data and resources. This protects against data breaches, cyber-attacks, and other security threats.

**IMPORTANT**

Harness IP allowlisting is for user connections to a Harness account. It does not perform IP allowlisting for Harness Delegate connections.

This topic explains how to set up an IP allowlist in Harness.