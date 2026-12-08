---
title: "400-errors-from-jenkins-even-though-jobs-can-be-seen-in-spinnaker"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/400-errors-from-jenkins-even-though-jobs-can-be-seen-in-spinnaker.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Organizations can run into a common issue where trying to trigger Jenkins with a pipeline leads to a 400 error. This breaks the pipeline and potential deployment. Permissions can be confirmed as the JOB can be viewed in Spinnaker and the connection between the two seems to be working. The issue arises when trying to run pipelines, as logs will show Example error \#1

```php
ERROR 1 --- [0.0-8088-exec-3] c.n.s.k.w.e.GenericExceptionHandlers : Internal Server Errorunexpected end of stream on
http://$ORGANIZATIONURL.com:8080/...
at retrofit.RetrofitError.networkError
```
```php
Example Error #2
[TaskScheduler-1] c.n.s.igor.jenkins.client.JenkinsClient : ---- ERROR https://$ORGANIZATIONURL.com:8080/jenkins/api/xml?.....
[TaskScheduler-1] c.n.s.igor.jenkins.client.JenkinsClient : java.net.SocketTimeoutException: connect timed out
at java.base/java.net.PlainSocketImpl.socketConnect(Native Method)
```
### CauseDirect link to heading(cause)

This is similar to another Jenkins issue where there are invalid characters being reported by Jenkins with more context as to why. Universally, these are the remote side rejecting the request. Since Jenkins URLs are very consistent, a 400 response is typically returned by something outside of Armory’s control, which will sometimes require manual fixes

In this case, Armory adds extra parameters to the URLs to acquire “cause” information on pipelines that is not available in open source. As a result, there are more characters than in OSS that are required to be allowed by Jenkins, as well as Tomcat. Both of these applications have tightened security measures which need to be openlisted for Armory.

| [Previous 2.32.1 upgrade path](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/2-32-1-upgrade-path.md) | [Next 403 and Permission Errors when Enabling New Services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/403-and-permission-errors-when-enabling-new-services.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.