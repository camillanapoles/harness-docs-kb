---
title: "order-by-semantic-version"
path: /artifact-registry/use-artifact-registry/lifecycle-rules/order-by-semantic-version.md
depth: 3
in_degree: 0
out_degree: 4
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Artifact Registry access:** Project Admin or Artifact Registry Administrator role. Go to to configure roles.
- **A supported package type:** Select **All Package Types**, or select a package type other than Docker, Helm, and Hugging Face. Go to to review how each selection behaves.
- **A cleanup rule:** Go to [Create a cleanup rule](../../../artifact-registry/use-artifact-registry/lifecycle-rules/create-cleanup-rule.md) to create the rule. Under **Pattern filters**, select **Select only semantic versions**. Under **Cleanup criteria**, select at least one criterion.
* * *

## How the filter changes each cleanup criterionDirect link to heading(how-the-filter-changes-each-cleanup-criterion)

Leave **Select only semantic versions** cleared to evaluate every version. Select it to evaluate semantic versions only. The filter changes all three cleanup criteria, not only **Keep last N versions**.

Cleanup criterion

Filter cleared

Filter selected

**Keep last N versions**

Keeps the N most recently uploaded versions.

Keeps the N highest semantic versions, even when those versions were uploaded earlier. Skipped versions do not count toward N.

**Delete artifacts older than X days**

Deletes any version created more than X days ago.

Deletes only semantic versions created more than X days ago.

**Delete if not downloaded in last X days**

Deletes any version with no downloads in the last X days.

Deletes only semantic versions with no downloads in the last X days.

When you select more than one criterion, every condition must be true for a version to be deleted. With the filter selected, Harness checks those conditions against semantic versions only. A version that is not a semantic version is never deleted by the rule, whichever criteria you select.
* * *

## ExamplesDirect link to heading(examples)

Each example selects **Select only semantic versions**. The outcome lists what the rule deletes, keeps, and skips.

### All Package Types and Keep last N versionsDirect link to heading(all-package-types-and-keep-last-n-versions)

Select **All Package Types**, select **Select only semantic versions**, and set **Keep last N versions** to `2`.
- A Maven registry holds `2.0.0`, `1.9.0`, `1.5.0`, and `1.0.0.Final`. The version `2.0.0` was uploaded before the other two.
- A Docker registry is also in scope.

The rule keeps `2.0.0` and `1.9.0`, the two highest semantic versions. It deletes `1.5.0`. It skips `1.0.0.Final` because it is not a semantic version. It skips every Docker version, and none of them counts toward N.

### All Package Types and Delete artifacts older than X daysDirect link to heading(all-package-types-and-delete-artifacts-older-than-x-days)

Select **All Package Types**, select **Select only semantic versions**, and set **Delete artifacts older than X days** to `30`.
- A Generic registry holds `1.0.0` \(uploaded 45 days ago\), `1.1.0` \(uploaded 10 days ago\), and `nightly` \(uploaded 60 days ago\).
- A Docker registry holds versions uploaded 60 days ago.

The rule deletes `1.0.0` because it is a semantic version older than 30 days. It keeps `1.1.0` because it is newer than 30 days. It skips `nightly` because it is not a semantic version. It skips the Docker versions, even though they are older than 30 days.

### Python and Delete if not downloaded in last X daysDirect link to heading(python-and-delete-if-not-downloaded-in-last-x-days)

Select a Python registry, select **Select only semantic versions**, and set **Delete if not downloaded in last X days** to `60`.
- `1.4.0` was last downloaded 90 days ago.
- `1.4.0.post1` was last downloaded 90 days ago.
- `2.0.0` was downloaded last week.

The rule deletes `1.4.0`. It keeps `2.0.0` because it was downloaded recently. It skips `1.4.0.post1` because a PEP 440 suffix is not a semantic version.

### Keep last N versions and Delete artifacts older than X daysDirect link to heading(keep-last-n-versions-and-delete-artifacts-older-than-x-days)

Select an npm registry, select **Select only semantic versions**, set **Keep last N versions** to `3`, and set **Delete artifacts older than X days** to `90`.
- `4.0.0` was uploaded 10 days ago.
- `3.0.0` was uploaded 200 days ago.
- `2.0.0` was uploaded 300 days ago.
- `1.0.0` was uploaded 400 days ago.
- `0.9.0` was uploaded 20 days ago, after a bulk copy.

The rule keeps `4.0.0`, `3.0.0`, and `2.0.0` because they are the three highest versions, even though two are older than 90 days. It deletes `1.0.0` because it is outside the three highest and older than 90 days. It keeps `0.9.0` because it is outside the three highest but newer than 90 days. Both conditions must be true for a deletion.

### Docker and Delete artifacts older than X daysDirect link to heading(docker-and-delete-artifacts-older-than-x-days)

Select a Docker registry as the package type. **Select only semantic versions** does not appear, so the rule evaluates every version. **Delete artifacts older than X days** applies to all Docker versions older than the threshold, and **Keep last N versions** keeps the N most recently uploaded versions.
* * *

## How ranking worksDirect link to heading(how-ranking-works)

Harness compares major, then minor, then patch, from highest to lowest. A stable version ranks above a prerelease of the same version. A higher major version ranks above a lower major version, including when the higher version is a prerelease. Build metadata after `+` is ignored.

Version

Rank

`3.0.0-beta.1`

1

`2.0.0`

2

`2.0.0-beta.1`

3

`1.5.0`

4

`1.0.0`

5

`1.0.0-rc.1`

6

**Keep last 2 versions** with **Select only semantic versions** selected keeps `3.0.0-beta.1` and `2.0.0`.

Upload order can keep a different pair. If `2.0.0` was uploaded before `1.9.9` and `1.5.0`, **Keep last 2 versions** by upload date keeps `1.9.9` and `1.5.0` and deletes `2.0.0`. With **Select only semantic versions** selected, the same rule keeps `2.0.0` and `1.9.9`.

**A PRERELEASE CAN OUTRANK AN OLDER STABLE RELEASE**

`3.0.0-beta.1` is kept ahead of `2.0.0` because major version 3 is higher. To limit the rule to stable versions, add a version pattern that matches only those versions, such as `^[0-9]+.[0-9]+.[0-9]+$`. A pattern filter includes matching versions. It does not exclude versions on its own.

### Versions that are skippedDirect link to heading(versions-that-are-skipped)

A version that is not a semantic version is skipped. No cleanup criterion is applied to it, Harness does not delete it, and it does not count toward N.

These values are not semantic versions:
- A word or tag such as `latest` or `stable`
- A digest or commit
- A Python version with a PEP 440 suffix, such as `1.2.3.post1`
- A Debian epoch, such as `1:2.3`
- A Maven qualifier, such as `1.0.0.Final`
- A four-part version, such as the NuGet version `1.0.0.31`

Numeric prerelease identifiers are compared as text. `1.0.0-10` can rank below `1.0.0-2`. Use upload order when that ordering does not match the versions you need to keep.

The rule criteria show whether the run used semantic version order. Run a dry run and review each version marked **WOULD BE DELETED** before the first scheduled execution. Go to to open a dry run.
* * *

## Package typesDirect link to heading(package-types)

Every package type supports **Select only semantic versions** except Docker, Helm, and Hugging Face. Helm HTTP is supported. A version in the excluded registries cannot be created as a semantic version, so the filter does not apply to them.

For the supported package types, one rule applies. A version is a semantic version when it is `1.2.3`, `v1.2.3`, or a partial version such as `1.0` \(read as `1.0.0`\). A prerelease suffix such as `-rc.1` is allowed. For example, `1.0.0` is a semantic version in a Maven or Python registry.

What happens depends on the package type you select for the rule:
- **A supported package type:** The filter is available. Every criterion you select applies to semantic versions only.
- **Docker, Helm, or Hugging Face:** **Select only semantic versions** does not appear. Every criterion you select applies to all versions, and **Keep last N versions** keeps the N most recently uploaded versions.
- **Helm HTTP:** **Select only semantic versions** is available, and the rule behaves as it does for other supported package types.
- **All Package Types:** The filter is available. When you select it, versions in Docker, Helm, and Hugging Face registries are skipped, and Harness does not delete them. Every other package type is evaluated with semantic versions only.

To clean up Docker, Helm, and Hugging Face registries, select that package type and use the cleanup criteria without the filter, or protect tags with a retention rule.
* * *

## Next stepsDirect link to heading(next-steps)
- [Create a cleanup rule](../../../artifact-registry/use-artifact-registry/lifecycle-rules/create-cleanup-rule.md): Select **Select only semantic versions** under **Pattern filters**, then add one or more cleanup criteria.
- [Create a retention rule](../../../artifact-registry/use-artifact-registry/lifecycle-rules/create-retention-rule.md): Protect a tag or version pattern from every cleanup rule.
- [Lifecycle rules](../../../artifact-registry/use-artifact-registry/lifecycle-rules.md): Review evaluation order, dry runs, and execution history.

| [Previous Create a Retention Rule](../../../artifact-registry/use-artifact-registry/lifecycle-rules/create-retention-rule.md) | [Next Dependency Firewall](../../../artifact-registry/use-artifact-registry/dependency-firewall.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Select only semantic versions** limits a cleanup rule to versions that follow semantic versioning. When you select it, every cleanup criterion you choose applies only to semantic versions. Versions that are not semantic versions are skipped, and no criterion is applied to them. With **Keep last N versions**, the rule also keeps the N highest semantic versions of each package instead of the N most recently uploaded versions.

Use the filter when a migration or a bulk copy gives a newer release an older upload date, or when a registry mixes release versions with other values that a cleanup rule must never delete. A retention rule does not order versions. Go to [Create a retention rule](../../../artifact-registry/use-artifact-registry/lifecycle-rules/create-retention-rule.md) to protect a tag or version with a pattern.