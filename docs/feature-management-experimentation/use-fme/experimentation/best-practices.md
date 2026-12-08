---
title: "best-practices"
path: /feature-management-experimentation/use-fme/experimentation/best-practices.md
depth: 3
in_degree: 3
out_degree: 10
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [Experimentation Foundations Playbook](../../../feature-management-experimentation/use-fme/experimentation/foundations.md) to review the foundational concepts for running experiments.
- Go to [Experiment hypothesis](../../../feature-management-experimentation/use-fme/experimentation/setup/experiment-hypothesis.md) to define a hypothesis before you launch an experiment.
- Go to [Key concepts](../../../feature-management-experimentation/use-fme/experimentation/key-concepts/index.md) to review the statistics terms used in experiments.

| [Previous Experimentation Foundations](../../../feature-management-experimentation/use-fme/experimentation/foundations.md) | [Next Events](../../../feature-management-experimentation/use-fme/experimentation/events.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Experimentation is a powerful way to drive growth and insight, but only when done with intention. This guide covers the principles that separate high-quality experiments from ones that produce misleading or meaningless results.

### Planning and purposeDirect link to heading(planning-and-purpose)

Before running any test, define [what you are trying to learn, what success looks like, and how the experiment fits your broader business goals](../../../feature-management-experimentation/use-fme/experimentation/foundations.md). Without this, even well-executed tests produce noise.

Anchor every experiment in a clear hypothesis, a reasoned prediction based on observed behavior. For example: *"Reducing the number of form fields from five to three will increase conversion rates due to reduced user friction."* A concrete hypothesis gives the experiment focus and a measurable outcome.

To prioritize which experiments to run, use the **PIE framework**: Potential, Importance, Ease. Focus first on areas with high business impact that are technically straightforward to implement.

### Design and setupDirect link to heading(design-and-setup)

Start with the problem, not the solution

Resist the urge to jump straight to a solution. Start with a user problem \(what is causing friction or drop-off?\), then design variations to address it. Solutionizing leads to narrow thinking and superficial wins.

One change at a time

Design experiments around a single change. If you adjust multiple variables simultaneously, you will not be able to attribute the result to any one of them. You can test a single change across multiple variants \(e.g., A/B/C/D\), but keep the variable itself isolated.

Choose one primary metric

Pick a single metric that determines success, tightly linked to your hypothesis \(e.g., conversion rate for a sign-up experiment\). Secondary metrics can provide context but should not drive the decision. Go to [Create a metric](../../../feature-management-experimentation/new-to-fme/get-started/create-a-metric.md) for more details.

Avoid overlapping KPIs across experiments

If multiple tests influence the same metric \(like activation rate\), their effects become impossible to disentangle. Coordinate across teams to prevent this.

You can leverage dependant flags to [exclude experiments from one another](../../../feature-management-experimentation/use-fme/experimentation/setup/mutually-exclusive-experiments.md).

Bucket users at the right point

Assign users to variants on the page where the change occurs. If your experiment is on the pricing page, only bucket users when they reach that page. Bucketing earlier dilutes and skews your audience.

You can set an for experiments.

Limit the number of treatments

Stick to **three treatments per test** \(control \+ two variants\) as a default. This balances learning with statistical power. You can use up to six treatments, but beyond that, sample size requirements grow and complexity adds diminishing returns.

### Statistical rigorDirect link to heading(statistical-rigor)

Size your sample before launching

Too few users makes results unreliable. Use a sample size calculator based on your baseline performance, expected lift, and chosen testing method. Go to to define the required sample size for the Fixed Horizon method.

Set a fixed run time

Decide how long the experiment will run before you launch it, typically one to two weeks, depending on traffic and time-to-action. Do not stop early because the numbers look good or bad. Go to to review Fixed Horizon guidance.

Do not make midway changes

Once a test is live, do not adjust copy, design, or measurement. Changes invalidate results and introduce bias.

If you have made a change or a fix, you can [re-allocate flag traffic](../../../feature-management-experimentation/use-fme/feature-management/manage-feature-flags/reallocate-traffic.md) and reset the experiment dates.

Use equal traffic splits

Unless you are using a formal ramp strategy, split traffic equally across variants. Equal exposure ensures fair comparisons and maximizes statistical power. You can use [limit exposure](../../../feature-management-experimentation/use-fme/feature-management/targeting/limiting-exposure.md) to manage ramp strategy.

Enable measurement in the platform

Before running an experiment, make sure events have been sent and measurement is enabled by toggling to percentage-based targeting in the feature definition. Go to .

Validate with an A/A test first

Run an A/A test before experimenting to confirm your metrics are behaving as expected. Go to [A/A testing](../../../feature-management-experimentation/use-fme/experimentation/setup/a-a-testing.md) to validate your setup.

### Interpret resultsDirect link to heading(interpret-results)

Be open to being wrong

The best learnings often come from unexpected results. Treat experiments as learning tools, not validation tools. If a test disproves an assumption, that is a successful experiment.

Inconclusive results are still results

An inconclusive outcome means your change had no measurable impact on users for the metrics in question. That is useful signal, not a failure.

Add metrics retroactively

Once an experiment is running, you may realize you have forgotten to track a metric or discover an interesting behavior you would like to measure.

In these cases, you can create new metrics and recalculate metric data for your experiment at any time. The key requirement is that the relevant event data must already have been sent to Harness before you add the metric.

Because of this, it is a good practice to send any events that might be relevant to the user journey from the outset, giving you the flexibility to define and analyze additional metrics later without needing to rerun the experiment.

Document everything

Record every test: win, loss, or inconclusive. Keep summaries short, jargon-free, and paired with visual aids where possible. Centralize this knowledge so the rest of the organization can benefit.

Do not overgeneralize

A result that holds in one region, channel, or customer segment may not transfer elsewhere. Revalidate before scaling.

You can set up [Dimensional Analysis](../../../feature-management-experimentation/use-fme/experimentation/experiment-results/analyzing-experiment-results/dimensional-analysis.md), which allows you to interpret your experiment data using pre-configured segments.

Organize experiments into themes

Group experiments into categories, such as onboarding, pricing, retention, UX, conversion, and so on. Over time, this surfaces patterns and builds thematic insight across teams and customer verticals. Categories like "do no harm" or "UX polish" also help set stakeholder expectations: a small UX change is unlikely to move revenue metrics directly.

### Strategic mindsetDirect link to heading(strategic-mindset)

Balance exploration and exploitation

**Exploration** means testing bold, risky ideas to find breakthroughs. **Exploitation** means fine-tuning known performers. Both have a place. A healthy experimentation roadmap blends the two.

Iterate with purpose

Iteration lets you build on your hypothesis and converge on the best solution. That said, know when to move on; if there is nothing further to learn from a line of experiments, redirect effort toward higher-priority areas.

By following these principles, you can run experiments that generate trust, insight, and meaningful growth.