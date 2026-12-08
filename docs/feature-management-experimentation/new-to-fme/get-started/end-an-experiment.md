---
title: "end-an-experiment"
path: /feature-management-experimentation/new-to-fme/get-started/end-an-experiment.md
depth: 3
in_degree: 2
out_degree: 12
images_b64: 0
---
## Decide when to stopDirect link to heading(decide-when-to-stop)

No single signal should trigger the end of an experiment on its own. Use the following criteria together to make a confident call:
- **Statistical significance**: The most common threshold is 95% confidence \(p-value < 0.05\), meaning the observed difference is unlikely to be due to chance. Reaching this threshold is a strong indicator that results are reliable, but it should be considered alongside the factors below.
- **Predetermined run time**: Set your experiment duration before launching and respect it. Tests should run long enough to capture weekly cycles and time-of-day variation. Ending early because results look promising is one of the most common sources of false positive. Go to for more details.
- **Sufficient sample size**: Verify that the experiment has reached the sample size you calculated before launch. Insufficient data leads to inconclusive results regardless of what the numbers look like. Use [power analysis](../../../feature-management-experimentation/use-fme/experimentation/setup/power-analysis.md) to validate.
- **Practical significance**: A statistically significant result may not be meaningful in practice. Consider whether the observed change is large enough to matter for your business objectives, not just whether it clears the statistical threshold.
- **Stability of results**: If results have remained consistent over a reasonable period with no signs of reversal, that stability is a positive signal. Erratic fluctuations suggest more time is needed.
- **Maximum recommended duration**: Harness recommends running experiments for no longer than six weeks. Beyond this point, external factors can introduce noise that is difficult to account for. Exceptions include experiments measuring lagging metrics like churn, revenue, or repeat visits, particularly for products with low visit frequency \(e.g., insurance providers where users may visit monthly\).

**Testing methods**

How you decide to end an experiment depends on which testing algorithm you are using.
- **Fixed Horizon**: Complete a pre-experiment sample size calculation and run to the predetermined duration. Do not look at results until the experiment has run its course \(minimum two weeks\). Go to .
- **Sequential**: You can end the experiment when statistical significance is reached, as the platform continuously evaluates results and allows early stopping when a clear winner emerges. Go to .

## Understand possible outcomesDirect link to heading(understand-possible-outcomes)

One variation significantly outperforms the others on your primary metric. This gives you a clear direction: roll out the winning treatment. Go to below.

A variation performs worse than the control. This is valuable; it confirms the change had a negative impact and should not be shipped. Treat this as a learning: the experiment protected your users from a worse experience. Consider whether the underlying hypothesis is worth iterating on before moving on.

Results are inconclusive, often due to insufficient data or high variability in user behavior. Before moving to a new hypothesis, ask:
- Has the experiment run long enough?
- Was the sample size sufficient?
- Were the tested changes bold enough to drive a detectable impact?
- Did the change address a real user problem?
- Was the hypothesis well-formed?

If any of these are no, consider extending the run or redesigning before concluding.

There is no statistically significant difference between variations. This likely means the change had no meaningful impact on your metric. You may choose to maintain the current version and redirect effort toward higher-impact hypotheses.

If metric cards display no data, go to .

## Consider primary and secondary metricsDirect link to heading(consider-primary-and-secondary-metrics)

Experiments are typically concluded based on the primary metric. If you have a secondary metric you are closely monitoring, factor it into your decision using the following approach:

Primary metric

Secondary metric

Recommended action

Winner

No negative impact

Roll out the winning treatment.

Negative impact

Investigate the tradeoff before rolling out.

Inconclusive

No significant difference

Consider iterating or moving on.

Loser
Do not ship; evaluate whether to iterate.

## Conclude an experimentDirect link to heading(conclude-an-experiment)

### Roll out the winning treatmentDirect link to heading(roll-out-the-winning-treatment)

If you do not have immediate engineering resources to hardcode the change, you can roll out the winning treatment directly in Harness FME:
1. In the feature flag's targeting rules, change the percentage split to 100% for the winning treatment across all relevant targeting rules.
2. The winning experience is now served to all users via the feature flag while you complete the permanent code change.

### Remove the experiment and address tech debtDirect link to heading(remove-the-experiment-and-address-tech-debt)

To fully conclude the experiment:
1. Remove the `getTreatment` call from your source code. There is no "stop" button in the UI; removing the SDK evaluation is what ends the experiment.
2. Once removed, the feature flag will no longer have active targeting or receive traffic.
3. Optionally, use the to stop tracking impressions before the code change is deployed.

To manage this process across your team, use the [rollout board](../../../feature-management-experimentation/use-fme/feature-management/setup/rollout-board.md), [approval flows](../../../feature-management-experimentation/use-fme/feature-management/setup/approval-flows.md), and [tags](../../../feature-management-experimentation/management-and-administration/tags.md) to track post-experiment cleanup.

Removing the `getTreatment` call stops MTK, event, and impression tracking for that experiment. You can delete the associated feature flag from the **Feature Flags** page after the experiment ends; this does not delete the experiment results.

### Store and share resultsDirect link to heading(store-and-share-results)

Complete the following steps to store and share your results:
1. Analyze results and supporting metrics in the [experiment dashboard](../../../feature-management-experimentation/use-fme/experimentation/experiment-results/analyzing-experiment-results/index.md) and for any further insights to feed into future experiments.
2. Store results within the experiment dashboard for your records.
3. Use the **Share results** feature to download a copy of metric impact data in various formats, or share via URL with stakeholders.

Document a short summary of the outcome \(win, loss, or inconclusive\) and make it accessible to your team. Go to [Experimentation best practices](../../../feature-management-experimentation/use-fme/experimentation/best-practices.md) for guidance on building a searchable experiment knowledge base.

### Iterate or move onDirect link to heading(iterate-or-move-on)

If the results suggest a promising direction but not a clear winner, consider iterating:
- [**Add a feature flag**](../../../feature-management-experimentation/new-to-fme/get-started/create-a-feature-flag.md): Set up a fresh flag for the next iteration, with a refined hypothesis and updated treatments.
- [**Dynamic configuration**](../../../feature-management-experimentation/use-fme/feature-management/setup/dynamic-configurations.md): For faster iterations without requiring engineering work each time, use dynamic configuration to allow non-technical team members to adjust pre-defined components directly.
- [**Reallocate traffic**](../../../feature-management-experimentation/use-fme/experimentation/experiment-results/reallocate-traffic.md): If you planned for iterations in advance, you can edit treatments to create a new version and use reallocate to re-randomize traffic without setting up a new flag.

If there is nothing further to learn from this line of experimentation, move on to the next highest-priority hypothesis.

## Next stepsDirect link to heading(next-steps)
- Go to [Manage the Feature Flag Lifecycle](../../../feature-management-experimentation/new-to-fme/get-started/manage-the-feature-flag-lifecycle.md) to retire the flag after the experiment.
- Go to [Archive a feature flag](../../../feature-management-experimentation/use-fme/feature-management/manage-feature-flags/archive-a-feature-flag.md) to archive a flag that is no longer needed.

| [Previous Build a Resilient Integration](../../../feature-management-experimentation/new-to-fme/get-started/build-a-resilient-integration.md) | [Next Manage the Feature Flag Lifecycle](../../../feature-management-experimentation/new-to-fme/get-started/manage-the-feature-flag-lifecycle.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Knowing when to stop an experiment is as important as knowing how to design one. Ending too early risks acting on noise; ending too late wastes traffic and delays decisions. This page covers how to recognize when an experiment is ready to conclude, how to interpret the outcome, and what to do next in Harness FME.