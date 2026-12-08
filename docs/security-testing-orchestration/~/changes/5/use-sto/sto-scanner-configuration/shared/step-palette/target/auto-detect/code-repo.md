---
title: "code-repo"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/step-palette/target/auto-detect/code-repo.md
depth: 10
in_degree: 1
out_degree: 0
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When **Auto** is enabled for code repositories, the step detects these values using `git`:
- To detect the target, the step runs `git config --get remote.origin.url`.
- To detect the variant, the step runs `git rev-parse --abbrev-ref HEAD`. The default assumption is that the `HEAD` branch is the one you want to scan.

Last updated 1 month ago

Was this helpful?