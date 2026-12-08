---
title: "subscription"
path: /sast-and-sca/cli/reference/subscription.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
## UsageDirect link to heading(usage)

To run: `sl subscription [ngsast | ocular]`

### Example usageDirect link to heading(example-usage)

Run `sl subscription ngsast` to obtain information about your Qwiet AI by Harness subscription or run `sl subscription ocular` to get information about your Ocular subscription:

```perl
$ sl subscription ngsast

Your current Qwiet AI by Harness subscription entitlements for organization 09b...a67 are:
 Valid from: 2019-01-01
 Valid until: 2021-12-31
 Subscription type: NGSAST Enterprise
 Max apps allowed = no limit, Current usage = 305 (demo apps do not count to overall limit)
 Max users allowed = no limit, Current usage = 1

If you want to modify your subscription,
Please work with your Qwiet contact or write to support@shiftleft.io.
```
| [Previous sl scm-secrets](../../../sast-and-sca/cli/reference/scm-secrets.md) | [Next sl update](../../../sast-and-sca/cli/reference/update.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The `subscription` command is used to return information about your Qwiet subscriptions, including:
- The type of subscription
- The period when your subscription is valid
- Maximum number of apps and current number of apps uploaded
- Maximum number of users and current number of users
- Submission limitations and the current number of submissions