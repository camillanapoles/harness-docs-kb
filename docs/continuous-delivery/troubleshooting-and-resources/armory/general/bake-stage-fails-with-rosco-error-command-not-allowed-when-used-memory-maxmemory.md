---
title: "bake-stage-fails-with-rosco-error-command-not-allowed-when-used-memory-maxmemory"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/bake-stage-fails-with-rosco-error-command-not-allowed-when-used-memory-maxmemory.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Pipeline exhibits error that the bake stage is failing. The AWS console shows a message stating that there was a `User initiated shutdown`. Rosco logs shows the following, for example:

```
2021-05-26 13:03:04.321 ERROR 1 --- [RxIoScheduler-2] ......rosco.executor.BakePoller : Update Polling Error:
redis.clients.jedis.exceptions.JedisDataException: ERR Error running script (call to ......): @...._script:12: @..._script: 12: -..command not allowed when used memory > 'maxmemory'.
    at redis.clients.jedis.Protocol.processError(Protocol.java:132) ~[jedis-3.1.0.jar:na]
    at redis.clients.jedis.Protocol.process(Protocol.java:166) ~[jedis-3.1.0.jar:na]
```
### CauseDirect link to heading(cause)

This issue is seen when Redis is out of memory by being out of disk space. As Redis is a caching database, it utilizes disk space as memory and can run out of space as a result.

| [Previous Bake or Deployment Stage timeouts caused by external factors](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/bake-or-deployment-stage-timeouts-caused-by-external-factors.md) | [Next Best Practices around Monitoring and Logging the Spinnaker Environment](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/best-practices-around-monitoring-and-logging-the-spinnaker-environment.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.