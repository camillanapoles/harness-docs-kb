---
title: "sample-size-calculator"
path: /feature-management-experimentation/use-fme/experimentation/key-concepts/sample-size-calculator.md
depth: 4
in_degree: 5
out_degree: 6
images_b64: 2
---
## Next stepsDirect link to heading(next-steps)
- Go to [Power analysis](../../../../feature-management-experimentation/use-fme/experimentation/setup/power-analysis.md) to learn how statistical power affects the recommended sample size.
- Go to [Experiment settings](../../../../feature-management-experimentation/use-fme/experimentation/setup/experiment-settings.md) to configure the significance threshold, power threshold, and review period for your account.

| [Previous Multiple Comparison Correction \(MCC\)](../../../../feature-management-experimentation/use-fme/experimentation/key-concepts/multiple-comparison-correction.md) | [Next Metrics](../../../../feature-management-experimentation/use-fme/experimentation/metrics.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### Experiment sensitivityDirect link to heading(experiment-sensitivity)

When running an experiment it is important to ensure you have a large enough sample to be able to detect impacts of the size that are important to you. If your sample size is too low your experiment will be underpowered and you would be unlikely to detect a reasonably sized impact.

Experiment sensitivity refers to the ability of your experiment to detect small changes. Each metric in your experiment has a Minimum Likely Detectable Effect \(MLDE\) - this is the smallest change which, if it exists, is likely to be detected and shown as statistically significant. Impacts smaller than the MLDE may be missed and not reach significance because the sample size was too low to confidently distinguish the impact from random noise.

The larger the sample you have the smaller the impacts your experiment will be able to detect. It is often a trade-off between speed \(not having to run the experiment longer to get a larger sample size\) and sensitivity \(being able to detect smaller changes\).

It is recommended you decide how long your experiment will run up front, and resist the temptation to change your original plans if you do not reach significance after the initial run-time. This is to avoid false-positive results - if left for an infinite time, any experiment will eventually cross over into significance purely by chance.

If you have a size of impact in mind which you want your experiment to be able to detect, you can use the to work out how large a sample you need to ensure your experiment has the sensitivity to detect impacts of that size. Otherwise, you can use the to see the kinds of impacts you can expect to be able to detect for a range of experiment lengths.

Note that these equations assume a significance threshold of 0.05 and a power threshold of 80%. For simplicity, they also assume that your sample size grows by the same amount every day. This may not always be a safe assumption if, for example, you are using accounts or logged in users as a traffic type and expect many repeat visits from the same unique keys. If this is the case we recommend using an estimate of the number of new unique visitors per day averaged over the runtime you are considering.

See the section below for further information on each input.

### Sample size equationsDirect link to heading(sample-size-calculators)

By using the equations below you can see how long you need to run your experiment to have a good chance of detecting a given effect size if it does exist.

If your metric is a count, sum, average or ratio metric, use the . Otherwise, if your metric is a percent of unique users metric, use the .

#### Equation for mean metricsDirect link to heading(calculator-for-mean-metrics)

Use this equation for count, sum, average, and ratio metrics. It returns the total sample size needed across both treatments to have an 80% chance of detecting a relative change of size m m, if that change exists.

N=\(z 1−α/2\+z 1−β\)2 σ 2\(1 κ b\+1 κ c\)\(m μ b\)2 N = \\frac\{\\left\(z\_\{1-\\alpha/2\} \+ z\_\{1-\\beta\}\\right\)^\{2\}\\sigma^\{2\}\\left\(\\frac\{1\}\{\\kappa\_b\} \+ \\frac\{1\}\{\\kappa\_c\}\\right\)\}\{\\left\(m\\,\\mu\_b\\right\)^\{2\}\}

Symbol

Meaning

Where to find it

N N

Total sample size required, across both treatments

Output of the equation

m m

Target relative change to detect \(the MLDE\), as a fraction

μ b\\mu\_b

Baseline metric value

σ\\sigma

Baseline standard deviation

κ b\\kappa\_b

Fraction of traffic allocated to the baseline treatment

Your rollout percentage, as a fraction

κ c\\kappa\_c

Fraction of traffic allocated to the comparison treatment, 1−κ b 1 - \\kappa\_b

z 1−α/2 z\_\{1-\\alpha/2\}

Normal quantile for the significance threshold, 1.95996 1.95996 at α=0.05\\alpha = 0.05

Statistical settings

z 1−β z\_\{1-\\beta\}

Normal quantile for power, 0.84162 0.84162 at 80% power

To solve the other direction, for the smallest change detectable at a sample size you already expect, rearrange to:

m=\(z 1−α/2\+z 1−β\)σ μ b 1 κ b\+1 κ c N m = \\frac\{\\left\(z\_\{1-\\alpha/2\} \+ z\_\{1-\\beta\}\\right\)\\sigma\}\{\\mu\_b\}\\sqrt\{\\frac\{\\frac\{1\}\{\\kappa\_b\} \+ \\frac\{1\}\{\\kappa\_c\}\}\{N\}\}

**Worked example.** A metric with a baseline value of 10 and a standard deviation of 5, on a 50/50 rollout, targeting detection of a 5% relative change:

N=7.84888×25×4\(0.05×10\)2≈3140 N = \\frac\{7.84888 \\times 25 \\times 4\}\{\\left\(0.05 \\times 10\\right\)^\{2\}\} \\approx 3140

That is 1,570 users per treatment. At 300 users per day and a 7-day seasonality cycle, the rounds up to 14 days.

#### Equation for percent unique metricsDirect link to heading(calculator-for-percent-unique-metrics)

Use this equation for percent of unique users metrics. Because the variance of a proportion is determined by its own value, no standard deviation input is needed. Instead, the comparison proportion and the pooled proportion are derived from the baseline:

p c=\(1±m\)p b,δ=∣p c−p b∣,p ˉ=κ b p b\+κ c p c p\_c = \\left\(1 \\pm m\\right\)p\_b, \\qquad \\delta = \\left\|p\_c - p\_b\\right\|, \\qquad \\bar\{p\} = \\kappa\_b p\_b \+ \\kappa\_c p\_c

N=\[z 1−α/2 p ˉ\(1−p ˉ\)\(1 κ b\+1 κ c\)\+z 1−β p c\(1−p c\)κ c\+p b\(1−p b\)κ b\]2 δ 2\+1 κ c δ N = \\frac\{\\left\[z\_\{1-\\alpha/2\}\\sqrt\{\\bar\{p\}\\left\(1-\\bar\{p\}\\right\)\\left\(\\frac\{1\}\{\\kappa\_b\} \+ \\frac\{1\}\{\\kappa\_c\}\\right\)\} \+ z\_\{1-\\beta\}\\sqrt\{\\frac\{p\_c\\left\(1-p\_c\\right\)\}\{\\kappa\_c\} \+ \\frac\{p\_b\\left\(1-p\_b\\right\)\}\{\\kappa\_b\}\}\\right\]^\{2\}\}\{\\delta^\{2\}\} \+ \\frac\{1\}\{\\kappa\_c\\,\\delta\}

p b p\_b

Baseline proportion as a fraction, for example 0.6 for 60%

p c p\_c

Comparison proportion implied by your target change

δ\\delta

Absolute difference between the two proportions

p ˉ\\bar\{p\}

Traffic-weighted pooled proportion, used for the null variance

The trailing 1 κ c δ\\frac\{1\}\{\\kappa\_c\\delta\} term is a continuity correction, which adds a small number of extra samples. Its share of the total grows with the effect size you are targeting: under 1% of N N when detecting changes of a few percent, but around 7% when detecting a 40% change. All other symbols match the means equation above.

**Worked example.** A percent of unique users metric with a baseline value of 60%, on a 50/50 rollout, targeting detection of a 5% relative change. Here p c=0.63 p\_c = 0.63, δ=0.03\\delta = 0.03, and p ˉ=0.615\\bar\{p\} = 0.615:

N=\[1.90742\+0.81867\]2 0.03 2\+1 0.5×0.03≈8324 N = \\frac\{\\left\[1.90742 \+ 0.81867\\right\]^\{2\}\}\{0.03^\{2\}\} \+ \\frac\{1\}\{0.5 \\times 0.03\} \\approx 8324

That is 4,162 users per treatment. At 500 users per day and a 7-day seasonality cycle, the run time rounds up to 21 days.

#### Minimum sample sizeDirect link to heading(minimum-sample-size)

Both equations are subject to a floor of 355 samples per treatment, below which Harness FME cannot confidently test for significance. Per-treatment sample sizes are:

n b=⌈κ b N⌉,n c=⌈κ c N⌉n\_b = \\left\\lceil \\kappa\_b N \\right\\rceil, \\qquad n\_c = \\left\\lceil \\kappa\_c N \\right\\rceil

If either falls below 355, raise that treatment to 355 and scale the other by your rollout ratio. For example, on an 80/20 rollout where the equation returns 200 for the comparison treatment, raise the comparison treatment to 355 and the baseline treatment becomes ⌈355×80/20⌉=1420\\lceil 355 \\times 80/20 \\rceil = 1420, for a total of 1,775.

#### Experiment run timeDirect link to heading(experiment-run-time)

Convert a sample size into a run time by dividing by your expected daily sample size and rounding up to the next full seasonality cycle:

T=S⌈N d S⌉T = S\\left\\lceil \\frac\{N\}\{d\\,S\} \\right\\rceil

Where d d is your and S S is the number of . The rounding is why a sample size reached partway through day 17 still yields a 21-day recommendation on a 7-day cycle.

### Sensitivity equationsDirect link to heading(sensitivity-calculators)

The equations below run in the opposite direction to the above. Rather than asking how large a sample a target effect needs, they tell you the smallest effect you are likely to detect from an experiment of a given length.

Run time enters through the sample size. For a run time of T T days at d d users per day, substitute N=d T N = d\\,T.

Because sensitivity depends on N\\sqrt\{N\}, the MLDE falls off slowly: quadrupling your run time only halves the smallest change you can detect. There are diminishing returns to running longer, which is why it is worth deciding up front whether the detectable effect at your planned run time is small enough to be useful.

If your metric is a count, sum, average or ratio metric, use the . Otherwise, if your metric is a percent of unique users metric, use the .

#### Sensitivity for mean metricsDirect link to heading(calculator-for-mean-metrics-1)

m=\(z 1−α/2\+z 1−β\)σ μ b 1 κ b\+1 κ c d T m = \\frac\{\\left\(z\_\{1-\\alpha/2\} \+ z\_\{1-\\beta\}\\right\)\\sigma\}\{\\mu\_b\}\\sqrt\{\\frac\{\\frac\{1\}\{\\kappa\_b\} \+ \\frac\{1\}\{\\kappa\_c\}\}\{d\\,T\}\}

This returns the relative MLDE. The absolute change it corresponds to is δ=m μ b\\delta = m\\,\\mu\_b, so you can expect a significant result only if the comparison treatment moves the metric outside the range μ b±δ\\mu\_b \\pm \\delta. Changes landing inside that range are unlikely to be distinguishable from noise.

**Worked example.** A metric with a baseline value of 10 and a standard deviation of 5, on a 50/50 rollout at 300 users per day:

Run time

Total sample

MLDE \(relative\)

Significant only if comparison value is

7 days

2,100

6.11%

below 9.39 or above 10.61

14 days

4,200

4.32%

below 9.57 or above 10.43

21 days

6,300

3.53%

below 9.65 or above 10.35

28 days

8,400

3.06%

below 9.69 or above 10.31

42 days

12,600

2.50%

below 9.75 or above 10.25

70 days

21,000

1.93%

below 9.81 or above 10.19

#### Sensitivity for percent unique metricsDirect link to heading(calculator-for-percent-unique-metrics-1)

Proportions have no exact closed form for sensitivity, because the variance of the comparison treatment depends on the value you are solving for. The exact MLDE is found by solving the for m m numerically. For a quick estimate, substituting the baseline variance for the comparison variance gives:

m≈z 1−α/2\+z 1−β p b p b\(1−p b\)\(1 κ b\+1 κ c\)d T m \\approx \\frac\{z\_\{1-\\alpha/2\} \+ z\_\{1-\\beta\}\}\{p\_b\}\\sqrt\{\\frac\{p\_b\\left\(1 - p\_b\\right\)\\left\(\\frac\{1\}\{\\kappa\_b\} \+ \\frac\{1\}\{\\kappa\_c\}\\right\)\}\{d\\,T\}\}

This approximation is optimistic, reporting an MLDE smaller than the exact value. The gap is under 1% for baselines near 50%, around 4% at a 10% or 90% baseline, and around 6% at a 5% or 95% baseline. Treat it as a lower bound on the change you can detect.

The detectable range is not symmetric around the baseline. A proportion's variance is highest at 50%, so the direction that moves your metric toward 50% needs a slightly larger change to reach significance than the direction moving away from it. Above a 50% baseline the harder direction is a decrease, and below 50% it is an increase.

**Worked example.** A percent of unique users metric with a baseline value of 60%, on a 50/50 rollout at 500 users per day. The MLDE column reports the harder of the two directions:

3,500

7.84%

below 55.29% or above 64.62%

7,000

5.53%

below 56.68% or above 63.27%

10,500

4.50%

below 57.30% or above 62.67%

14,000

3.90%

below 57.66% or above 62.32%

3.18%

below 58.09% or above 61.89%

35,000

2.46%

below 58.53% or above 61.47%

Both tables assume you clear the . Below that floor Harness FME cannot test for significance at all, whatever the MLDE works out to.

### Finding your inputsDirect link to heading(using-the-calculators)

If you have the experiment pack and are unsure of any of the inputs, we recommend looking at the metric results for a similar feature flag you have already run or running a *100% off* feature flag with your intended targeting rules. You can then find the sample size, metric value and standard deviation from the [Metric Details and Trends](../../../../feature-management-experimentation/use-fme/experimentation/experiment-results/viewing-experiment-results/metric-details-and-trends.md) view reached by clicking into the metric card.

#### Expected sample size per dayDirect link to heading(expected-sample-size-per-day)

This is the total sample size expected to enter your experimental rule each day, or your Daily Active Users \(DAU\). It will be the total across both treatments rather than per treatment.

The Sample size column is shown under the Sample population section of the data table. You may need to adjust this to get to a daily estimate.

For example, imagine you see the below table for a feature flag that ran for a full week, to get the estimated sample size per day, first sum the sample sizes across the two treatments, to get 2000, then divide by 7 to get an estimated daily value of 285 users.

![][img-1]

#### Baseline Metric ValueDirect link to heading(baseline-metric-value)

This is the expected value of the metric in your control group or the value you expect to see for the treatment set as the baseline. If you are using a reference feature flag, you can also find an estimate for this value in the Metric Details and Trends view, you will need the number under the Mean column in the Metric Dispersion section of the data table.

#### Baseline Standard DeviationDirect link to heading(baseline-standard-deviation)

The standard deviation characterizes how much variation there is in your metric. It is needed for the mean metrics equation but not for the percent unique metrics equation.

You can find this value under the Stdev column in the Metric Dispersion section of the data table.

![][img-2]

#### What size \(relative%\) change do you want to be able to detect?Direct link to heading(what-size-relativepercent-change-do-you-want-to-be-able-to-detect)

This is the smallest change which, if it exists, is likely to be detected and shown as statistically significant. Impacts smaller than this may be missed and not reach significance. In this section input the smallest change to your metric that you would definitely want to know about.

#### Days in your typical seasonality cycleDirect link to heading(days-in-your-typical-seasonality-cycle)

The number of days in your seasonality cycle is similar to your review period. It is the length of time needed to ensure a representative set of users. For example, if you typically see your business-level metrics vary across different days of the week, you should use a seasonality cycle and review period of at least a week.

We encourage making decisions after full [Review Periods](../../../../feature-management-experimentation/use-fme/experimentation/experiment-results/analyzing-experiment-results/review-period-check.md) to help account for seasonality in your data. Hence, if your review period is set to 14 days, even if you had enough sample size after 12 days we still recommend running your experiment for a full review period of 14 days. The rounds the recommended run time up to the next full seasonality cycle.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
