---
title: "flex-pricing"
path: /harness-ai/subscriptions-and-licenses/flex-pricing.md
depth: 2
in_degree: 3
out_degree: 2
images_b64: 0
---
## OverviewDirect link to heading(overview)

Harness Flex Pricing replaces product-by-product purchasing with one SKU, the Harness Subscription Unit \(HSU\). A single pool of HSUs provides access to the entire Harness platform and is drawn down as your teams use capabilities. Pay only for what you use and purchase more HSUs when you run out.

Four agents across the Autonomous SDLC draw on one pool. Access all capabilities in Harness.

Agent

What it does

Sample capabilities

**Software Delivery Agent**

Moves changes safely to production

Deployments, Builds, Infrastructure, Databases, Artifacts, Code Repos, Feature Flags

**Security Testing Agent**

Finds and fixes risk before it ships

Security Testing Orchestration \(STO\), Static Application Security Testing \(SAST\), Software Composition Analysis \(SCA\), Supply Chain Security \(SCS\)

**Runtime Protection Agent**

Protects apps, APIs, and AI in production

API Posture Management, API Advanced Protection, AI Posture Management, AI Firewall

**Cost Management Agent**

Controls and optimizes AI and cloud costs

AI & Cloud Costs, Engineering Efficiency

**More Agents**

Additional capabilities in the Harness Platform

SRE Agent, DevX Agent, Resilience Agent, Engineering Insights

## What are Harness Subscription Units \(HSUs\)?Direct link to heading(what-are-harness-subscription-units-hsus)

A Harness Subscription Unit \(HSU\) is a standardized unit for measuring usage across all Harness capabilities. The number of HSUs consumed varies by capability, feature, and type of activity, for example, a Deployment Service, a Build Repository, or an STO scan each consume a different number of HSUs.

## How it worksDirect link to heading(how-it-works)
- **Purchase HSUs.** Buy a pool of HSUs to be utilized by your team.
- **Use them anywhere.** With access to everything in Harness, you can consume HSUs across the Harness platform.
- **Monitor consumption.** Monitor your HSU balance and daily usage by organization, project, capability and metric, with data available to download for further auditing.
- **Scale as needed.** Add HSUs as your usage scales.

This model removes the need to predict which capabilities you will use or how much capacity you will need. You can adjust usage across capabilities as your requirements change.

## Why Flex PricingDirect link to heading(why-flex-pricing)
- **Simple:** One SKU on the order form, one pool of units, one published rate card.
- **Flexible:** Utilize on any capability, any time in the term. Add HSUs as usage grows.
- **Outcome oriented:** Metrics tied to outcomes, spend aligns with value delivered by Harness.

## HSU pricing tiersDirect link to heading(hsu-pricing-tiers)

Harness offers tiered HSU pricing based on your organization's needs:

Tier

Price per HSU

Best for

**Free**

$0.00

Small teams, with 1,000 HSUs included every month

**Essentials**

$0.75

Scaling teams that need more than the 1,000 included HSUs

**Enterprise**

Contact sales

Large organizations with scale, governance and support needs

**HSUs on the Free plan**

The Harness Free plan enables teams of up to 25 members to access the entire platform with 1,000 HSUs provided every month, with no credit card and no contract required. These free units reset each calendar month and cover the everyday needs of a small team. The Essentials plan also includes 1,000 HSUs every month, so scaling teams only pay for usage above that.

## Rate cardsDirect link to heading(rate-cards)

Each plan publishes its own rate card, with every capability, metric and definition and the HSUs it consumes.
- [Free rate card](https://www.harness.io/pricing/rate-card-free)
- [Essentials rate card](https://www.harness.io/pricing/rate-card-essentials)
- [Enterprise rate card](https://www.harness.io/pricing/rate-card-enterprise)

## Flex Pricing billingDirect link to heading(flex-pricing-billing)

All capabilities are billed on calendar month boundaries \(January 1-31, February 1-28, and so on\), regardless of when your contract starts. If your contract begins mid-month, Harness prorates the first month.

## Full visibility into what you use in HarnessDirect link to heading(full-visibility-into-what-you-use-in-harness)

View your HSU balance, daily usage, and drilldowns by organization, project, capability, and metrics in one place, from the Subscriptions page in the Harness platform.
- **Drilldowns.** Four levels of drill down: organization, project, capability, and metric allows you to see how your teams are consuming HSUs.
- **Data export.** Export both HSU volume and underlying usage metrics to have full transparency and auditability of usage on the Harness platform.

## Overage handlingDirect link to heading(overage-handling)

Harness Flex Pricing allows overage so your work is not interrupted even if you exceed your purchased HSU pool.

### How overage worksDirect link to heading(how-overage-works)
- **No service interruption:** Your work continues even if you exceed your HSU pool.
- **Overage billing:** Extra usage is billed at your plan's per-HSU rate, invoiced monthly in arrears.
- **Automatic tracking:** Overage is included in your monthly invoice.
- **Usage alerts:** You receive email notifications at 80%, 90%, and 100% of your HSU limit \(go to below to review alert details\).

### Overage pricing exampleDirect link to heading(overage-pricing-example)

If your monthly consumption exceeds the HSUs included in your contract, the additional usage is billed at the per-HSU overage rate on your plan. This overage charge appears on your next monthly invoice.

**Example:** Your team purchased 50,000 HSUs but consumed 55,000 HSUs in a given month.

**Purchased HSUs**

50,000

**Actual usage**

55,000

**Overage**

55,000 - 50,000 = 5,000 HSUs

**Overage rate**

$0.75 / HSU

**Additional charge**

5,000 x $0.75 = $3,750

**Avoid overage charges, top up your HSU pool proactively**

Overage HSUs are charged at a higher rate than the HSUs included in your contract. If you expect your usage to exceed your purchased HSU allocation, contact your Harness account team before you reach that limit.

Increasing your committed HSUs in advance is typically more cost-effective than paying overage charges.

## Usage alertsDirect link to heading(usage-alerts)

Harness automatically notifies Account Administrators when HSU consumption reaches key usage thresholds. Notifications are sent once per threshold during each billing cycle. You can monitor your current consumption and review notification history on the Subscriptions page.

Usage threshold

Notification

**80%**

Review your usage and plan for additional capacity if needed.

**90%**

You are nearing your purchased HSU limit.

**100%**

You have reached your purchased HSU limit. Additional usage is billed as overage.

## Frequently asked questionsDirect link to heading(frequently-asked-questions)

What can I use HSUs for?

You can use HSUs across all Harness capabilities, including those in the Software Delivery, Security Testing, Runtime Protection and Cost Management agents, and more. You spend them based on your actual usage without assigning them to specific capabilities in advance.

How is usage measured?

Each capability has its own metric, and the HSUs it consumes are listed on the rate card for your plan. For example:
- **Deployments - Service:** a flat rate per Service under management each month, covering unlimited deployments of that service to any number of environments. A Service is anything you deploy independently, such as a microservice, a monolith, a Lambda function or a scheduled job.
- **Builds - Repository:** a flat rate per Repository each month, covering all builds, branches and pull requests. There is no charge per build.
- **Security Testing Scans:** scans are counted per scan run. Supply Chain Security is a separate step from Security Testing Orchestration \(STO\) and is metered separately.

Does an external tool or registry count toward my usage?

Only what runs or is stored in Harness is metered. Builds on your own infrastructure do not use Harness Cloud build minutes, and artifacts kept in an external registry are not charged as Harness Artifact Registry storage.

Are there free HSUs?

Yes. The Free and Essentials plans each include 1,000 HSUs every month at no charge. Enterprise meters from the first HSU consumed.

What happens if I exceed my HSU limit?

Your usage is not blocked. You receive alerts as you approach your purchased HSUs and when you exceed them, so you can plan an expansion with your account team. Terms for usage beyond your commitment are set out in your contract.

Do unused HSUs expire each month?

Free HSUs expire monthly. The 1,000 HSUs included each month on Free and Essentials reset on the first of the calendar month and do not carry over. Paid HSUs are based on your contract term. They are drawn down from your pool as you use them, with no monthly reset, and unused units do not carry past the end of the term. For exact terms, refer to your contract.

How can I track HSU usage?

You can track usage from the Subscriptions page, which shows how HSUs are consumed across capabilities, along with details about project, organization, resources, and activity.

Can I add more HSUs later?

Yes. You can purchase additional HSUs at any time. You can add them to your current contract or start a new commitment.

Do I need to enable each capability?

No. Capabilities are available once your account is on Flex Pricing, and you only use HSUs for what you run. A small number of capabilities are provisioned on request, so ask your account team if you do not see one.

Can I disable capabilities?

Yes. You can use role-based access control \(RBAC\) to control which users and teams have access to each capability, so capabilities you do not want in use stay unavailable. You only consume HSUs for the capabilities that are used.

Which plan is right for my team?

We recommend the following:
- **Free:** Best for small teams. Up to 25 members get the entire platform with 1,000 HSUs every month, with no credit card and no contract.
- **Essentials:** Best for scaling teams that need more than the 1,000 included HSUs. Each month includes 1,000 HSUs, and you buy additional HSUs as your usage grows.
- **Enterprise:** Best for usage at scale, with the governance, security and support commitments that go with it.

Who should I contact for pricing or usage guidance?

Reach out to your Harness account team for help with usage analysis, planning your HSU pool, or making changes to your contract.

## Transition to Flex PricingDirect link to heading(transition-to-flex-pricing)

If you are currently on a and would like to move to Flex Pricing, contact [Harness Support](mailto:support@harness.io). They can help you understand how your current usage maps to Harness Subscription Units \(HSUs\) and guide you through the transition process.

| [Previous Release Updates](../../harness-ai/use-harness-ai/release-updates.md) | [Next Manage Subscriptions](../../harness-ai/subscriptions-and-licenses/subscriptions.md) |

Last updated 15 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.