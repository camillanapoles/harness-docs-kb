---
title: "run-tests-in-ci"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md
depth: 5
in_degree: 12
out_degree: 11
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to run tests using Run steps and Test steps in a CI pipeline
- How to improve test times with Test Intelligence and test splitting
- How to view test results in Harness
- How to configure JUnit XML test reports

## Before you beginDirect link to heading(before-you-begin)
- **Harness CI pipeline**: A [CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md) configured.
- **Code repository**: A connected codebase with tests to run.

You can run any type of test for any codebase in a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

For example, this step runs `pytest` and produces a test report in JUnit XML format.

```bash
- step:
  type: Run
  name: Pytest
  identifier: Pytest
  spec:
   shell: Sh
   command: |-
    pytest test_main.py --junit-xml=output-test.xml
   reports:
    type: JUnit
    spec:
     paths:
      - output-test.xml
```
For more information about configuring **Run** steps, go to [Use Run steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

Harness supports code coverage in **Run** steps.

The **Test** step is required to [enable Test Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md). You can use **Test** steps with or without Test Intelligence; however, the **Test** step does not support all languages yet.

This example runs tests with Maven and Test Intelligence, and it produces a test report in JUnit XML format.

```bash
- step:
  type: Test
  name: RunTestsWithIntelligence
  identifier: RunTestsWithIntelligence
  spec:
   command: |-
    mvn test -Dmaven.test.failure.ignore=true -DfailIfNoTests=false
    mvn package -DskipTests
   shell: Sh
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: maven:3.8-jdk-11
   intelligenceMode: true
   reports:
    - "target/surefire-reports/*.xml"
```
For more information about configuring **Test** steps and Test Intelligence, go to [Test Intelligence overview](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md).

### Improve test timesDirect link to heading(improve-test-times)

These Harness CI features can improve test times:
- **Test Intelligence:** Test Intelligence speeds up your test cycles by running only the unit tests required to confirm the quality of the code changes that triggered a build. You must [use the **Test** step to enable Test Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v2.md).
- **Test splitting \(parallelism\):** You can use parallelism with either the **Run** or **Test** steps to speed up test times. For more information, go to [Split tests in Run steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) or .
- **Step groups:** You can [use step groups](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/group.md) to organize and condense pipelines that run a lot of tests.

You might also try these test optimization practices:
- Use mock services in your unit tests, rather than setting up and connecting to third-party services. Mockups can often test your code as well as fully-running services but with fewer resources.
- Avoid integration tests in your build pipelines when possible. You might want to move these to a separate pipeline.
- Look for obsolete tests that you can delete.
- Look for unnecessary `sleep` statements in your unit test code.
- Order your tests so that the tests most likely to fail run first.

### Test resultsDirect link to heading(test-results)

You can [view test results](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) in Harness.

## TroubleshootingDirect link to heading(troubleshooting)

Test suites incorrectly parsed

Go to in the CI Knowledge Base.

Test reports missing

Go to in the CI Knowledge Base.

Does Harness support test splitting \(parallelism\)?

Go to in the CI Knowledge Base.

How do I use Test Intelligence?

Go to in the CI Knowledge Base.

Test Intelligence call graph is empty

Go to in the CI Knowledge Base.

## Next stepsDirect link to heading(next-steps)
- Go to [Test Intelligence overview](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) to learn how Test Intelligence selects and runs only relevant unit tests.
- Go to [Test Intelligence step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v2.md) to configure the Test step and enable Test Intelligence.
- Go to [Format test reports](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) to learn about supported test report formats.
- Go to [Upload test results](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-reports.md) to publish test reports from your pipeline.

| [Previous Run Tests](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests.md) | [Next Test Intelligence™ overview](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can run all types of tests in CI pipeline, including integration tests, functional tests, mutation tests, unit tests, and more.

To run tests in CI pipelines, you can use **Run** steps or **Test Intelligence** steps \(also known as **Test** steps\).