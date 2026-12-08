---
title: "waf-policies-changelog"
path: /web-application-and-api-protection/protection/settings/web-application-firewall-policies/waf-policies-changelog.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
#### Updated threat rulesDirect link to heading(updated-threat-rules)

**Threat Rule**

**Threat Type**

**Is Aggressive**

**Severity**

PHP Injection Attack: High-Risk PHP Function Call

PHP Attacks

No

High

PHP Injection Attack: High-Risk PHP Function Name

Server Side Request Forgery \(SSRF\): Common Collaborators

Server Side Request Forgery \(SSRF\) Signatures

Concatenated basic SQL injection and SQLLFI attempts \(360\)

SQL Injection

Yes

Medium

Remote Command Execution: Unix Shell Code

Remote Code Execution

Node.js Injection Attack

NodeJS Injection

24th October 2026

This update strengthens protection against newly disclosed critical CVEs with two specially crafted rules. The following are the enhancements:
- Added a blocking rule for PHP Oversized Field Name Memory Corruption \(PHP2Shell\) to detect oversized parameter keys and deeply nested form field names that can trigger memory corruption.
- Added a blocking rule for PHP Session Upload Progress RCE \(PHP2Shell\) to detect crafted multipart upload requests that abuse `PHP_SESSION_UPLOAD_PROGRESS` and session parameters to trigger remote code execution.

#### Added threat rulesDirect link to heading(added-threat-rules)

PHP Oversized Field Name Memory Corruption \(PHP2Shell\): \(CVE-2026-109618\)

Critical

PHP Session Upload Progress RCE \(PHP2Shell\): \(CVE-2026-109618, CVE-2026-109619\)

21st September 2026

This update expands attack coverage and strengthens protection through new detection rules, refined signatures, and improved detection accuracy across multiple attack categories. The following are some enhancements:
- Added new detections for Python Command Execution and Local File Access attacks.
- Updated signatures for Conditional SQL Injection detections.
- Promoted a Conditional SQL Injection signature to blocking mode.
- Improved detection accuracy across multiple attack categories.

#### Added threat rulesDirect link to heading(added-threat-rules-1)

Local File Access Attempt - S2 \(T140\)

Local File Inclusion

Remote Command Execution: Python Command \(T400\)

Local File Access Attempt - S2-MEDIUM \(T135\)

#### Updated threat rulesDirect link to heading(updated-threat-rules-1)

28th July 2026

This update expands attack coverage and strengthens protection through new detection rules and refined signatures. The following are some enhancements:
- Introduces new detection rules targeting PHP Injection, Remote Command Execution, and SQL Injection attacks.
- Strengthens protection through updated signatures across Java RCE \(Spring4Shell, Log4j\), Windows/Unix Command Execution, Server-Side Template Injection \(SSTI\), PHP Injection, Path Traversal, and SQL/NoSQL Injection detections.
- Updates target variables for certain rules to better align with the detection signature and reduce false positives.

#### Added threat rulesDirect link to heading(added-threat-rules-2)

PHP Injection Attack: Configuration Directive

Conditional SQL injection attempts \(`T231`\)

Remote Command Execution: Windows Command Injection \(`T110`\)

Remote Command Execution: Unix Command Injection \(`T200`\)

#### Updated threat rulesDirect link to heading(updated-threat-rules-2)

Java Spring Core: RCE \(`CVE-2022-22965`\)

Java Application Attacks

Java Log4j: RCE DoS Exploitation \(`CVE-2021-45105`\) \(`T910`\)

Remote Command Execution: Unix Command Injection \(100\)

Remote Command Execution: Unix Command Injection \(`T105`\)

Remote Command Execution: Windows Command Injection \(110\)

Remote Command Execution: Direct Unix Command Execution \(`T155`\)

Path Traversal Attack \(100\)

Path Traversal Attack \(110\)

DB code execution and information gathering attempts

Conditional SQL injection attempts \(`T230`\)

Basic MongoDB SQL injection attempts \(Nested JSON\)

Concatenated basic SQL injection and SQLLFI attempts \(`T360`\)

29th April 2026

This update enhances overall detection accuracy, expands attack coverage, and strengthens protection through refined rule logic and improved signature enforcement. The following are some enhancements:
- Improves detection precision and expands attack coverage by refining how request data is analyzed and decoded.
- Strengthens protection by updating signatures across key attack vectors, including LDAP Injection, SSTI, PHP Injection, XSS, SQL Injection, File Access, and obfuscation techniques.
- Enforces stricter SQL Injection rules in *block* mode to improve defense against high-confidence threats.
- Improves overall consistency and reliability across detection categories with refined rule logic.

#### Updated threat rulesDirect link to heading(updated-threat-rules-3)

LDAP Injection Attack

HTTP Protocol Attacks

OS File Access Attempt \(120\)

Blind SQLI Tests using sleep or benchmark

Concatenated SQL Injection and SQLLFI Attempts \(`T360`\)

XSS InjectionChecker: HTML Injection

Cross-Site Scripting \(XSS\)

NoScript XSS InjectionChecker: HTML Injection

JSFuck / Hieroglyphy Obfuscation

Low

2nd February 2026

This update expands attack coverage, improves detection accuracy, and reduces inaccuracies. The following are some enhancements:
- Introduces new WAF detection rules to target PHP vulnerabilities and expand coverage for previously unprotected attack vectors.
- Enhances coverage by refining existing rules with stricter, more accurate signatures to detect and block attacks.
- Improves detection of evasive attacks by enhancing signature logic and accuracy to identify attempts to bypass standard protections.
- Refines sensitive rules aggressively, controlling over enabling rules that are more likely to result in false positives.

#### Added threat rulesDirect link to heading(added-threat-rules-3)

NGINX Configuration Code Execution \(`CVE-2025-1974`\)

PHP CGI Argument Injection \( `CVE-2024-4577`\)

PHP Injection Attack: Variable Function Call Found \(210\)

#### Updated threat rulesDirect link to heading(updated-threat-rules-4)

HTTP Request Smuggling Attack \(Content-Length/Transfer-Encoding Confusion\)

NoScript XSS InjectionChecker: Attribute Injection \(`T170`\)

Request the argument associated with security scanner

Scanner Detection

User-Agent associated with a security scanner

#### Added threat typesDirect link to heading(added-threat-types)
- PHP Injection Attack: Variable Function Call Found \(210\)
- PHP CGI Argument Injection \( `CVE-2024-4577`\)
- PHP Injection Attack: High-Risk PHP Function Call

5th December 2025

This update enhances overall protection capabilities. The following are some enhancements:
- Introduces new WAF detection rules for `React` and `Next.js` Server Functions targeting \(`CVE-2025-55182`\).
- Enhances coverage to detect and block malicious deserialization attempts within server function execution paths.

#### Added threat rulesDirect link to heading(added-threat-rules-4)

React and Next.js Server Functions Deserialization RCE \(`CVE-2025-55182`\)

ReactJS Server Functions Deserialization RCE \(`CVE-2025-55182`\)

13th October 2025

This update enhances overall detection accuracy and protection capabilities. The following are some enhancements:
- Protects against evasion-based attacks.
- Safeguards your systems from known CVEs and code injection threats.
- Reduces false positives with improvements from Traceable’s in-house regex assembler.

#### Added threat rulesDirect link to heading(added-threat-rules-5)

Authorization Bypass in Next.js Middleware: \(`CVE-2025-29927`\)

Basic Authentication Violation

Remote Command Execution: Unix Command Injection \(`T100`\)

#### Updated threat rulesDirect link to heading(updated-threat-rules-5)

Mail Injection: Protocol Manipulation

Remote Command Execution: Windows PowerShell Command

Path Traversal Attack \(/../\)

MySQL and PostgreSQL Stored Procedure/Function Injections

Suspicious Java Class

SQL Code Execution and Information Gathering Attempts

Restricted File Access Attempt

Request Header Associated with Security Scanner

Conditional SQL Injection Attempts

Request Filename/Argument Associated with Security Scanner

OS File Access Attempt

XML External Entity Injection: Local/Remote Includes

XML External Entity Injection \(XXE\)

GraphQL Introspection Query Detected

GraphQL Attacks

Server-Side Template Injection \(SSTI\) Attempt

Remote Command Execution: Windows Command Injection

NoScript XSS InjectionChecker: Attribute Injection

SQL Injection Attack: Common DB Names

#### Added threat typesDirect link to heading(added-threat-types-1)

| [Previous Rule Testing for New or Updated Rule\(s\)](../../../../web-application-and-api-protection/protection/settings/web-application-firewall-policies/rule-testing-for-new-or-updated-rule-s.md) | [Next API Protection Policies](../../../../web-application-and-api-protection/protection/settings/api-protection-policies.md) |

Last updated 17 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Rule testing allows you to monitor the real-time behavior of newly added or updated rule\(s\). Go to [Rule Testing for New or Updated Rule\(s\)](../../../../web-application-and-api-protection/protection/settings/web-application-firewall-policies/rule-testing-for-new-or-updated-rule-s.md) to learn about rule testing.

The following section highlights the threat types and rules that Traceable has added, updated, or removed, along with their severity:

12th November 2026

This update improves detection accuracy, reduces false positives, and expands attack coverage across multiple categories. The enhancements include:
- Improved detection accuracy and reduced false positives for PHP function calls, RCE attempts, Server-Side Template Injection \(SSTI\), and Node.js injection.
- Expanded Server-Side Request Forgery \(SSRF\) detection to cover additional out-of-band collaborator domains and request URIs.
- Strengthened SQL Injection detection by refining concatenated SQL Injection signatures, including quoted identifiers and SQL statement forms.