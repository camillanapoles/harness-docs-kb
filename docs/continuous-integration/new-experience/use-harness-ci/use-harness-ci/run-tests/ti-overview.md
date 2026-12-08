---
title: "ti-overview"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md
depth: 5
in_degree: 18
out_degree: 11
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will be able to understand:
- How TI identifies and runs only the tests relevant to your code changes, including changed code, changed tests, and new tests.
- The components that make up TI and how they communicate during a build.
- How to configure unique JUnit report files when using test splitting with the Test step.
- How to configure a `.ticonfig.yaml` file to exclude specific tests and files from TI analysis.
- Where to find test reports and the call graph visualization after a build runs.
* * *

## How Test Intelligence worksDirect link to heading(how-test-intelligence-works)

Test Intelligence uses *test selection* to run only those tests that are relevant to code changes. This includes changes to your software's code, as well as changes to your tests \(new or modified tests\). Instead of always running all unit tests, TI selects only the relevant subset of unit tests and skips the rest.

When you create a pull request, TI uses the following metrics to select tests:
- **Changed code**: TI queries Git to learn exactly which code changed in a specific build. TI uses this data to select tests that are associated directly or indirectly with the source code changes. TI selects these tests as part of the subset of the tests run in the pipeline. TI skips tests that are not needed because there were no relevant code changes.
 - Changes to certain files, such as `build.gradle`, `pom.xml`, and so on, can cause TI to select all tests due to the potential broad impact of these files. If a certain file is not relevant to the code you want to test, you can configure TI to .
- **Changed tests**: When a test is changed, TI selects and runs that test, even if the code the test covers has not changed.
- **New tests**: When you add a new test, TI selects and runs that test. This ensures that the test is running successfully and also finds correlations between the new test and new/existing code.

TI is always up to date and syncs when you merge code to any branch. To ensure TI functions correctly for pull requests, the Git webhook trigger must include at least the **Synchronize** and **merge** and/or **close** events. These events are critical for TI to update its call graph and commit data accurately after a pull request is finalized, and to rerun the pipeline when additional commits are pushed to the PR. The terminology and behavior vary slightly across SCM providers:
- In Harness Code and GitHub, the **close** event covers both merged and non-merged pull requests.
- In GitLab, you must explicitly enable both **merge** and **close** events since they are treated as separate triggers. **Sync** is the **Synchronize** equivalent event in GitLab.

After a build runs, TI gives you full visibility into which tests were selected and why. This can help you identify negative trends and gain insights to improve test quality and coverage. You can find the test results and the TI call graph visualization on the **Build details** page. The call graph visualization shows the changed classes and methods that caused each test to be selected.

Test Intelligence architecture

Test Intelligence is comprised of a **TI service**, a **Test Runner Agent**, and the **Test** step.
- **TI service**: The TI service manages the data about repositories, git-commit graphs, test results, and call graphs. When a build runs, TI service uses a list of added/modified files with the call graph to identify which tests to run.
 - The TI service can receive real-time Git webhook notifications for any commit or merge. The TI service pulls the Git commit-graph and other metadata from Git for test selection.
 - When the TI Test Runner Agent sends a call graph generated from a PR, the TI service keeps that data in a staging area in case the PR does not get merged into the target branch \(such as `main`\). Once the TI receives the merge notification from Git, it updates and inserts the partial call graph with the target branch's call graph.
- **Test Runner Agent**: The Test Runner Agent runs on the build infrastructure. It is responsible for communicating with the TI service. Whenever a **Test** step initializes, the Test Runner Agent provides the TI service with the build number, commit-id, and other details, and the TI service returns the list of selected tests. The Test Runner Agent runs the selected tests. After all the tests run, the Agent parses the test results and uploads the results along with the newly-generated call graph.
- **Test step**: While you can also run tests in a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md), to enable Test Intelligence, you must use the **Test** step. TI identifies the programming language and uses the **Test** step to run the selected tests in that step's container. The **Test** step, through the Test Runner Agent, parses the test results and returns the results to the TI service.
* * *

## Test Intelligence stepDirect link to heading(test-intelligence-step)

For instructions on using the Test Intelligence step, see [Test Intelligence step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v2.md).

### Handling report files with parallelismDirect link to heading(handling-report-files-with-parallelism)

If you are using **parallelism** \(test splitting\) with the **Test** step, ensure that each parallel execution generates a **unique** JUnit result file. Otherwise, the aggregated test results might show duplicated or incorrect entries.

In your test script, use one of the following variables to generate unique result files:
- `junitxml="result_<+strategy.iteration>.xml"` \(for matrix/strategy-based parallelism\)
- `junitxml="result_$HARNESS_NODE_INDEX.xml"` \(for Harness node-based parallelism\)

Also, in the **Report Paths** field of the **Test** step, use a wildcard to capture all generated reports, for example:

This ensures that TI parses all the test reports accurately and avoids duplication in the **Tests** tab.

### Test and file exclusionsDirect link to heading(test-and-file-exclusions)

If you want Test Intelligence to ignore certain tests or files, create a `.ticonfig.yaml` file in your codebase, and list the tests and files to ignore. For example:
* * *

## Test reports and test selectionDirect link to heading(test-reports-and-test-selection)

Test results and test selection are reported on the **Tests** tab. The visualization call graph provides insights into why each test was selected. You can drill down into selected tests to examine selected classes/methods in more detail.

For more information about test reports and test selection, see [View tests](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md).
* * *

## Troubleshoot Test IntelligenceDirect link to heading(troubleshoot-test-intelligence)

Refer to the [CI Knowledge Base](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for questions and issues related to Test Intelligence, including:
* * *

## Run Tests step \(legacy\)Direct link to heading(run-tests-step-legacy)

**Run Tests step is legacy**

The [Run Tests step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v1.md) is no longer the recommended way to use Test Intelligence. This section is maintained for customers currently using Test Intelligence with the Run Tests step. Go to [Test Intelligence step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v2.md) to use the current Test Intelligence implementation.

For instructions on using Test Intelligence with the Run Tests step, go to:
- [Enable TI with Run Tests step for C\#](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-for-csharp.md)
- [Enable TI with Run Tests step for Java, Kotlin, or Scala](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-for-java-kotlin-scala.md)
- [Enable TI with Run Tests step for Python](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-for-python.md)
- [Enable TI with Run Tests step for Ruby](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v1/ti-for-ruby.md)
* * *

## Related topicsDirect link to heading(related-topics)
- [Test Intelligence step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v2.md): Configure and use TI in your CI pipelines.
- [View tests](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md): Understand test results and call graph visualizations.
- [Speed up CI test pipelines using parallelism](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md): Configure test splitting to run tests in parallel.
- [Run step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md): Use a Run step for test types not supported by TI.

| [Previous Run tests in CI pipelines](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md) | [Next Test Intelligence™ step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v2.md) |

Last updated 11 days ago

Was this helpful?
```
**/result_*.xml
```
```
config:
 ignore:
  - "README.md"
  - ".ticonfig.yaml"
  - "**/*.go"
  - "**/Dockerfile*"
  - "licenses/**/*"
  - "img/**/*"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Testing is an essential part of Continuous Integration \(CI\). Testing safeguards the quality of your product before shipping. However, test cycles often involve multiple tests, and this could take a significant amount of time to run. Additionally, the tests that run might be irrelevant to the code changes that triggered the build, and running all unit tests every time the code changes is expensive and time-consuming.

Harness Test Intelligence \(TI\) improves unit test time by running only the unit tests required to confirm the quality of the code changes that triggered the build. You can also use parallelism \(test splitting\) with TI to further optimize your test times.

You can use TI with **Python**, **Java**, **Ruby**, **C\#**, **Kotlin**, or **Scala** programming languages. Test Intelligence applies to unit testing only. For other types of tests, go to [Run step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

**Test Intelligence for JavaScript \(Jest\) and Kotest**

TI for **JavaScript \(Jest\)** and **Kotest** is available with the `CI_ENABLE_RUNTESTV2_JS` feature flag. Contact [Harness Support](mailto:support@harness.io) or your account representative to enable this feature.