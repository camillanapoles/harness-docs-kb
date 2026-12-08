---
title: "scan-policy-performance"
path: /web-application-and-api-protection/api-security-testing/advanced-usage/policies/scan-policy-performance.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will be able to understand:
- What you need in place before running a scan with a predefined policy.
- How predefined policies perform as API counts increase, according to traffic type.
* * *

## Performance testingDirect link to heading(performance-testing)

The performance results provide a reference as API counts increase. They are based on controlled testing under realistic performance conditions. The results highlight how scan duration and test-case count scale across policies, helping you select the right policy and traffic type for your use case.

### ScopeDirect link to heading(scope)

The following table defines the scope of the testing:

Parameter

Value

Environment

Production-like benchmark environment

Traffic type

Replay, DAST

API counts

10, 20, 40, 80

Policies

Eight predefined policies

Auth hook

Enabled on echo app

Runners

1 \(to isolate variables\)

### Fixed test configurationDirect link to heading(fixed-test-configuration)

The following parameters were held constant across all runs, ensuring comparable results:

Replay

DAST

App

`echo` \(perf-echo\)

`echo`

Pipeline `test_type`

`perf_replay`

`perf_quick_live`

`policy_type`

Built-in name

API latency

200 ms

Authentication

Enabled

Request headers

5

Request body

20

Request query

Scenarios per API

40

API buffer %

25%

Scan execution threads

CLI version

2.7.0 or later

1

Runner configuration

2 CPU, 4Gi Memory

Production
* * *

## ResultsDirect link to heading(results)

The test results show the execution times and the number of test cases generated as the API count increases, according to the traffic type.

### Replay scanDirect link to heading(replay-scan)

The following tables show the performance results of the 8 predefined policies for Replay scans:

**PipelineScanPolicy**

API count

Execution time

Tests generated

10

31s

130

32s

260

41s

520

80

1 min

1.04k

**DailyScanPolicy**

5 min

12.45k

8 min

24.90k

14 min

49.80k

26 min

99.60k

**SafeScanPolicy**

300

1.2 min

600

2 min

1.20k

2.40k

**QuickScanPolicy**

6 min

16.94k

11 min

33.88k

20 min

67.74k

38 min

135.52k

**PciDssScanPolicy**

25.92k

13 min

49.13k

23 min

96.11k

40 min

176.04k

**OwaspTopTenScanPolicy**

7 min

27.32k

50.87k

100.59k

41 min

191.96k

**WeeklyScanPolicy**

29.28k

58.55k

24 min

117.10k

75

45 min

219.57k

**ExtensiveScanPolicy**

16 min

100.61k

35 min

208.30k

1 hr 12 min

424.29k

2 hr 16 min

850.01k

### DAST scanDirect link to heading(dast-scan)

The following tables show the performance results of the 8 predefined policies for DAST scans:

**PipelineScanPolicy**

48s

88

174

344

1 min 22s

684

**DailyScanPolicy**

4 min 35s

1.69k

9 min 4s

3.39k

16 min 21s

6.75k

32 min 10s

13.48k

**SafeScanPolicy**

58s

1 min 10s

1 min 29s

**QuickScanPolicy**

6 min 43s

2.44k

11 min 15s

4.86k

23 min 8s

9.72k

43 min 45s

19.41k

**PciDssScanPolicy**

8 min 53s

3.88k

17 min 19s

7.72k

24 min 56s

13.39k

1 hr 11 min 17s

31.01k

**OwaspTopTenScanPolicy**

9 min 46s

4.04k

14 min 41s

7.06k

25 min 51s

13.99k

1 hr 17 min 45s

32.14k

**WeeklyScanPolicy**

14 min 52s

5.15k

26 min 43s

10.28k

43 min 10s

18.48k

1 hr 49 min 16s

41.09k

**ExtensiveScanPolicy**

33 min 52s

14.88k

55 min 29s

26.00k

1 hr 54 min 18s

54.69k

| [Previous Policies](../../../../web-application-and-api-protection/api-security-testing/advanced-usage/policies.md) | [Next Vulnerability Types](../../../../web-application-and-api-protection/api-security-testing/advanced-usage/vulnerability-types.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traceable's API Security Testing \(APIST\) provides you with a set of predefined scan policies you can use without defining your own attack selections. Each predefined policy bundles a fixed set of test plugins chosen for a specific testing requirement, so you can start scanning without deciding which individual attacks to enable.

Predefined policies appear alongside your own policies under **Testing → Policies**. Go to [Policies](../../../../web-application-and-api-protection/api-security-testing/advanced-usage/policies.md) to learn about predefined policies. Traceable measures the performance of predefined policies to help you anticipate scan behavior before running one in your own environment.