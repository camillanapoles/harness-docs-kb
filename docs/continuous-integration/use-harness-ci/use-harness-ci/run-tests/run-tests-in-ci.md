---
title: "run-tests-in-ci"
path: /continuous-integration/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md
depth: 4
in_degree: 9
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to run tests in a CI pipeline using Run steps and Test steps
- How to improve test times using Test Intelligence and parallelism

## Before you beginDirect link to heading(before-you-begin)
- **Harness account**: You need a Harness account with CI module access.
- **CI pipeline**: You need an existing CI pipeline with a build stage configured.

You can run all types of tests in CI pipeline, including integration tests, functional tests, mutation tests, unit tests, and more.

To run tests in CI pipelines, you can use **Run** steps or **Test Intelligence** steps \(also known as **Test** steps\).

You can run any type of test for any codebase in a [Run step](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md).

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
Go to [Use Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) for configuring **Run** steps.

Harness supports code coverage in **Run** steps.

The **Test** step is required to [enable Test Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md). You can use **Test** steps with or without Test Intelligence; however, the **Test** step does not support all languages yet.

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
Go to [Test Intelligence overview](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) for configuring **Test** steps and Test Intelligence.

### Improve test timesDirect link to heading(improve-test-times)

These Harness CI features can improve test times:
- **Test Intelligence:** Test Intelligence speeds up your test cycles by running only the unit tests required to confirm the quality of the code changes that triggered a build. You must [use the **Test** step to enable Test Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v2.md).
- **Test splitting \(parallelism\):** You can use parallelism with either the **Run** or **Test** steps to speed up test times. Go to [Split tests in Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) or for more information.
- **Step groups:** You can [use step groups](../../../../harness-platform/use-harness-platform/pipelines/use-step-groups.md) to organize and condense pipelines that run a lot of tests.

You might also try these test optimization practices:
- Use mock services in your unit tests, rather than setting up and connecting to third-party services. Mockups can often test your code as well as fully-running services but with fewer resources.
- Avoid integration tests in your build pipelines when possible. You might want to move these to a separate pipeline.
- Look for obsolete tests that you can delete.
- Look for unnecessary `sleep` statements in your unit test code.
- Order your tests so that the tests most likely to fail run first.

### Test resultsDirect link to heading(test-results)

You can [view test results](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) in Harness.

## TroubleshootingDirect link to heading(troubleshooting)

Test suites are incorrectly parsed or test reports are missing

Go to the for questions and issues related to running tests in Harness CI, including test suites incorrectly parsed, test reports missing, test splitting, Test Intelligence, and empty call graphs.

## Next stepsDirect link to heading(next-steps)
- Go to [Test Intelligence overview](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) to enable Test Intelligence and run only the tests relevant to your code changes.
- Go to [Split tests in Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) to configure parallelism for faster test execution.
- Go to [View tests](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) to review test results on the Build details page.

| [Previous Run tests](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests.md) | [Next Test Intelligence™ overview](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.