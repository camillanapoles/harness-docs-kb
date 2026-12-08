---
title: "test-report-ref"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md
depth: 5
in_degree: 14
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What test report formats Harness CI supports \(JUnit XML and TRX\)
- How to configure test report paths in Run and Test steps for common languages
- Where to find JUnit converters and formatters for tools that do not produce JUnit XML natively
- How to troubleshoot missing or incorrectly parsed test reports

## Before you beginDirect link to heading(before-you-begin)
- **Harness CI pipeline**: A CI pipeline with a Build stage and test execution steps configured.
- **Test runner**: A test framework that produces JUnit XML or TRX output, or a converter that transforms output to JUnit XML.

### Supported test report formatsDirect link to heading(supported-test-report-formats)

Harness supports the following test report formats:
- **JUnit XML** — The standard format for test reports. Most testing frameworks either produce JUnit XML by default or have plugins to generate it. Go to for specification details.
- **TRX** — .NET test reports \(`.trx` files\) are automatically converted to JUnit XML format. When using .NET, enable log reporting when running tests \(for example, `dotnet test -l:trx`\) to generate TRX reports.

If your test tool does not produce JUnit XML or TRX by default, go to for conversion tools.

For optimal rendering in the Harness UI, there is a limit of 8,000 characters per field. If a field in your XML file contains more than 8,000 characters, the output might render incorrectly on the **Tests** tab.
* * *

### JUnit XML format resourcesDirect link to heading(junit-xml-format-resources)

Use these resources to learn about JUnit XML formatting.
- [Common JUnit XML format and examples from Testmo](https://github.com/testmoapp/junitxml)
- [Examples of JUnit XML format mapping from IBM](https://www.ibm.com/docs/en/developer-for-zos/16.0?topic=formats-junit-xml-format)
- [Apache Ant JUnit schema](https://github.com/windyroad/JUnit-Schema)

### Tools with built-in JUnit XML outputDirect link to heading(tools-with-built-in-junit-xml-output)

Here are some Harness YAML examples for test tools that produce JUnit XML output by default.

### C, C\+\+Direct link to heading(c-c)

CTest Output JUnit

You can use the [--output-junit](https://cmake.org/cmake/help/latest/manual/ctest.1.md#cmdoption-ctest-output-junit) command with CTest.

### Java - GradleDirect link to heading(java-gradle)

Gradle

Run step:

Test step:

### PHPDirect link to heading(php)

PHPUnit

### PythonDirect link to heading(python)

For Python, use pytest or unittest. You can also [use pytest to run unittest](https://docs.pytest.org/en/latest/how-to/unittest.md).

Pytest in a Run step

This example runs pytest in a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

If you use [test splitting](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) with pytest in a Run step, you must set `junit_family=xunit1` in your code repo's `pytest.ini` file or include `-o junit_family="xunit1"` in the step's `command`.

Pytest with Test Intelligence \(Test step\)

This example runs pytest with [Test Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md).

### Ruby - CucumberDirect link to heading(ruby-cucumber)

Cucumber

### JUnit converters, formatters, and pluginsDirect link to heading(junit-converters-formatters-and-plugins)

If your test tool does not automatically produce test results in JUnit XML format, there are JUnit converters, formatters, and plugins available for all major languages. Some examples of conversion tools and corresponding Harness YAML are provided below.

### C\ - .NET Core, NUnitDirect link to heading(c-net-core-nunit)
- [NUnit to JUnit](https://github.com/nunit/nunit-transforms/tree/master/nunit3-junit)
- [.NET trx2JUnit](https://github.com/gfoidl/trx2junit)

Example: NUnit to JUnit

### ClojureDirect link to heading(clojure)
- [Kaocha JUnit Plugin](https://clojars.org/lambdaisland/kaocha-junit-xml)
- [Clojure.test JUnit Plugin](https://github.com/ruedigergad/test2junit)

### GoDirect link to heading(go)

Go Junit Report

You can use the [go-junit-report](https://github.com/jstemmer/go-junit-report) tool.

### Java - MavenDirect link to heading(java-maven)

Maven Surefire Plugin

This example uses the [Maven Surefire Plugin](https://maven.apache.org/surefire/maven-surefire-plugin/).

### JavaScriptDirect link to heading(javascript)

ESLint

[ESLint JUnit Formatter](https://eslint.org/docs/latest/use/formatters/#junit)

Jest

[Jest JUnit Reporter](https://www.npmjs.com/package/jest-junit)

Karma

[Karma JUnit Reporter](https://www.npmjs.com/package/karma-junit-reporter)

Mocha

[Mocha JUnit Reporter](https://www.npmjs.com/package/mocha-junit-reporter)

### Ruby - Minitest, RSpecDirect link to heading(ruby-minitest-rspec)

Minitest

Add the [Minitest Junit Formatter](https://github.com/aespinosa/minitest-junit) to your Gemfile.

RSpec

Add the [RSpec JUnit formatter](https://rubygems.org/gems/rspec_junit_formatter) to your Gemfile.

### Code coverage reports and test report artifactsDirect link to heading(code-coverage-reports-and-test-report-artifacts)

For information about code coverage reports and publishing report URLs to the **Artifacts** tab, go to Code Coverage.

## TroubleshootingDirect link to heading(troubleshooting)

Test suites incorrectly parsed

Go to for resolution steps.

Test reports missing

Go to for resolution steps.

Test report truncated on the Tests tab

Go to for resolution steps.

Specifying multiple test report paths

Go to for resolution steps.

Test Intelligence call graph is empty

Go to for resolution steps.

## Next stepsDirect link to heading(next-steps)
- Go to [View tests](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) to explore test results on the Tests tab in the Harness UI.
- Go to [Test Intelligence overview](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md) to learn how Harness selects which tests to run.
- Go to [Test management overview](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-management-overview.md) to learn about flaky test detection, quarantine, and policies.

| [Previous Test Policies](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) | [Next View tests](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) |

Last updated 1 month ago

Was this helpful?
```bash
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   shell: Sh
   command: |-
    mkdir build
    cmake -S . -B build
    ctest --test-dir build --output-junit out.xml
   reports:
    type: JUnit
    spec:
     paths:
      - /harness/build/out.xml
```
```bash
       - step:
         type: Run
         ...
         spec:
          shell: Sh
          command: |-
           test --tests
          ...
          reports:
           type: JUnit
           spec:
            paths:
             - "/harness/results.xml"
           type: JUnit
```
```bash
       - step:
         type: Test
         name: Intelligent Tests
         identifier: test
         spec:
          command: test --tests
          shell: Sh
          ...
          reports:
           - "/harness/results.xml"
```
```bash
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   shell: Sh
   command: |-
    mkdir -p /harness/phpunit
    phpunit --log-junit /harness/phpunit/junit.xml tests
   reports:
    type: JUnit
    spec:
     paths:
      - /harness/phpunit/junit.xml
```
```bash
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   shell: Sh
   command: |-
    . venv/bin/activate
    mkdir /harness/test-results
    pytest --junitxml=harness/test-results/junit.xml
   reports:
    type: JUnit
    spec:
     paths:
      - /harness/test-results/junit.xml
```
```bash
       - step:
         type: Test
         name: Intelligent Tests
         identifier: test
         spec:
          command: |-
           python3 -m venv .venv
           . .venv/bin/activate

           python3 -m pip install -r requirements/test.txt
           python3 -m pip install -e .

           pytest --junitxml=out_report.xml
          shell: Python
          ...
          reports:
           - out_report.xml*
```
```bash
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   shell: Sh
   command: |-
    bundle check || bundle install
    mkdir -p /harness/cucumber
    bundle exec cucumber --format junit --out /harness/cucumber/junit.xml
   reports:
    type: JUnit
    spec:
     paths:
      - /harness/cucumber/junit.xml
```
```bash
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   shell: Powershell
   command: |-
    cd dotnet-agent/TestProject1
    wget -UseBasicParsing https://dot.net/v1/dotnet-install.ps1 -o dotnet-install.ps1
    .\dotnet-install.ps1
    dotnet build

    wget https://raw.githubusercontent.com/nunit/nunit-transforms/master/nunit3-junit/nunit3-junit.xslt -o nunit3-junit.xslt

    "C:/Program Files (x86)/NUnit.org/nunit-console/nunit3-console.exe" dotnet-agent/TestProject1/bin/Debug/net48/TestProject1.dll --result="UnitTestResults.xml;transform=nunit3-junit.xslt"
   reports:
    type: JUnit
    spec:
     paths:
      - UnitTestResults.xml
```
```bash
- step:
  type: Run
  identifier: test
  name: Test
  spec:
   shell: Sh
   command: |-
    go install github.com/jstemmer/go-junit-report/v2@latest
    go test -v ./... | tee report.out
    cat report.out | $HOME/go/bin/go-junit-report -set-exit-code > report.xml
   reports:
    type: JUnit
    spec:
     paths:
      - report.xml
```
```bash
       - step:
         type: Run
         ...
         spec:
          shell: Sh
          command: |-
           test -Dmaven.test.failure.ignore=true -DfailIfNoTests=false
          ...
          reports:
           type: JUnit
           spec:
            paths:
             - "target/surefire-reports/*.xml"
           type: JUnit
```
```bash
       - step:
         type: Test
         name: Intelligent Tests
         identifier: test
         spec:
          command: test -Dmaven.test.failure.ignore=true -DfailIfNoTests=false
          shell: Sh
          ...
          reports:
           - "target/surefire-reports/*.xml"
```
```bash
- step:
  type: Run
  name: Run ESLint Tests
  identifier: run_eslint_tests
  spec:
   shell: Sh
   command: |
    mkdir -p /harness/reports
    eslint ./src/ --format junit --output-file /harness/reports/eslint.xml
  reports:
   type: JUnit
   spec:
    paths:
     - "/harness/reports/eslint.xml"
```
```bash
- step:
  type: Run
  name: Run Jest Tests
  identifier: run_jest_tests
  spec:
   shell: Sh
   command: |
    yarn add --dev jest-junit
    jest --ci --runInBand --reporters=default --reporters=jest-junit
  envVariables:
   JEST_JUNIT_OUTPUT_DIR: "/harness/reports"
  reports:
   type: JUnit
   spec:
    paths:
     - "/harness/reports/*.xml"
```
```
- step:
  type: Run
  name: Run Karma Tests
  identifier: run_karma_tests
  spec:
   shell: Sh
   command: |
    npm install
    mkdir /harness/junit
    karma start ./karma.conf.js
  envVariables:
   JUNIT_REPORT_PATH: /harness/junit/
   JUNIT_REPORT_NAME: test-results.xml
  reports:
   type: JUnit
   spec:
    paths:
     - "/harness/junit/test-results.xml"
```
```bash
- step:
  type: Run
  name: Run Mocha Tests
  identifier: run_mocha_tests
  spec:
   shell: Sh
   command: |
    npm install
    mkdir /harness/junit
    mocha test --reporter mocha-junit-reporter --reporter-options mochaFile=./path_to_your/file.xml
  reports:
   type: JUnit
   spec:
    paths:
     - "/harness/junit/test-results.xml"
```
```bash
- step:
  type: Run
  name: Run Ruby Tests
  identifier: run_ruby_tests
  spec:
   shell: Sh
   command: |
    bundle check || bundle install
    bundle exec rake test --junit
  reports:
   type: JUnit
   spec:
    paths:
     - "/harness/report.xml"
```
```bash
- step:
  type: Run
  name: Run RSpec Tests
  identifier: run_rspec_tests
  spec:
   shell: Sh
   command: |
    bundle check --path=vendor/bundle || bundle install --path=vendor/bundle --jobs=4 --retry=3
    mkdir /harness/rspec
    bundle exec rspec --format progress --format RspecJunitFormatter -o /harness/rspec/rspec.xml
  reports:
   type: JUnit
   spec:
    paths:
     - "/harness/rspec/rspec.xml"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Results on the [Tests tab](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) are parsed from test reports specified in the **Report Paths** setting in **Run** and **Test** steps.