---
title: "bitbucket-scripts"
path: /internal-developer-portal/use-idp/software-catalog/tutorials/migrate-catalog-scripts/bitbucket-scripts.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
### Populate your catalog from BitbucketDirect link to heading(populate-your-catalog-from-bitbucket)

Consider the following before you populate your catalog from Bitbucket:
- Similar to GitHub, Bitbucket Catalog Discovery plugin registers one location per repository. This might not be a good idea when there are many \(3000\+ in this case\) as any error in fetching one `catalog-yaml` would mark the whole location as failed and create trouble with the entity sync.
- To solve this we would recommend you to use the following scripts which would register separate locations for all the matching `catalog-info.yaml` files and hence would be synchronized separately.

#### Before you beginDirect link to heading(before-you-begin)

Make sure you have the following in place:
- Harness API Key -
- Bitbucket Username and Password - Follow these [docs](https://community.atlassian.com/t5/Bitbucket-questions/HOW-TO-FIND-MY-BIT-BUCKET-USERNAME/qaq-p/1081960) to find your username
- A Repository to store all the IDP Config YAML
- [Python 3](https://www.python.org/downloads/) installed on your machine where you are trying to execute the code along with [requests](https://pypi.org/project/requests/) library.

#### Download the scriptDirect link to heading(download-the-script)

To download the script, complete the following steps:
- A pregenerated/created repo \(let us call it chosen\_repo\) is to be cloned. After opening it on your code editor and from chosen\_repo, below commands can be run to first download and then generate and register `catalog-info.yaml` files of all the repos in your org. The `catalog-info.yaml` files will be in - `chosen_repo/services/{repos}/catalog-info.yaml` where repos will be all the repo in your org.
- Command to Download the [Script](https://github.com/harness-community/idp-samples/blob/main/catalog-scripts/idp-catalog-wizard-bitbucket.py)
- [**Script Source**](https://github.com/harness-community/idp-samples/blob/main/catalog-scripts/idp-catalog-wizard-bitbucket.py)

```bash
curl -o idp-catalog-wizard-bitbucket.py https://raw.githubusercontent.com/harness-community/idp-samples/main/catalog-scripts/idp-catalog-wizard-bitbucket.py
```
#### Execution optionsDirect link to heading(execution-options)

The script supports the following execution options:
- Case 1.a: Run command using `--create-yamls` args, then you will have to manually push the files `- "services/" .....` after which you can run command using `--register-yamls` args to register all the YAML. Scope of this command is your **whole workspace**.
- Case 1.b: Add all args as given for case "1.a" example below with `--project_key` which will keep your **scope to project** instead of workspace.
- Case 2.a: Run command using `--run-all` args, all actions will be performed - create, push and register in one go.
- Case 2.b: Add all args as given for case "2.a" example below with `--project_key` which will keep your **scope to project** instead of workspace.

**Example:**

**Create YAML files for repositories in the organization "example-org" with the provided token \(all given args in command below are required\)**

Bitbucket `username` is not same as your email address, rather follow these [docs](https://community.atlassian.com/t5/Bitbucket-questions/HOW-TO-FIND-MY-BIT-BUCKET-USERNAME/qaq-p/1081960), to find your username.
- `workspace`: Bitbucket workspace name
- `username` : [Bitbucket Username](https://community.atlassian.com/t5/Bitbucket-questions/HOW-TO-FIND-MY-BIT-BUCKET-USERNAME/qaq-p/1081960)
- `password` : [Bitbucket app password](https://support.atlassian.com/bitbucket-cloud/docs/app-passwords/)
- `project_key` : \(OPTIONAL\) Bitbucket project key
- `repo-pattern` : \(OPTIONAL\) Your repo pattern

#### Registered locations(https://github.com/harness-community/idp-samples/blob/main/catalog-scripts/idp-catalog-wizard-bitbucket-monorepo.py) - for monoreposDirect link to heading(registered-locationshttpsgithubcomharness-communityidp-samplesblobmaincatalog-scriptsidp-catalog-wiz)

#### Registered locations(https://github.com/harness-community/idp-samples/blob/main/catalog-scripts/idp-catalog-wizard-bitbucket.py)Direct link to heading(registered-locationshttpsgithubcomharness-communityidp-samplesblobmaincatalog-scriptsidp-catalog-wiz-1)

**Register YAML files using X-API-Key and account name \(all given args in command below are required\)**
- `workspace` : Bitbucket workspace name
- `x_api_key` : Refer to generate one.
- `account` : This is your Harness Account ID. You can get it from the URL e.g. - `https://app.harness.io/ng/account/{Your account ID}/module/idp/overview`

**Perform all actions: create YAML files, push changes, and register YAML files \(all given args in command below are required\)**
- Discover `catalog-info.yaml` matching the regex filter and register under the catalog provided in `apiurl`. This would separate locations for all the matching catalog-info.yaml files and hence would be synchronized separately.

### TroubleshootingDirect link to heading(troubleshooting)

Try the following fixes:
- Ensure you are using the correct credentials with the appropriate scope when running the scripts.
- For Bitbucket, make sure you are using the correct username \(not email address\) and app password.

| [Previous Import from GitHub](../../../../../internal-developer-portal/use-idp/software-catalog/tutorials/migrate-catalog-scripts/catalog-scripts.md) | [Next Import from Kubernetes](../../../../../internal-developer-portal/use-idp/software-catalog/tutorials/migrate-catalog-scripts/kubernetes-scripts.md) |

Last updated 1 month ago

Was this helpful?
```bash
python3 idp-catalog-wizard-bitbucket.py --create-yamls --workspace example_workspace --username bitbucket_username --password bitbucket --project_key bitbucket_project_key
```
```bash
python3 idp-catalog-wizard-bitbucket.py --register-yamls --workspace bitbucket_workspace --x_api_key your_x_api_key --account harness_account
```
```bash
python3 idp-catalog-wizard-bitbucket.py --run-all --workspace example-workspace --password app_password --x_api_key your_x_api_key --account your_account --project_key (optional) project-key

Refer Create YAML and Register YAML for the arg details
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.