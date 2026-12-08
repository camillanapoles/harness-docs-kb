---
title: "jenkins-ci-driver-can-start-but-spinnaker-fails-to-monitor-the-jenkins-job-tomcat-server"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/jenkins-ci-driver-can-start-but-spinnaker-fails-to-monitor-the-jenkins-job-tomcat-server.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When a Jenkins CI provider is set up, it is possible to add a master with a Jenkins service account/API token. The pipeline is kicked off from a Jenkins job and is able to execute.However, it fails almost immediately with an `HTTP 400 error bad request` upon trying to monitor the status of the job it ran.The error starts around the line: `Error running MonitorJenkinsJobTask for pipeline[**]` The Jenkins environment would be hosted in a Tomcat server. In this test and example, the environment is:
- Java 8u144\* Tomcat 8.5.23\* Jenkins 2.176.4

### CauseDirect link to heading(cause)

Tomcat ends up blocking the characters within a Jenkins' URL. For example, when Jenkins' API URL includes the pipe single character `|` or in the "exclude" portion of a query string `{}`.When either the URL or query string includes those characters, Tomcat would throw a 500 response; not including it gave the aforementioned log message with a 400 response.

| [Previous Jason McIntosh's handy information about Setting Up Monitoring](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/jason-mcintoshs-handy-information-about-setting-up-monitoring.md) | [Next Jenkins Timeout Issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/jenkins-timeout-issues.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.