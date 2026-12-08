---
title: "bake-cloudfoundry-manifest-stage-fails-without-an-error-message"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/bake-cloudfoundry-manifest-stage-fails-without-an-error-message.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When a pipeline fails in the Bake CloudFoundry manifest stage, there are no errors displayed in Deck. In an example scenario, where Clouddriver is unable to download the artifact from Bitbucket, the Rosco logs show the following:

Clouddriver logs show the following, for example:

```
2021-04-22 14:24:00.966 WARN 1 — [0.0-7002-exec-6] c.n.s.k.w.e.GenericExceptionHandlers   : Handled error in generic exception handler
com.netflix.spinnaker.clouddriver.artifacts.exceptions.FailedDownloadException: Unable to download the contents of artifact Artifact(type=......t/file, customKind=false, name=manifests/uat/vars.qa.3z.yml, version=null, location=null, reference=https://bitbucketdc-cluster07.jpmchase.net/projects...../c360-income-businessrule-service/raw/manifests/uat/v.......yml?at=refs/heads/feature/spinnaker, metadata={}, artifactAccount=bitbucket, provenance=null, uuid=null): Received 404 status code from .......
at com.netflix.spinnaker.clouddriver.artifacts.config.SimpleHttpArtifactCredentials.download(SimpleHttpArtifactCredentials.java:51)
```
The user has to obtain error information from the Rosco and Clouddriver logs, as the UI does not state the error message:

### CauseDirect link to heading(cause)

The error pertaining to the Bake CloudFoundry Manifest Stage Failing is not seen in the Deck UI.

| [Previous AWS RDS Certificate Update](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/aws-rds-certificate-update.md) | [Next Bake or Deployment Stage timeouts caused by external factors](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/bake-or-deployment-stage-timeouts-caused-by-external-factors.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.