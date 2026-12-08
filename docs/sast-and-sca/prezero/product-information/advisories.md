---
title: "advisories"
path: /sast-and-sca/prezero/product-information/advisories.md
depth: 3
in_degree: 2
out_degree: 4
images_b64: 0
---
## 13 October 2026Direct link to heading(id-13-october-2026)

On 23 October 2026 at 5:00 PM PDT, Harness is moving Qwiet support ticket data from the Qwiet Zendesk platform to the Harness Zendesk platform. Login credentials and methods of contact do not change, although ticket reference numbers are reassigned as part of the migration.

Go to the [help desk migration](../../../sast-and-sca/prezero/product-information/help-desk-migration.md) notice to review what changes for your organization.

## 14 March 2022Direct link to heading(id-14-march-2022)

We're in the process of migrating the Qwiet application domain from `https://www.shiftleft.io` to `https://app.shiftleft.io`. The Qwiet website, however, will remain at `https://www.shiftleft.io`.

With this change, we will be able to provide you with increased security and performance.

You can begin using `https://app.shiftleft.io` today. We will support the use of both domains through **1 August 2022**; at that point, you must use `https://app.shiftleft.io` for Qwiet AI by Harness.

### What this change means for Qwiet usersDirect link to heading(what-this-change-means-for-qwiet-users)

Due to the updated domain name, you may need to make the following changes:
- Update any old `sl` binaries that might be using `https://www.shiftleft.io`
- Update your firewalls; see our that you should allowlist
- Update any scripts calling Qwiet URLs \(e.g., scripts calling the Qwiet API, any Terraform modules you use to deploy Qwiet AI by Harness\)
- Update your SAML/SSO configuration

Please ensure that you've updated the domain name by **1 August 2022**. We recommend that you implement any necessary changes and test before the changeover date.

## 25 October 2021Direct link to heading(id-25-october-2021)

Our research team has learned that the `ua-parser-js` package has been compromised with malicious code by threat actors. The versions affected include:
- `pkg:npm/ua-parser-js@0.7.29`
- `pkg:npm/ua-parser-js@0.8.0`
- `pkg:npm/ua-parser-js@1.0.0`

You can read more of our research in [this article](https://blog.shiftleft.io/evolving-threat-series-infiltrating-npms-supply-chain-ua-parser-js-356cd50ec527).

As of 25 October 2021, a review of dependencies used by active I-SCA customers shows that none of the applications scanned by Qwiet AI by Harness are using affected versions of `ua-parser-js`.

### RecommendationsDirect link to heading(recommendations)
- Avoid upgrading or rolling back to the affected versions of `ua-parser-js`.
- [Scan your applications](../../../sast-and-sca/prezero/oss-vulnerabilities.md) to generate a new SBoM and check for the versions listed above.

| [Previous Product information](../../../sast-and-sca/prezero/product-information.md) | [Next Findings type coverage](../../../sast-and-sca/prezero/product-information/coverage.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.