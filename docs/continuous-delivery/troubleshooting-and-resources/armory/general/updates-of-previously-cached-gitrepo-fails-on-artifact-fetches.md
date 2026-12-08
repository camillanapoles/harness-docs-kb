---
title: "updates-of-previously-cached-gitrepo-fails-on-artifact-fetches"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/updates-of-previously-cached-gitrepo-fails-on-artifact-fetches.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Git binary is used for the git clone operations in Spinnaker.If you have caching turned on in Spinnaker, Git will reject updates to a previously cloned repo with the following error message: \`error.message:\[sh, -c, git pull\] failed. Error: hint: You have divergent branches and need to specify how to reconcile them. hint: You can do so by running one of the following commands sometime before hint: your next pull: hint: hint: git config pull.rebase false \# merge hint: git config pull.rebase true \# rebase hint: git config pull.ff only \# fast-forward only hint: hint: You can replace "git config" with "git config --global" to set a default hint: preference for all repositories. You can also pass --rebase, --no-rebase, hint: or --ff-only on the command line to override the configured default per hint: invocation. fatal: Need to specify how to reconcile divergent branches. Note that the Git Repo Caching option requires a change to the configuration to be enabled and is not on by default.

### CauseDirect link to heading(cause)

As indicated in the error message, once caching is turned on, it is a requirement for divergent branches to have pre-defined specifications for reconciling them.

| [Previous Unlock the DATABASECHANGELOGLOCK Table](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unlock-the-databasechangeloglock-table.md) | [Next Updating Spinnaker Stops Dinghy From Updating Existing Pipelines](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/updating-spinnaker-stops-dinghy-from-updating-existing-pipelines.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.