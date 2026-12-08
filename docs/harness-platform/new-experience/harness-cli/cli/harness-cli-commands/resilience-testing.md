---
title: "resilience-testing"
path: /harness-platform/new-experience/harness-cli/cli/harness-cli-commands/resilience-testing.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** Go to [Install and upgrade](../../../../../harness-platform/new-experience/harness-cli/cli/overview.md) and [Authenticate](../../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md) to set up the CLI.

### Load testsDirect link to heading(load-tests)

List and inspect load tests:

```
harness list loadtest
harness get loadtest my-test
```
Create a load test from a YAML file:

```bash
harness create loadtest -f loadtest.yaml
```
Create from an existing template:

```bash
harness create loadtest:from_template -f config.yaml
```
Create from a JSON definition:

```bash
harness create loadtest:from_json -f definition.json
```
View available runtime variables for a test:

```
harness list loadtest:variables my-test
```
Execute a load test and stream results:

Override runtime variables at execution time:

Sync a load test definition:

Update or delete a load test:

### Test runsDirect link to heading(test-runs)

List and inspect test runs:

Inspect run results in detail:

Stop or rerun a test run:

### ScriptsDirect link to heading(scripts)

List and manage load test scripts and their revision history:

### TemplatesDirect link to heading(templates)

List and manage reusable load test templates:

View template variables and YAML definition:

Manage template revisions:

### Composite load testsDirect link to heading(composite-load-tests)

A composite load test groups multiple individual load tests to run as a coordinated set. List composite tests to see all defined groupings in the account.

### Usage reportsDirect link to heading(usage-reports)

View usage summaries and reports. These commands are account-wide and ignore `--org` and `--project`:

### Next stepsDirect link to heading(next-steps)
- **Supported resources and actions**: View the full [Resilience Testing resource matrix](../../../../../harness-platform/new-experience/harness-cli/cli/supported-resources-and-actions.md).
- **Global flags and output**: Learn about [output formats and pagination](../../../../../harness-platform/new-experience/harness-cli/cli/global-flags-and-output-formats.md).

| [Previous Harness Worker Agents](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/harness-worker-agents.md) | [Next Knowledge Graph](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/knowledge-graph.md) |

Last updated 7 days ago

Was this helpful?
```bash
harness execute loadtest my-test --follow
```
```bash
harness execute loadtest my-test --set targetUsers=50
```
```
harness execute loadtest:sync my-test
```
```bash
harness update loadtest my-test -f updated-loadtest.yaml
harness delete loadtest my-test
```
```
harness list loadtest_run my-test
harness get loadtest_run my-test/run-123
```
```
harness get loadtest_run:summary my-test/run-123
harness list loadtest_run:metrics my-test/run-123
harness list loadtest_run:graph my-test/run-123
harness list loadtest_run:requests my-test/run-123
harness list loadtest_run:endpoints my-test/run-123
```
```
harness execute loadtest_run:stop my-test/run-123
harness execute loadtest_run:rerun my-test/run-123
```
```
harness list loadtest_script:revisions my-script
harness get loadtest_script my-script
harness get loadtest_script:revision my-script/rev-2
harness update loadtest_script my-script
```
```bash
harness list loadtest_template
harness get loadtest_template my-template
harness create loadtest_template -f template.yaml
harness update loadtest_template my-template -f updated-template.yaml
harness delete loadtest_template my-template
```
```
harness list loadtest_template:variables my-template
harness get loadtest_template:yaml my-template
```
```bash
harness list loadtest_template_revision my-template
harness get loadtest_template_revision my-template/rev-1
harness create loadtest_template_revision my-template/v2 -f rev.yaml
harness delete loadtest_template_revision my-template/rev-1
```
```bash
harness list composite_loadtest
harness list composite_loadtest --format json
harness create composite_loadtest <id> --loadtest <loadtest-id> --probe <probe-id>
```
```
harness list loadtest_usage
harness get loadtest_usage
harness get loadtest_usage:report
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the Harness CLI to manage the Resilience Testing module, including load tests, test runs, scripts, templates, and usage reports. Supports JMeter, Locust, and k6.

The Resilience Testing module in the Harness CLI manages load tests, test runs, scripts, and templates. It supports JMeter, Locust, and k6.