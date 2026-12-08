---
title: "rosco-will-crash-causing-a-failed-pipeline-erratically"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/rosco-will-crash-causing-a-failed-pipeline-erratically.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization may run into what appears to be an intermittent and erratic failure of `Rosco` causing a failed pipeline. This will typically happen after several weeks or months of usage. This will happen intermittently and without any seeming major cause.

### CauseDirect link to heading(cause)

Rosco will give error logs stating failed metrics and metric batches. This error will not provide specific details, and the errors will be intermittent with no clear cause or trail. The above can be a red herring. This issue can result from a lack of resources - typically running out of memory for Bake AMIs. Depending on the size of the application it may or may not trigger this error.

| [Previous Rosco cannot set environment variables in Packer bakes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/rosco-cannot-set-environment-variables-in-packer-bakes.md) | [Next Run a Generic Shell Script with Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/run-a-generic-shell-script-with-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.