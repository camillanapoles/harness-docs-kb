---
title: "test-intelligence-and-coverage"
path: /continuous-integration/use-harness-ci/use-harness-ci/code-coverage/test-intelligence-and-coverage.md
depth: 4
in_degree: 1
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How Test Intelligence and code coverage work together without collapsing coverage on pull requests
- How to configure coverage in your build for Java and Python
- How to run tests through the Harness test executor \(`hcli htx`\)
- How to set the coverage output location and upload per-test results
- Which build tools, test frameworks, and coverage tools support per-test coverage attribution

## Before you beginDirect link to heading(before-you-begin)

You need:
- A **Test** step with **Intelligence Mode** enabled. Go to [Test Intelligence™ step](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v2.md) to set one up.
- A coverage tool already configured in your build. Harness does not add one for you. Go to .
- A test command that runs through the Harness test executor, `hcli htx`. This is what wires test selection and coverage collection together, and it is required. Go to .
- At least one previous run on the branch, so Test Intelligence has a baseline. Go to for how baselines are established.

**Feature flags required**

Per-test coverage is available with the `CI_ENABLE_RUNTESTV2_JAVA_V2_FF` feature flag for Java, and the `CI_ENABLE_RUNTESTV2_PYTHON_V2_FF` feature flag for Python. Contact [Harness Support](https://support.harness.io/) or your account representative to enable them.

### Supported languagesDirect link to heading(supported-languages)

Language

Test framework

Coverage tool

Java and other JVM languages

JUnit 5 / JUnit Platform

JaCoCo

Python

pytest

coverage.py / pytest-cov

Other languages supported by Test Intelligence do not yet produce per-test coverage. For those, use standard code coverage as described in the [Onboarding Guide](../../../../continuous-integration/use-harness-ci/use-harness-ci/code-coverage/onboarding.md).

## Step 1: Configure coverage in your buildDirect link to heading(step-1-configure-coverage-in-your-build)

Harness collects coverage using the coverage tool your build already runs. If your build has no coverage tool configured, the step still succeeds and your tests still run, but no coverage is produced.

JaCoCo must be configured in your build. Harness does not bundle a copy of JaCoCo and will not add one.

For Maven, add the `jacoco-maven-plugin` to your `pom.xml`. For Gradle, apply the `jacoco` plugin in your `build.gradle`.

For Maven, JaCoCo must be declared in the POM that your build command runs against. In a multi-module repository, declaring JaCoCo only in a child module is not detected.

If JaCoCo is missing, the step log shows:

Your underlying build command does not change. You still run `mvn test` or `./gradlew test`, but through the test executor as shown in .

No build configuration is required. Harness configures coverage collection for you, and installs `coverage` and `pytest-cov` into the step environment if they are not already present.

Your underlying test command does not change. You still run `pytest`, but through the test executor as shown in .

By default, only source files that your tests import appear in the results. To report files that no test touched as 0% rather than omitting them, set `TI_COVERAGE_SOURCE` to your source directory:

Use a colon to list more than one directory, for example `src:lib`.

## Step 2: Run your tests through the test executorDirect link to heading(step-2-run-your-tests-through-the-test-executor)

Per-test coverage works out of the box only when your tests run through the Harness test executor, `hcli htx`. Put `hcli htx --` in front of the command you already run:

Everything after `--` is your own command, passed through untouched. Keep your existing flags, profiles, and arguments exactly as they are.

If you run the test command directly rather than through `hcli htx`, your tests still run and Test Intelligence still selects tests, but no per-test coverage is produced and skipped tests are not credited with their stored coverage.

To split tests across parallel steps, pass `-p` with the number of workers, for example `hcli htx -p 16 -- pytest`. Go to for how to size this.

## Step 3: Set the coverage output locationDirect link to heading(step-3-set-the-coverage-output-location)

Set `TI_COVERAGE_OUTPUT_PATH` on the **Test** step to a directory inside your workspace. This is where Harness writes the coverage results, and it is the path you upload in the next step.

Without this variable, results are written to an internal directory outside your workspace that the upload command does not search by default. Setting it is the simplest way to make the results easy to find.

## Step 4: Upload the coverage resultsDirect link to heading(step-4-upload-the-coverage-results)

Coverage is not uploaded automatically. Add an upload command so the results reach the Harness UI.

Harness writes one results file per step, named with a `_tiRunner.json` suffix, into the directory from Step 3. Point `hcli cov upload` at that directory:

If you run the Test step with , each parallel step writes its own results file. Upload them all, and Harness combines them into a single coverage number.

## Step 5: Add a quality gate \(optional\)Direct link to heading(step-5-add-a-quality-gate-optional)

Coverage collected this way works with quality gates like any other coverage data:

Go to for the full set of threshold options.

## Verify your setupDirect link to heading(verify-your-setup)

Confirm per-test coverage is working end to end:
1. Run the pipeline twice on the same branch. The first run establishes the Test Intelligence baseline and runs every test.
2. On the second run, confirm the **Tests** tab shows tests being skipped.
3. Go to the **Coverage** tab and confirm coverage is reported for the full codebase, not only the tests that ran.

Go to [Understanding Results](../../../../continuous-integration/use-harness-ci/use-harness-ci/code-coverage/understanding-results.md) for how to read the coverage numbers.

## Coverage opt-outDirect link to heading(coverage-opt-out)

To run Test Intelligence without collecting coverage, set `HTX_DISABLE_COVERAGE` to any value on the step:

Tests still run and Test Intelligence still selects tests, but no coverage is collected and none is uploaded. Turning coverage off also removes the coverage check from test selection, so Test Intelligence goes back to skipping tests based on code changes alone.

## Supported configurationsDirect link to heading(supported-configurations)

Coverage is always collected when a supported coverage tool is present. The table below describes when Harness can attribute coverage to *individual* tests. Where a configuration is unsupported for per-test attribution, coverage is still collected for the run as a whole: you keep your coverage numbers, but skipped tests cannot be credited with their stored coverage.

Build tool

Per-test coverage

Maven with Surefire 3.x

Supported

Gradle 7.3 and later

Maven with Failsafe

Expected to work, not yet verified

Bazel, Ant, sbt

Not supported

Framework

JUnit 5 \(Jupiter\)

JUnit 4 through the Vintage engine

Spock

JUnit 4 run without JUnit Platform

Whole-run coverage only

TestNG

JUnit 5 features such as `@Nested`, `@ParameterizedTest`, and `@Suite` are all supported.

Cobertura, Clover, OpenClover

For Python, coverage.py 7.0 or later is required. Harness installs a compatible version if one is not present.

### Things to knowDirect link to heading(things-to-know)

A few behaviors are worth keeping in mind:
- **Coverage is tracked per test file.** A test file is the smallest unit Harness attributes coverage to, for both Java and Python. Individual test methods within a file are not tracked separately.
- **Tests run sequentially within each test process.** Harness runs tests in order inside each process so it can tell which test covered which lines. Running steps in parallel is unaffected, and so is Test Intelligence .
- **If you force parallel execution inside a test process**, for example with JUnit's `@Execution(CONCURRENT)` or by setting `junit.jupiter.execution.parallel.enabled` yourself, Harness respects your setting and falls back to whole-run coverage.
- **Gradle daemons started before the step began** are not instrumented. If coverage is missing on a Gradle build, run with `--no-daemon`.

## TroubleshootingDirect link to heading(troubleshooting)

No coverage appears in the Coverage tab

Work through these in order:
1. Confirm your test command runs through `hcli htx`. This is the most common cause. A command such as `mvn test` on its own produces no per-test coverage. Go to .
2. Confirm the feature flag for your language is enabled. Without it, Test Intelligence runs normally but no per-test coverage is collected.
3. Confirm your build has a coverage tool configured. For Java, check the step log for the "JaCoCo was not found" message described in .
4. Confirm the upload step ran and found files. If the path matched nothing, the upload command reports that no coverage files were found.
5. Confirm `TI_COVERAGE_OUTPUT_PATH` points to the same directory your upload command reads from.

Coverage drops sharply on pull requests

This usually means coverage is being collected but skipped tests are not being credited with their stored coverage. Check that:
- Your test command runs through `hcli htx`. Without it, Test Intelligence still skips tests but no coverage is recorded for the ones that ran.
- `HTX_DISABLE_COVERAGE` is not set on the step. Disabling coverage also removes the coverage check from test selection.
- The branch has a completed baseline run. Until a baseline exists, there is no stored coverage to reuse. Go to .
- Your configuration supports per-test attribution. Review : a configuration that falls back to whole-run coverage cannot credit skipped tests.

Coverage is missing for one parallel step only

Each parallel step writes its own results file. If your upload command points at a single file rather than a pattern, only one step's results are uploaded. Use a glob that matches every file in the output directory, as shown in .

## Next stepsDirect link to heading(next-steps)
- Go to [Understanding Results](../../../../continuous-integration/use-harness-ci/use-harness-ci/code-coverage/understanding-results.md) to interpret coverage metrics and set up PR comments.
- Go to [Advanced Settings](../../../../continuous-integration/use-harness-ci/use-harness-ci/code-coverage/advanced-settings.md) to exclude files from coverage and roll the setup out across an organization.
- Go to [Test Intelligence™ overview](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) to learn how test selection works.

| [Previous Understanding Results](../../../../continuous-integration/use-harness-ci/use-harness-ci/code-coverage/understanding-results.md) | [Next Manage dependencies](../../../../continuous-integration/use-harness-ci/use-harness-ci/manage-dependencies.md) |

Last updated 1 month ago

Was this helpful?
```
[coverage-isolator] JaCoCo was not found in this build, so per-test coverage collection was skipped.
```
```
envVariables:
 TI_COVERAGE_SOURCE: src
```
```
command: hcli htx -- mvn test
```
```
command: hcli htx -- ./gradlew test
```
```
command: hcli htx -- pytest tests/
```
```
- step:
  type: Test
  name: Intelligent Tests
  identifier: test
  spec:
   command: hcli htx -- mvn test
   intelligenceMode: true
   envVariables:
    TI_COVERAGE_OUTPUT_PATH: /harness/coverage
```
```bash
- step:
  type: Run
  name: Upload Coverage
  identifier: upload_coverage
  spec:
   shell: Sh
   command: |-
    hcli cov upload --file=/harness/coverage/*_tiRunner.json
```
```bash
hcli cov wait-until --gt=70 --patch-gt=80 --timeout=1m
```
```
envVariables:
 HTX_DISABLE_COVERAGE: "true"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Normally, Test Intelligence and code coverage pull in opposite directions: Test Intelligence speeds up builds by running only the tests affected by your changes, while coverage numbers assume every test ran. Running both naively makes coverage collapse on every pull request, because the tests that were skipped look like tests that covered nothing.

Test Intelligence with Code Coverage resolves that. When you enable both, Harness records coverage for each test individually as your tests run, and reuses the stored coverage for tests that were skipped. You get the speed of Test Intelligence and coverage numbers that reflect your whole suite.

Harness also uses this data when deciding what to skip: a test is only skipped when coverage for it has already been recorded. If a test has no coverage on file, it runs, even if Test Intelligence would otherwise have skipped it.