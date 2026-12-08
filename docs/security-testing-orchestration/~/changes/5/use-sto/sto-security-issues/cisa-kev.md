---
title: "cisa-kev"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/cisa-kev.md
depth: 6
in_degree: 2
out_degree: 3
images_b64: 0
---
### What is CISA KEV?Direct link to heading(what-is-cisa-kev)

The U.S. [Cybersecurity and Infrastructure Security Agency \(CISA\)](https://www.cisa.gov/) publishes a catalog of vulnerabilities with evidence of active exploitation. When a CVE appears in [KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), CISA has confirmed active exploitation in the wild.
* * *

### What STO showsDirect link to heading(what-sto-shows)

STO exposes a single **Yes** or **No** signal for each CVE-associated finding:
- **Yes:** The CVE appears in the CISA KEV catalog. CISA confirms active exploitation.
- **No:** CISA has not listed this CVE as actively exploited. The finding may still be Critical or have a public exploit.
* * *

### View and filter CISA KEV in STODirect link to heading(view-and-filter-cisa-kev-in-sto)

STO displays CISA KEV on the **Issues** page and the **Vulnerabilities** tab. You can inspect the signal on an individual issue or filter the full list.
1. Go to the [**Issues**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/issues.md) page at the project level, or open the [**Vulnerabilities**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md) tab for a pipeline execution.
2. Select an issue from the list. In the **Issue Details** side pane, locate the **CISA KEV** field. It shows **Yes** or **No**.

| [Previous Security Issues](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues.md) | [Next View and manage baseline issues](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/issues.md) |

Last updated 26 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness STO helps you prioritize security issues based on real-world exploitation risk. For issues with a [Common Vulnerabilities and Exposures \(CVE\)](https://www.cve.org/) identifier, STO shows whether the CVE appears in the [CISA Known Exploited Vulnerabilities \(KEV\) catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog). Use this signal on the **Issues** page and **Vulnerabilities** tab to focus remediation on CVEs [CISA](https://www.cisa.gov/) has confirmed are actively exploited.

**CISA KEV REQUIREMENTS**
- **CVE requirement:** CISA KEV applies only to issues with a CVE ID.
- **Catalog updates:** CISA updates the catalog several times per week. STO refreshes each CVE's KEV status from the latest catalog snapshot.