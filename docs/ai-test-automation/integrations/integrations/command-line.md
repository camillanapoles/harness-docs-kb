---
title: "command-line"
path: /ai-test-automation/integrations/integrations/command-line.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
### Python CLIDirect link to heading(python-cli)

### SetupDirect link to heading(setup)

Ensure the following pre-requisites are met before using the python cli
- python3
- Access to [*https://app.relicx.ai*](https://app.relicx.ai/)
- Alternatively you may have to install `urllib` package if you come across this error *ModuleNotFoundError: No module named 'urllib3'*

```
pip install urllib3
```
Install the Relicx package

```
wget https://s3.us-west-1.amazonaws.com/apiclient.relicx.ai/prod/relicx.tar.gz
pip install relicx.tar.gz
```
Once the setup is complete, execute the test suite with the following commands. You can also generate the command from the product by navigating to **Settings** -> **Integrations** -> **CI/CD**

```bash
export relicx_username= <credentials>
export relicx_password= <credentials>
python -m relicx.cli --app_id <app_id> run_test_suite --environment_id <env_id> --test_suite_id <test_suite_id> --wait true
```
Set wait to true to make the run blocking and false otherwise. A blocking run will make your CD wait until the test suite execution has finished.

| [Previous GitHub Actions](../../../ai-test-automation/integrations/integrations/github.md) | [Next Jira Integration](../../../ai-test-automation/integrations/integrations/jira.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.