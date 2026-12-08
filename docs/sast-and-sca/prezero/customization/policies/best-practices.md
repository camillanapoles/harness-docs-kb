---
title: "best-practices"
path: /sast-and-sca/prezero/customization/policies/best-practices.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
## UsageDirect link to heading(usage)

To use this policy, modify your invocation of `sl analyze` to include the `--policy` flag and the name of the policy as follows:

```bash
sl analyze --policy io.shiftleft/defaultWithDictAndBestPractices --app yourAppName ...
```
> The use of this policy will likely increase the number of findings for your app, and it may slow down the speed of analysis.

| [Previous Create a custom policy](../../../../sast-and-sca/prezero/customization/policies/custom-policies.md) | [Next Run a partial scan](../../../../sast-and-sca/prezero/customization/policies/partial-scan.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Qwiet offers a variation of the default policy with sensitive data dictionary that includes best practices. With this policy, Qwiet will show findings that are violations of best practices violations and attacker-reachable findings.

For example, one such finding might be a SQL injection vulnerability involving a string append operation that isn't attacker reachable. Another might involve code that dynamically generates SQL statements. These finding would be shown in the Qwiet Dashboard and flagged as `info`.