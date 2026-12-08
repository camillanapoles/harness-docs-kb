---
title: "semgrep-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep/semgrep-scanner-reference.md
depth: 7
in_degree: 7
out_degree: 20
images_b64: 1
---
### Important notes for running Semgrep scans in STODirect link to heading(important-notes-for-running-semgrep-scans-in-sto)
- This integration uses the [Semgrep Engine](https://github.com/semgrep/semgrep), which is open-source and licensed under [LGPL 2.1](https://tldrlegal.com/license/gnu-lesser-general-public-license-v2.1-(lgpl-2.1)).
To run scans using a licensed version of [Semgrep Code](https://semgrep.dev/products/semgrep-code), add your Semgrep token in the field.
<details>
<summary>Menu</summary>

- STO Semgrep steps include the following rulesets by default:
 - [auto](https://semgrep.dev/p/auto)
 - [bandit](https://semgrep.dev/p/bandit)
 - [brakeman](https://semgrep.dev/p/brakeman)
 - [eslint](https://semgrep.dev/p/eslint)
 - [findsecbugs](https://semgrep.dev/p/findsecbugs)
 - [flawfinder](https://semgrep.dev/p/flawfinder)
 - [gosec](https://semgrep.dev/p/gosec)
 - [phps-security-audit](https://semgrep.dev/p/phpcs-security-audit)
 - [security-code-scan](https://semgrep.dev/p/security-code-scan)

</details>

Some rulesets include Pro rules that are available only with a paid version of Semgrep. For more information, go to the [Semgrep Registry](https://semgrep.dev/explore).
- If you want to add trusted certificates to your scan images at runtime, you need to run the scan step with root access.
You can set up your STO scan images and pipelines to run scans as non-root and establish trust for your proxies using custom certificates. For more information, go to [Configure your pipeline to use STO images from private registry](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).
- The following topics contain useful information for setting up scanner integrations in STO:
 - [What's supported in STO](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md)
 - [Security Testing Orchestration FAQs](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md)
 - [Optimize STO pipelines](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md)

### Set-up workflowsDirect link to heading(set-up-workflows)

Orchestration scans

To scan a code repository, you need [Harness Code Repository](https://app.gitbook.com/s/oTP6ysjQCQlt5GlFHRfs/README) or a [Harness connector](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9) to your Git service.

**Add the Semgrep scanner**

Do the following:
1. Add a **Build** or **Security** stage to your pipeline.
2. Configure the stage to point to the [codebase](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) you want to scan.
3. Add a Semgrep step to the stage.

**Set up the Semgrep scanner**

**Required settings**
1. Scan mode =
2. Target and Variant Detection =

**Optional settings**
- — Stop the pipeline if the scan detects any issues at a specified severity or higher
- — Useful for debugging

**Scan the repository**

Save your pipeline and then select **Run**.

The pipeline scans your code repository and then shows the results in [Vulnerabilities tab](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md).

Ingestion scans

**Add a shared path for your scan results**
1. Add a **Build** or **Security** stage to your pipeline.
2. In the stage **Overview**, add a shared path such as `/shared/scan_results`.

**Copy scan results to the shared path**

There are two primary workflows to do this:
- Add a Run step that runs a Semgrep scan from the command line and then copies the results to the shared path.
- Copy results from a Semgrep scan that ran outside the pipeline.

For more information and examples, go to [Ingestion scans](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).

Add a Semgrep step to the stage and set it up as follows.
1. = Ingestion
2. — Usually the repo name
3. — Usually the scanned branch. You can also use a [runtime input](../../../../../../../harness-platform/use-harness-platform/variables-and-expressions/runtime-input-usage.md) and specify the branch at runtime.
4. — For example, `/shared/scan_results/semgrep-scan.json`

### Semgrep step configurationDirect link to heading(semgrep-step-configuration)

The recommended workflow is to add a Semgrep step to a Security Tests or CI Build stage and then configure it as described below.

#### ScanDirect link to heading(scan)

**Scan Mode**
- **Orchestration** Configure the step to [run a scan](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) and then ingest, normalize, and deduplicate the results.
- **Ingestion** Configure the step to [read scan results from a data file](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) and then ingest, normalize, and deduplicate the data.

**Scan Configuration**

You can use this setting to select the set of Semgrep rulesets to include in your scan:
<details>
<summary>Links</summary>

- **Default** Include the following rulesets:
 - [bandit](https://semgrep.dev/p/bandit)
 - [brakeman](https://semgrep.dev/p/brakeman)
 - [eslint](https://semgrep.dev/p/eslint)
 - [findsecbugs](https://semgrep.dev/p/findsecbugs)
 - [flawfinder](https://semgrep.dev/p/flawfinder)
 - [gosec](https://semgrep.dev/p/gosec)
 - [phps-security-audit](https://semgrep.dev/p/phpcs-security-audit)
 - [security-code-scan](https://semgrep.dev/p/security-code-scan)
- **No default CLI flags** Run the `semgrep` scanner with no additional CLI flags. This setting is useful if you want to specify a custom set of rulesets in **Additional CLI flags**.
- **p/default** Run the scan with the [default ruleset](https://semgrep.dev/p/default) configured for the Semgrep scanner.
- **Auto only** Run the scan with the [recommended rulesets specific to your project](https://semgrep.dev/p/auto).
- **Auto and Ported security tools** Include the following rulesets:
 - [auto](https://semgrep.dev/p/auto)
 - [brakeman](https://semgrep.dev/p/brakeman)
 - [eslint](https://semgrep.dev/p/eslint)
 - [findsecbugs](https://semgrep.dev/p/findsecbugs)
 - [flawfinder](https://semgrep.dev/p/flawfinder)
 - [gitleaks](https://semgrep.dev/p/gitleaks)
 - [gosec](https://semgrep.dev/p/gosec)
 - [phps-security-audit](https://semgrep.dev/p/phpcs-security-audit)
 - [security-code-scan](https://semgrep.dev/p/security-code-scan)
- **Auto and Ported security tools except p/gitleaks**

</details>


#### TargetDirect link to heading(target)

**Type**
- **Repository** Scan a codebase repo.
In most cases, you specify the codebase using a code repo connector that connects to the Git account or repository where your code is stored. For information, go to [Configure codebase](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).

**Target and variant detection**

When **Auto** is enabled for code repositories, the step detects these values using `git`:
- To detect the target, the step runs `git config --get remote.origin.url`.
- To detect the variant, the step runs `git rev-parse --abbrev-ref HEAD`. The default assumption is that the `HEAD` branch is the one you want to scan.

Note the following:
- **Auto** is not available when the **Scan Mode** is **Ingestion**.
- By default, **Auto** is selected when you add the step. You can change this setting if needed.

**Name**

The identifier for the [target](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md), such as `codebaseAlpha` or `jsmith/myalphaservice`. Descriptive target names make it much easier to navigate your scan data in the STO UI.

It is good practice to for every target.

**Variant**

The identifier for the specific variant to scan. This is usually the branch name, image tag, or product version. Harness maintains a historical trend for each variant.

**Workspace**

The workspace path on the pod running the scan step. The workspace path is `/harness` by default.

You can override this if you want to scan only a subset of the workspace. For example, suppose the pipeline publishes artifacts to a subfolder `/tmp/artifacts` and you want to scan these artifacts only. In this case, you can specify the workspace path as `/harness/tmp/artifacts`.

Additionally, you can specify individual files to scan as well. For instance, if you only want to scan a specific file like `/tmp/iac/infra.tf`, you can specify the workspace path as `/harness/tmp/iac/infra.tf`

#### Ingestion FileDirect link to heading(ingestion-file)

The path to your scan results when running an [Ingestion scan](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/myscan.latest.sarif`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your results files to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:

#### Access TokenDirect link to heading(access-token)

The access token to log in to the scanner. This is usually a password or an API key.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("my-access-token")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

#### Log LevelDirect link to heading(log-level)

The minimum severity of the messages you want to include in your scan logs. You can specify one of the following:
- **DEBUG**
- **INFO**
- **WARNING**
- **ERROR**

#### Additional CLI flagsDirect link to heading(additional-cli-flags)

Use this field to run the [`semgrep`](https://semgrep.dev/docs/cli-reference/) scanner with flags such as:

`--severity=ERROR --use-git-ignore`

With these flags, `semgrep` considers only ERROR severity rules and ignores files included in `.gitignore`.

Passing additional CLI flags is an advanced feature. Harness recommends the following best practices:
- Test your flags and arguments thoroughly before you use them in your Harness pipelines. Some flags might not work in the context of STO.
- Don't add flags that are already used in the default configuration of the scan step.
To check the default configuration, go to a pipeline execution where the scan step ran with no additional flags. Check the log output for the scan step. You should see a line like this:
`Command [ scancmd -f json -o /tmp/output.json ]`
In this case, don't add `-f` or `-o` to **Additional CLI flags**.

#### Fail on SeverityDirect link to heading(fail-on-severity)

Every STO scan step has a **Fail on Severity** setting. If the scan finds any vulnerability with the specified [severity level](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. You can specify one of the following:
- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFO`
- `NONE` — Do not fail on severity

The YAML definition looks like this: `fail_on_severity : critical # | high | medium | low | info | none`

#### SettingsDirect link to heading(settings)

You can use this field to specify environment variables for your scanner.

#### Additional ConfigurationDirect link to heading(additional-configuration)

The fields under **Additional Configuration** vary based on the type of infrastructure. Depending on the infrastructure type selected, some fields may or may not appear in your settings. Below are the details for each field
- Override Security Test Image
#### Advanced settingsDirect link to heading(advanced-settings)

In the **Advanced** settings, you can use the following options:
- [Conditional Execution](../../../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

### Configure Semgrep as a Built-in ScannerDirect link to heading(configure-semgrep-as-a-built-in-scanner)

The Semgrep scanner is available as a [built-in scanner](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/built-in-scanners.md) in STO. Configuring it as a built-in scanner enables the step to automatically perform scans using the free version without requiring any licenses. Follow these steps to set it up:
1. Search for **SAST** in the step palette or navigate to the **Built-in Scanners** section and select the **SAST** step.
2. Expand the **Additional CLI Flags** section if you want to configure optional CLI flags.
3. Click **Add Scanner** to save the configuration.

The scanner will automatically use the free version, detect scan targets, and can be further configured by clicking on the step whenever needed.

### Proxy settingsDirect link to heading(proxy-settings)

This step supports private network connectivity if you're using Harness Cloud infrastructure. For information on connectivity options, see [IP allowlisting](../../../../../../../harness-platform/use-harness-platform/references/network-and-security/ip-allowlisting.md). When using proxy configurations, the `HTTPS_PROXY` and `HTTP_PROXY` variables are automatically set to route traffic through the secure tunnel. If there are specific addresses that you want to bypass the proxy, you can define those in the `NO_PROXY` variable. This can be configured in the **Settings** of your step.

If you need to configure a different proxy, you can manually set the `HTTPS_PROXY`, `HTTP_PROXY`, and `NO_PROXY` variables in the **Settings** of your step.

**Definitions of Proxy variables:**
- `HTTPS_PROXY`: Specify the proxy server for HTTPS requests, example `https://sc.internal.harness.io`
- `HTTP_PROXY`: Specify the proxy server for HTTP requests, example `http://sc.internal.harness.io`
- `NO_PROXY`: Specify the domains as comma-separated values that should bypass the proxy. This allows you to exclude certain traffic from being routed through the proxy.

### YAML pipeline exampleDirect link to heading(yaml-pipeline-example)

The following pipeline example illustrates an orchestration workflow. It consists of a Semgrep step that scans a code repository and then ingests, normalizes, and deduplicates the results.

![][img-1]

| [Previous Semgrep](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep.md) | [Next Tutorial: SAST code scans using Semgrep](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep/sast-scan-semgrep.md) |

Last updated 1 month ago

Was this helpful?
```
  - stage:
   spec:
    sharedPaths:
     - /shared/scan_results
```
```
pipeline:
 name: semgrep-orch-test
 identifier: semgreporchtest
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: YOUR_GIT_CONNECTOR_ID
    repoName: YOUR_GIT_REPO_NAME
    build: <+input>
 stages:
  - stage:
    name: semgrep-orch
    identifier: semgreporch
    description: ""
    type: SecurityTests
    spec:
     cloneCodebase: true
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     execution:
      steps:
       - step:
         type: Semgrep
         name: Semgrep_1
         identifier: Semgrep_1
         spec:
          mode: orchestration
          config: default
          target:
           type: repository
           detection: auto
          advanced:
           log:
            level: info
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can scan your code repositories using [Semgrep](https://www.semgrep.com/) and ingest the results into STO.

For a quick introduction, go to the [SAST code scans using Semgrep](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep/sast-scan-semgrep.md) tutorial.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAd4AAACVCAIAAAB5FAyPAAABSmlDQ1BpY2MAAHjafdC/SwJhHMfxt6VIYlAhQeFwk0sWplKzWYQgIZaVTZ2nqXBeD+eFNET9EREtDW1NzQ392toiCoKgobGpIcKl5HrkBkWoz8PD8+IDz8PDF/r8qhC6G6gZlpldnFPW8xuK9x03YwwyQEjV6iKRyaQBnLM3zWdcAE+T7bdso/Hi+3i900dSnuLp3jn/x1cs1TXgB4hqwrTAFQEyDUu0fQAETPkp6UOky47PkC44vkTaXMkmpR+AIa2iFqXfgHChqy93uabvaDhxAf6SkVsGRoEg8yyQlkshR4w408yyBn/ciQNBkmwj2MWkSpkKFgoJBAKdknQKA40pwtJRInLH27PunWGnq+VhZh+47nRaFS4mIHDS6UIBGF6Fq0ehmirgxNV017diUcf+cfDc2vanDd5NaN3b9vexbbeOoP8LbpZ+AYMsY0Xh0iowAAAXfElEQVR42uzbTWsTURQG4P57P35B3Ylgs+rCSj+i0k0sunBRXLlxkS6cRQNCk0CbzNxxatJLHIkIocm9zHPIap4ELudkXk4Isxf+qum8/kdRSil9bN0TzZRSKpoppZSKZkopzU1FM6WUimZKKaWimVJKs1PRTCmlOUTz2/6Hen1RSil9VLU1U0ppJltzysellNIuqGimlFLRTCmlVDRTSml2KpoppVQ0U0opFc2UUpqdimZKKc0hmlN+QoZSSrugtmZKKc1ha075uJRS2gUVzZRSKpoppZSKZkopzU5FM6WUimZKKaWimVJKs1PRTCmlOURzyk/IUEppF9TWTCmlOWzNKR+XUkq7oKKZUkpFM6WUUtGcsob1NZmFFDSXTm5H05zRauXSSSqaU9R4g1UPVZZV+Wfd3LYubFOrWOGh0uzkdjQsqzWv3c2orVWsGNxpdpKK5nQ13uTT2fJeqpOs1STq8kYW5xVbcdDrP3n6svWKHxkOixa9PjiLOhhctrS5ErV5Z0uHw+I/df/F4cnpxdVVMb5bziuvPlPRvDONebfYc+pMKh64g9+NyWw5r+vrn62ITC2a48Wj44s4r1z6TEXzzjTm8nw+r6pEN+X16Rx+H7uazEL6fd5c47zGd/fz6vX6q/Ga4A+dEEJRjM7PvyzSuTnwYl7+LchXPQ24JY25nNG+vFqLwx+dvQ8hpNznDbU1rzen745PPjZh9+z5q/F4WidfRTHa3z9sDvzp89eYzin3mXoacJcaQvMKZVnOZvM622oOf3NbhvtKtM8ba3te377/WOyhRTGqM6nmqIPB5WJe5S/2zW63jSoIwNc8Ry8ID4B4BB4A8fMqveOicMEDQEvJBeKilpDdn4hEESnC4CZNC1KdEEKbFFWtzEVT6Nrx324tzCcdujKOd7plXefM2TkaRbs7sydndna/HZ89M3Lx8vQ6m9YmNE5Z61KwJEl4VMZqG4OP+gmOBP+JKY3XlZUf4TITBWOFjXjhgouXn9fZtIbm09SmKVgcx+pmmadmnJ/24ueJmLIo5NNOx+vT81VdKfNUvOI4jZeyKJjW0PzKteks82AwHCtvfx0PcSTsr/+T8Wo0mkwOqPs8gAss3kBwwcWr5CvTNWoNzQtCc5Ik/f5grLw96QxwpAxo1h4vN0WOCzhiaNaoNTQvCM1xnPR6/bHy9qTdj+NSoFl7vByacSGODc0qtYbmRaB5NHKPuoLVV3I7avdwZDQKHM0BxOs5ml28DM36tIbmxaB5xBPS7Sp+1P+L5lHoaP43XlSaIGOFzaEZF1y8DM3qtIbmhaE5DgHNUQ9HyoHmmHg5wI0Vtgk0x4ZmjVqrBny12sDQXF1ZTR91XVEQtEGi2eX7k2jWFQXTWtZsWbNlzQGi2TXLmvVqDc2GZkOzoVlZjMqgNTQbmg3NhmZlMSqDdg5ofvTo8e3b++vrt6rVeqVyHWGDXQ6i0nIhDM2G5pNodjV1Y4WNIkbE0Ix2Bqlq9UuVDYSNlFThoDlJnjWbh1B4Y+PnO3d+f/Dg6OioG0VDhA12OYgKA8wwVhE8Q7OhOYx42QqNVJtAqp3Dag1S/ZRFKlQYYIaxbjTfv9+CuZubv7ZaUbsdC4IBZhhzirfBMzQbmg3NQWr3D1rVGqTaa/3xVCYVBphhDKm0opn8f21tm7cN/uQUjDlla3tfXWgNzYZmjc3QTINUq2s3X5ZUnMKJ+tD8Q2O3Xm9GEW68nHAKJ964sasotIbmkqM5iGrAkqIZ1BQklSY08zJh0LJjsnA6nagIraHZ0Kx3hUbJ0TwXUm3d2tdRDcgUDJMSwlso5xuJTuhKV2WOVQNaNaCu5lZolLMaELwwKVGcVNdWGnTlezUgHy75lOdmbQoKndAVHfr81vUna67/+fDcvcbb2xX+IuwKNqnZTBtk0say5tPNmh092bB1zXPTOlLV5kYquqJDryc0WADHQguGOxehKzr0M7T+oBmSvrb6yUmZpKqjrWwm2xiaTwvNrnND83y1zR1ItTc/Uu3RoddoJs9N18kVF7qiQz9D6wmagSboFATgvtDGZdkvtDE0G5qD0ZLnpuvkigtd0aG/aKZUhuIRwYFvHq5/dnBh9/HdPN5WdgbvXu6+frG99EXng5Xe1cNnigL//9B85V78/tXu0nLnjeXj1OX8XCbndSJDdqbNW40vBZs8dGa0jJmRI+9cPq79NigPml01oEY0l60a0N2lIAWwgBcgc5I85y/UuOAz5VLl2yxeUY0CAD1FM587KZgRaHv2l7NOYLTM5Q/rvTOfd6bk45tDzwNfRPvR1jDD5cwmcJNdR1jZZia4BZuZU9g0xnly8Oc2ByVBszuiEc2lWqEx8y4FNVPw4YIIkoUs0AcAPUUzZebMiOdBMyKkz7zK3FX7ai/pJn8jbLgjvPS8DXwRLX4JLgsps5DPZnFZIG/Wh0HRQBz8QaIoCobmgNH89d3MuxTgFEcz6AOAnqKZeWGKzfOgWU6f+aHhruBk5+468mPEz8AX1OKX4LKMZhCc5/OgnHrLNvwL4X/Jg1cUBUNzwGh+71rmXQpwiqMZ9DHd7CmaK5XrUTSU0ZyHzkvLx1wvXmuTnbPLwTMXO29+F6DgV5bLTN3KSHWZrGyz9P0/7J0/btRAFIfPwQ3gAuEGOQfiFpyAni4tDR1/KiQI0KSgpdoCUUYRAiRSbBOwzBc5WKvEnp1NHGee5xtN4fV7O1rnKZ9HM+/35mDM5/6ngwSac14DD+qL13n/cLp3+Hvv3a+Hb79PRU+WfRkns+M8FZp5BB6Ex+GhCv1r3+a/GMC5OZpBHzXqFoVmVjZE8zXQDCXnRzNdNIvmiL0iNKNFuZMFjShao52smWsC+YsM+YsViV2+zNdA+scHikKZasBucNWAN7TuPz+eYUGjUDWg24B3tQ0IUvO3+NLpd4M+bgOa11xmFNwGNHmuuOQ5cJwg72Z6xv7nF+kEu3vvn2Um2HHH5DnRHNRab/JcjuSEruRkcslJWirCnbTP2Dh0JSeiueQoKDlRqB1VqI2DQm2T58ZaV2m6HjRXKtS2vNHMaE7TmTlvvwbNRdonPRQ+ljdaJJrryWuuvbyRRUHnR3NP1b7gZ6IoaKYPvfexKGgmmiMWBa0WzdUVBZ28lH6xofWUE9F8ubxRwFYtmicspc8gDOUBVGECL5rrQXPcU05qRvNiD6Dy2FbRLJpFc3TrAo9t3apU4Y3EosSuR4jzlZdvPobTGnk2oGcDtgFbtxRTgxowYYVUnO+3K6lYx+CL/cilnw14iegswbCVR6LF1ow6HHDDma/Eeus6a3bWHBfNteU1j7XV12O28ki02JpRhwNuOEOqfuRICxpY+51QEuBgLmoUBDO8bRCbUwqEzgUfuYkJB9xwLjZ4olk0i+YFW4EPCXAwF/HIGKkw4YBbR6rYaN7UCjL/R2YOhalRR+eCj9zEFCJ4olk0D6K5E260YZtoxnqVVFCYYnJ0Lq6Sajlo1iqay49CnnU58XIbMLpVNItm0Syag8WoBqtoFs2iWTQHi1ENVtEsmkXzKJovtNQBm2iObhXNolk0LzBDQzRHt4pm0SyaRXOwGNVgHUBzOM1P4dYloVk1YKxWuRowtNVZs7NmZ80VoTlKFLSKZtE82l69PlytvonmNmwTzXGtonk2NJ9FQXNP5EePn3DBx97043TNg9SB5vN4HR19IUODO22oxg/eKG90JpojWkXzPGhu+A9Zr9dN07RlN0BMH7zgx/9Hc7N0NF/E68/f0uM12E5Ofj79x87V9EYNA9G/D9wpPSLgxIe6LQIESEsRPXJAqCDxJcGFqk3S2OvYjr1Kw1t5mXUjhFpplbXbGc3Bu++QZz/5aTJWfOPu1p3HWi/1YmvODmVrHsOauy5sdeOc69OO/1gzyJfSYCJdd8WtmfTSNnW9/hnT6XtY897eW62DXmzN+aFszSNZs/feGJtFTyM0NNDNwDhuaIB8ObPeXwtrDnpVUoe7j6tK9plEKJmRX77+NAZ6sTVnibI1j2TN8/nc2nY2U22bQSFGjkwB2iB/qlpM5DpYc9DruFaHhz9gczdv3YPl9ckHSG5vPwHhye4+9LJ2oRdbc44oW/MI1nzu0F8I6b3vswoQBm2Qr3U47kdkpsLF0VivQi70uv/gWahD0SiA9yV4KkiUUOCDJwgHvZwjvTJTgVG25jFQeke21i5qz1OBQZ9JgCoIgzYGwizfjtNc53WhpFellnpNJm9geSHjWzVwmzP+iRPmSOgAQhIUPDTO+GJoPCKCLvfQDx+/kV7UzUhznRnlrwE3i8aFmDfGhN3+ev+dMRZ/9kkGiIGeEDLsc9AG+d0Xr84Wkeg6rwslvSbPX5Jenz5/35lMb289OjhI0ZpJr4c7T0mvvyVzouvMKH8NuHmUOpjOOWOMUuqolFVVl2VVFOXJyTB/HdF4AygogRjoCSGVCvvcgbxyHSaS8jqvBSW9pF3pJQTplYJGlEO9juulXtRlTnmdGeWGxsbR2J29tbaQGtWNlDMhZF2LQf4uVuPxUVACMdBrGg2qIBz2eePP0l/ndaHQS7mVXk0T6ZWARpQDvSq10gtTSH+dGWVrTuX0H6+Z3vtaO2tbY6zWRmvdNOeyEPHPEVGpEaAEYqCH4gtUQbjr/rB3Zj9NRFEc/u80+uISFfVBXGqMKAgPIgTFNgSiiBriFowaSRQlkqCgYYu2VhpsCsVaqqIoMSFohNB2tnYqk3j0mst4a3yqne13MplM+810Tu6Z+eZ2ltbw4LahFNbqpetCvSyqkUjFemW0n/Vy9100XqBQswWXmJigpfwqdW1+7fN8WAsStxDlor+ToaD0+E5O4ax2LhHl9SJBi/WypkYiFevFTjq5/lKt6ynUXG7K7cx6ZCxIgKt/BolbiDJSgwdL1eN3xfJGEOplaY14iPWi7coj1wPcTaFmy3tkYnBxW05xplKg9qwRCy9/s3ElhZpBQUFBoWZQUFBQUKgZFBQU1HEUTwOCgoKC4mlAUFBQUFCc0AAFLRVNJN4lZ97/Y1nDMMYj8XQ6W0xXVrKEaIbiZTUtP/3q7eDjYCyWlGXFKa0BCjWDglpPZVmlvxegIZfLm6nwq9Y0A3m2mE7FU4R0vSAsOz+/cPhIgFBNbSuN9/uaUm/mGJ2cmrlzd8CerQEKNbuBqqo2MTHZc68/HH6ZyUqOyFmIxOtUMBRxVs6lpSOj40zNwVC0hGo+7b/U2HRBVXM0rSja8fr22ro2Rh/0jZCv7dkaoFCz4+ns7MctW/etW1+xo+IgjTds3B2fTto8Z3NIkuwPdFDmNDgl5/9BGxrPX+zsbj93g2RqpumMdPNWH/mUZojHU2Y1f5j7TItQp7jtTNfoWOSvaqZu8sDgM76WL1+Xnodjsm7c733CjgQka34wGBoO+wOXq4+1Xr3WQ+tlb3Zd76VPuN3dTx4PtFwZC8Vs3pKgULMtaFXViQO+OllWmOb2VFbv3HXI5jmbY9Pmym3bfaeaz3pZzYuL38iSZN5oNEETy8tpRguF7/UNHUdrWh4+ekonH8izXM2fFpbo5cnmzqHhFyTovT/YO8OepKIwjn/B+gJlS9fMNVvUrJwia5aKlG1qwVAYtKGCgCgDUlGUJGwjt17YiFZrbiKTCQRljBe86Def7cwBvW04L7u7u+f5P+dcOZu/8+wPnAtnW6HZOuPp7jHgMosNrdTM1x9icSQSe0dHeYJe3ypN7rIcinPHvocm6cItiLMwAG6QLV3adiY1VUNzu6iUyQsLARU8zOZW17b4pxLV5wv13h2goB4ZnWS/XckZN71641riTLy//1mhUPL7Q51dOiiPq6BGjkbj93R6SvIXExYShocn5MfENzt14XAUCaoSYVUwW5wsCR03eh0ONzuTSRoDbm2/Hxgchbz6IeP+/peW78hicdZqtUVv8DKj2e2JAFDZ0xXgLgWiooJUUJjNHktaOBJXaLY5AwBUPQrSaJptieZy+ZfF6haXmZIc34Ngs6HBOIq5qPl8UZYKQTN/2+mfqmROvZ6nV9vOpKZqaG4X1Tg+feVqBy5zvV5vUO32eXgHNz2eFfgIOiWnp+cRcVDrcvnoC2EptOG77r6BeLVapW8slpAcoNx9u49rUCvM5ZoDXgeDawwI+sH33Jxfbmc0mc+nDerHGAHos4QcHBz+6x1dZjQzV3Dw6Yglny9wGJ5Mg1FRsR2wMs7bEQrNg4apWZtXSZuxD81oVq+Tk1Lk7Tv90CQ5NruvGc3ps2ecU31jX5hnFjnTxMcQNE+8dKihkqnPSKD8ws2zpmpo/q9qqfRzdGxSXGZK4GQyJSpbnhNcX9+WZi53THN396OguevWA4mDVOKZzLezCqvC9WZsh5GvXb+DySA57NULfBWaBfci8fEjzVxOlXUbNMmXNCpr9WBW6E+drqG5WU2nvwO7hgMfGRWHF2NB5ReLZYXmvsfPUZW0k9hrRnPza3llg7R86bQBzXxbgzh+BeC22nycOQgKmkG2GiH1KUNmpfL7ws2zpmq/Bvzb3vm1RnGFcfgDln6D3pdCW0h7V6SCWqzSpmkJTWmVoq1tUxqsbSwJ1JRASDcadQX/RcG4u4mb7Pr3Jt544SOvvKwbCVFQ52QfGZaZ88ycWWfDsy+/c07yBujaWge7Ud5GPUvL2KGj7KNXhBgbh5TGoeYPh3bFhYiY9gwiKaLJQI6fnKKROCL7Z6SuV80zM0/RocPHOMxb8N0Qoo/T/piYzB5Gvv6eHnjPW6i5+s/5VVCESJlMvnz7zpOt070btS00hEtkFOfXavVU867dI8TQPOdAnJ9qzp6JsDmHirhvIsf48clQM5FIToumnXl1eW2mKKgZg+dPyGcHxt59b3c1n6TU1YDVpUeO/o7jqH9PzS6wQ8SMqXObm1sINe8/+O0Wao6Ke3Z2Prvds3c41RzWTuFy2HsLem40WnEaiUdvpkzhbNXcR5EpXiZrfvZD/JPGBw8fMU2CnJd5ERTR9QtXcWKq+Ux9iX0K52ar/e+p+RwG7ItKmL+BWKl/V2+tz/9/nh6GPv486Mx/NS4hzo41LNyFk1n20ly7+8uvk6Dr1xs5DEjE0Wq1md3B/k8/nyjuOUsNNF4rbTZXMWa9fjEbCTRw3Pp6t7l2hx0m0iVaXm7yuh010zMa3btvOBpZBEFUvVnNMVTIISfkDOubt7p5Gl8M7OdNKeFVcx9Fl8gu5kj0fFIrNJLqsr+0tEzczGGEv72T55gKjbhjiO+38X/YYUZH332pwcOtbJFoMzAYlJE9cu1ULR/igYM/cBgdTk/P0ZhZM7lKoJHRY/y0FPecpar5tVKeJykwEy0ohxuNFcbuGNMjJg76/gefQBdOnyPuGPvuCO67dGlpm2omNY5hQIYQY9jwuWqm4OKO3OjylWsUywwkvvX2O5k1s01MnOQrgWw6km7V/HKUbDe121cXk0XwunXPXNtud5+7jJvVKPxhqTxkXHelcz86TDWTlrBD5MIEkuo/K6lqrgRtt9dDnWwx8sbAYNCNDVZ/7aExBgmx5OaqGZv3qZmAOHqempqhN+Z1kFp88eXYZjXHvxs3GqC4C8V1bfFinsaFdMgOr+PjJ2hf7dxjnkbv1mqt0s4sDtVcTRpqLus9S1VzVSghI46j5NlMqYk6nds8+RfqmbnGzLvIFla1DH306RbXEmVQQSdNgyN9+sm779v/De2x5XdGQc95AOnwVz+yGqWs9yxVzTuWEhNT6v719/Ti4oXR0cMx3WL7Paea+2j3wQZFfe+G0Kv/NKTSHUZVc6mUNd+xmCV+OweLU/jsXkjNhBu12tlS/r9S6UBR1Vw89e9eS6U7j6pmqVQqLUHNVV4hI5VKpYNArZqlUqm0hKq5ym9XKpVKB4GqZqlUKlXNUqlUKlXNUqlUWhxVzVKpVKqapVKpVKqapVKptDiqmqVSqbQENVd5hYxUKpUOArVqlkql0hKq5iq/XalUKh0EqpqlUqlUNUulUqlUNUulUmlxVDVLpVKpapZKpVKpapZKpdLiqGqWSqXSEtRc5RUyUqlUOgj0MQxPSErWJejkAAAAAElFTkSuQmCC
