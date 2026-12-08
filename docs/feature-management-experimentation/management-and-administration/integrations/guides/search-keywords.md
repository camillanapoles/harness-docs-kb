---
title: "search-keywords"
path: /feature-management-experimentation/management-and-administration/integrations/guides/search-keywords.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

The following environments:
- Python 2.7.15
- requests 2.20.1

## Prepare the Python scriptDirect link to heading(prepare-the-python-script)

Complete the following steps to prepare the Python script:
1. Open `Constants.py` and update the following:
- `REPO` with the GitHub repository in \[owner\]/\[repo\] format.
- `TOKEN` with your GitHub personal access token \(required to use the GitHub Search API and access private repos\).
- `KEYWORD` with the term you would like to search for, such as getTreatment or a wrapper method used by your team.
- Optionally, update the log file name \(`LOG_FILE`\) and output path for CSV results \(`CSV_PATH`\).

## Run the Python scriptDirect link to heading(run-the-python-script)

```
python Main.py
```
A CSV file will be generated with the name format `[CSV file name]_[Keyword].csv`. Each row contains the file path, line number, and matching code line.

Go to the [GitHub REST API documentation](https://docs.github.com/en/rest/search?apiVersion=2022-11-28) for more information on the GitHub Search API.

| [Previous Troubleshooting Google Analytics](../../../../feature-management-experimentation/management-and-administration/integrations/guides/troubleshooting-ga-via-gtm.md) | [Next Consuming Split Impressions Webhooks with a Django App Server](../../../../feature-management-experimentation/management-and-administration/integrations/guides/consume-impressions.md) |

Last updated 25 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the following Python script to search for a keyword in a repository and export the matching lines to a CSV file using the GitHub API. This can be used to locate all references to FME SDK method calls like `getTreatment` across a codebase.