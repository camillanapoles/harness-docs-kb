---
title: "power-analysis"
path: /feature-management-experimentation/use-fme/experimentation/setup/power-analysis.md
depth: 4
in_degree: 5
out_degree: 4
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [Sample size calculator](../../../../feature-management-experimentation/use-fme/experimentation/key-concepts/sample-size-calculator.md) to estimate the sample size that your experiment needs.
- Go to [Experiment settings](../../../../feature-management-experimentation/use-fme/experimentation/setup/experiment-settings.md) to configure the power threshold for your account.

| [Previous Anonymous and logged in users](../../../../feature-management-experimentation/use-fme/experimentation/setup/anonymous-and-logged-in-users.md) | [Next Metric Selection](../../../../feature-management-experimentation/use-fme/experimentation/setup/metric-selection.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Power measures an experiment's ability to detect an effect, if possible. Formally, the power of an experiment is the probability of rejecting a false null hypothesis.

A commonly used value for statistical power is 80%, which means that the metric has 80% chance of reaching significance if the true impact is equal to the minimum likely detectable effect. Assuming all else is equal, a higher power increases the recommended sample size needed for your feature flag. In statistical terms, the power threshold is equivalent to 1 - β.

For more information, see the documentation.