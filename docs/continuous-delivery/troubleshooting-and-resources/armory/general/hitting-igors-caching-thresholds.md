---
title: "hitting-igors-caching-thresholds"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/hitting-igors-caching-thresholds.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Completing a Jenkins job doesn’t trigger a pipeline execution. Pushing to a docker repository doesn’t trigger a pipeline execution In your Igor logs, you see something like: `Number of items (999999) to cache exceeds upper threshold (1000) in monitor=DockerMonitor partition=dockerhub`

Or: `Number of items (999999) to cache exceeds upper threshold (1000) in monitor=JenkinsMonitor partition=jenkins`

### CauseDirect link to heading(cause)

Potential causes could be:
- A new Jenkins master has been added\* A new docker registry has been added\* Igor has been down for a while\* Redis has been wiped

| [Previous Hitting annotation hard limit when deploying a Configmap/Secret \(Too long\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/hitting-annotation-hard-limit-when-deploying-a-configmap-secret-too-long.md) | [Next HTTP/HTTPS Redirects with Authentication](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/http-https-redirects-with-authentication.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.