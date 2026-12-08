---
title: "sdk-version-policy"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/sdk-version-policy.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
### What is Semantic Versioning?Direct link to heading(what-is-semantic-versioning)

Semantic Versioning is a mechanism to uniquely label each version of the released software product by an identifier. According to the semantic version policy, the identifier should have the following three components:
- `Major` version number
- `Minor` version number
- `Patch` version number

These components are separated by periods, for example, **X.Y.Z**, where:
- **X** is the Major Version
- **Y** is the Minor Version
- **Z** is the Patch Version

When a new version is released, one of the major, minor, or patch components is incremented. Differentiating between new versions is based on the kinds of changes introduced in the new version.

#### When versions are incrementedDirect link to heading(when-versions-are-incremented)
- **Major version:** incremented when the version contains breaking changes.
- **Minor version:** incremented when the version contains new functionality that is backward compatible.
- **Patch version:** incremented when the version contains bug fixes that are backward compatible.

For more information, see [Semantic Versioning 2.0.0](http://semver.org/).

| [Previous CDN support](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/cdn-support.md) | [Next Client SDK Guides](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/client-sdks.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness Feature Flags versioning policy is based on the semantic versioning standard \(also referred to as [SemVer](https://semver.org/)\). This topic describes the versioning policy for SDKs.