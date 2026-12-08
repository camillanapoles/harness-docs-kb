---
title: "terraform"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/terraform.md
depth: 4
in_degree: 5
out_degree: 3
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your Terraform projects and modulesDirect link to heading(analyzing-your-terraform-projects-and-modules)

To analyze your Terraform projects and modules, run:

```bash
sl analyze --app <name> --terraform [<path>]
```
Parameter

Description

`--app <name>`

The name of the project/module to be analyzed \(maximum length: 100 characters\)

`--terraform`

The flag identifying the application is a Terraform project

`<path>`

The path to the project/module to be analyzed

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

## Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

For example, the following skips the `test1.tf` file inside the `tests` directory:

```bash
sl analyze --app <name> --terraform . -- --skip-path tests/test1.tf
```
`--skip-path <path>`

Path \(file or directory\) to skip, using regular expression logic, relative to the current working directory. Word boundaries are not implicit; i.e., specifying "dir1" will skip any directory or subdirectory named "dir1". Can be specified multiple times

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

| [Previous Swift \(Beta\)](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/swift.md) | [Next Multilanguage](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/multilanguage.md) |

Last updated 2 months ago

Was this helpful?
```
sl analyze --tag branch=`git symbolic-ref --short HEAD`
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your Terraform projects and modules using Qwiet AI by Harness.