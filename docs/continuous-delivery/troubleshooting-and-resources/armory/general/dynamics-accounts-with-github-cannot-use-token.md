---
title: "dynamics-accounts-with-github-cannot-use-token"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dynamics-accounts-with-github-cannot-use-token.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Dynamic Accounts can be set to use [GitHub.com](https://github.com/) to store credentials, but this requires usage of having account information stored as clear text. It cannot be stored as encrypted information, and cannot use GitHub's token system either.

### CauseDirect link to heading(cause)

Dynamic Accounts use Spring Cloud Config to manage account access. Spring Cloud Config for any configuration does not support S3 encryption for secrets, since the secret decryption happens on a different stage. It also cannot access GitHub via Tokens. So for GitHub configurations, credentials to access the GitHub Account can only be stored as clear text.

| [Previous Docker binding to matching repositories breaking pipelines](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/docker-binding-to-matching-repositories-breaking-pipelines.md) | [Next Echo Sends Duplicate Triggers](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/echo-sends-duplicate-triggers.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.