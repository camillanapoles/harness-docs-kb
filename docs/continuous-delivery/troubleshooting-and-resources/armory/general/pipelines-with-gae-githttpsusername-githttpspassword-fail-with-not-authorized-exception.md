---
title: "pipelines-with-gae-githttpsusername-githttpspassword-fail-with-not-authorized-exception"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pipelines-with-gae-githttpsusername-githttpspassword-fail-with-not-authorized-exception.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Pipelines with GAE `gitHttpsUsername`/`gitHttpsPassword` are seen to fail with a `Not authorized` exception.

### CauseDirect link to heading(cause)

This is owing to GitHub starting to enforce 2FA and that doesn't work for automated environments. The problem with the library failing on using a password is a known issue, related to 2FA: [https://github.com/eclipse/dirigible/issues/194](https://github.com/eclipse-dirigible/dirigible/issues/194)

| [Previous Pipelines being triggered with Stale Artifacts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pipelines-being-triggered-with-stale-artifacts.md) | [Next Pod details do not show for some pods](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pod-details-do-not-show-for-some-pods.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.