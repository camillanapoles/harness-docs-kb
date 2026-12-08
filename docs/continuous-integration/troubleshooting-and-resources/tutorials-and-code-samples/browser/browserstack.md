---
title: "browserstack"
path: /continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/browser/browserstack.md
depth: 4
in_degree: 2
out_degree: 5
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)

Go to [Set up a Kubernetes cluster build infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md) to configure the build infrastructure your BrowserStack tests run on.

| [Previous Browser Testing](../../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/browser.md) | [Next Build Infrastructure](../../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/build-infra.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[BrowserStack](https://www.browserstack.com/) is a cloud web and mobile testing platform that provides developers with the ability to test their websites and mobile applications across on-demand browsers, operating systems and real mobile devices.

### BrowserStack AutomateDirect link to heading(browserstack-automate)

[BrowserStack Automate](https://www.browserstack.com/automate-product) runs your Selenium tests on an extensive list of browsers and mobile devices, with support for CI and Local Testing.

The [Integrate BrowserStack Automate with Harness](https://www.browserstack.com/docs/automate/selenium/harness) guide from BrowserStack covers the following topics:
1. Set up a pipeline in Harness
2. Integrate existing test cases
3. Integrate test cases for locally hosted websites

When running BrowserStack tests on [Kubernetes infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md), set the appropriate [resource limits](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/resource-limits.md) required by your steps.

Here is an example of a BrowserStack Automate step in a Harness pipeline, where the access key has been added to the project as a [text secret](../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) named `browserstack_access_key`.

```bash
       - step:
         type: Run
         name: BrowserStack Automate
         identifier: browserstack_automate
         spec:
          shell: Sh
          command: |
           wget "https://www.browserstack.com/browserstack-local/BrowserStackLocal-linux-x64.zip"
           unzip BrowserStackLocal-linux-x64.zip
           ./BrowserStackLocal --key $BROWSERSTACK_ACCESS_KEY --daemon start
           <your-test-command>
           ./BrowserStackLocal --key $BROWSERSTACK_ACCESS_KEY --daemon stop
          envVariables:
           BROWSERSTACK_USERNAME: browserstack_username
           BROWSERSTACK_ACCESS_KEY: <+secrets.getValue("browserstack_access_key")>
```