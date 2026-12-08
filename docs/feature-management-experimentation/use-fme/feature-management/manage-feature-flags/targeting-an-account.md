---
title: "targeting-an-account"
path: /feature-management-experimentation/use-fme/feature-management/manage-feature-flags/targeting-an-account.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [Targeting with custom attributes](../../../../feature-management-experimentation/use-fme/feature-management/targeting/target-with-custom-attributes.md) to target users by attributes such as account.
- Go to [Create a segment](../../../../feature-management-experimentation/use-fme/feature-management/targeting/segments.md) to group users into reusable segments.

| [Previous Using flag sets to boost SDK performance](../../../../feature-management-experimentation/use-fme/feature-management/manage-feature-flags/using-flag-sets-to-boost-sdk-performance.md) | [Next Viewing User Treatments](../../../../feature-management-experimentation/use-fme/feature-management/manage-feature-flags/viewing-user-treatments.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### OverviewDirect link to heading(overview)

Traffic types that target using a key for accounts or organizations \(or schools, hospitals, or other entities\), as opposed to individual users, are often used for managing entitlements or B2B applications. You can also target based on departments, plants, locations, or any level of granularity for which you have an associated key. In this document, we will use "account" as a proxy term for all of the above.

When you want consistency of experience for all users within a single account, use the account traffic type. By providing a single ID \(the account ID\) you ensure consistent treatment across all users without needing complex user-level data.

### Measure impact in experimentsDirect link to heading(measuring-impact-in-experiments)

If you plan to measure the impact of a feature rollout by accounts using experimentation, avoid metrics that `SUM` or `COUNT` activity across users. For example:
- Account A with 1,000 users and
- Account B with 2 users

A `COUNT` or `SUM` metric will disproportionately favor Account A, skewing results.

Instead, use metrics that calculate `AVERAGE` or `PERCENTAGE`, which normalize data across accounts for fairer comparison.

### Roll out by user vs. accountDirect link to heading(rolling-out-by-user-vs-account)

If your organization is comfortable with some variability in experience consistency within accounts, you can roll out features using the user traffic type. This enables user-level experimentation and metrics such as `SUM`, `COUNT`, `AVERAGE`, and `PERCENTAGE`.

Alternatively, you can roll out by user but use the company as a custom attribute to deliver consistent experiences within each organization. This approach allows user-level analysis while maintaining organizational consistency. However, be aware that companies with vastly different user counts can affect distribution control and metric interpretation.

### Tradeoffs and strategyDirect link to heading(tradeoffs-and-strategy)

These targeting strategies have tradeoffs that teams should weigh carefully. You can:
- Roll out some features by account to ensure experience consistency, and
- Roll out others by user for detailed experimentation.

Split enables you to manage and combine these approaches to best fit your business needs.