---
title: "github"
path: /ai-test-automation/integrations/integrations/github.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
### GitHub ActionsDirect link to heading(github-actions)

Repo: [https://github.com/relicx-ai/relicx-githubaction](https://github.com/relicx-ai/relicx-githubaction)

```perl
  uses: relicx-ai/relicx-githubaction@v1.2
  with:
   username: ${{ secrets.USERNAME }}
   password: ${{ secrets.PASSWORD }}
   app_id: <app_id>
   command: run_test_suite
   test_suite_id: <test_suite_id>
   environment_id: <env_id>
   wait: false
```
To generate the Github Actions code navigate to **Settings** -> **Integrations** -> **CI/CD**

| [Previous Harness Pipeline](../../../ai-test-automation/integrations/integrations/harness-cd.md) | [Next Execute from the Command Line](../../../ai-test-automation/integrations/integrations/command-line.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can integrate Harness AI Test Automation with your CI/CD pipeline using GitHub Actions or CLI.