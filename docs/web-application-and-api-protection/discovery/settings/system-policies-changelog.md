---
title: "system-policies-changelog"
path: /web-application-and-api-protection/discovery/settings/system-policies-changelog.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
#### Updated policiesDirect link to heading(updated-policies)

Harness RPA updated the following system policies to evaluate traffic more accurately:

Policy name

Severity

What changed

**Lack of Encryption**

Medium

The policy records every HTTP call to a domain in the issue’s evidence, even if other calls to that domain are encrypted.

**OAuth Implicit Grant Type**

The policy checks for Proof Key for Code Exchange \(PKCE\) parameters, such as `code_verifier` and `code_challenge`, and raises an issue only for implicit grant flows that do not use PKCE. It also handles unusually formatted requests and common evasion techniques, so it detects implicit grant flows accurately.

**HTTP Redirect**

The policy compares the redirect target with the domain of the original request and raises an issue only for redirects to an external domain.

| [Previous Policies](../../../web-application-and-api-protection/discovery/settings/issue-policies.md) | [Next Security Scheme](../../../web-application-and-api-protection/discovery/settings/security-scheme.md) |

Last updated 18 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

System policies are the predefined policies that Harness evaluates against your API and MCP traffic. When a policy detects a security risk, such as an unencrypted endpoint, it raises an issue.

Harness RPA refines these policies over time. An update can change how a policy detects a gap, which in turn affects which issues it raises and how many it raises. This changelog records each update, so you can trace changes on the [Issues](../../../web-application-and-api-protection/discovery/risk/issues-overview.md) page back to the corresponding policy update. For more information about system policies, see [Policies](../../../web-application-and-api-protection/discovery/settings/issue-policies.md).

The following section lists the system policies that Harness has added, updated, or removed, along with their default severity:

**October 2026