---
title: "auto-detect-1"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/step-palette/target/auto-detect-1.md
depth: 9
in_degree: 1
out_degree: 0
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Auto-detection is not available for ingestion scans.

How does a step detect the target and variant?

The target type determines how a step detects these values:
- Code repositories
 - To detect the target, STO runs `git config --get remote.origin.url`.
 - To detect the variant, STO runs `git rev-parse --abbrev-ref HEAD`. The default assumption is that the `HEAD` branch is the one you want to scan.
- Container images
 - The target and variant are based on the container image name and tag specified in the step or runtime input.
- Application instances
 - The target is based on the domain specified in the step or runtime input, for example `https://qa.jpgr.org/login/us`.
 - The variant is the timestamp when the instance got scanned.

Last updated 1 month ago

Was this helpful?