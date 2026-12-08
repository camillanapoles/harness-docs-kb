---
title: "anonymous-users-maus"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-data/anonymous-users-maus.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### How do anonymous users contribute to MAUs?Direct link to heading(how-do-anonymous-users-contribute-to-maus)

MAUs are defined as unique end users evaluating flags from client-side SDKs \(JavaScript, iOS, Android, React, etc.\) over a 30-day period. If a user evaluates flags across multiple devices and sessions in a 30-day period, we count this as 1 MAU.
- Anonymous users can be assigned a target ID as any other target would, ensuring that multiple visits only account for one MAU. Essentially, you'd create a single target that applies to all of your anonymous traffic, and the anonymous traffic would be counted as one MAU.

| [Previous View the Analytics for a Flag](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-data/view-metrics.md) | [Next Use FF SDKs](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic defines anonymous users, how their data is handled in Harness Feature Flags, and how they relate to the Monthly Active Users \(MAUs\) count.

**NOTE**

Monthly Active Users \(MAUs\) are only applicable to client-side applications \(JavaScript, iOS, Android, React, etc.\).