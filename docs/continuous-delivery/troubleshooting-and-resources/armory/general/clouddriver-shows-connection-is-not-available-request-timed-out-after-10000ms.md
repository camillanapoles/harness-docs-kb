---
title: "clouddriver-shows-connection-is-not-available-request-timed-out-after-10000ms"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-shows-connection-is-not-available-request-timed-out-after-10000ms.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An error stating that `Connection is not available, request timed out after 10000ms` is observed in an environment with `MySQL` used for CloudDriver, along with `HA-mode` enabled. Clouddriver logs show the following error:

```
2021-10-03 13:34:54.553 ERROR 1 --- [gPodsObserver-0] c.n.s.c.s.c.SqlCachingPodsObserver    : Failed to manage replicas heartbeat
org.springframework.dao.TransientDataAccessResourceException: jOOQ; SQL [select * from caching_replicas where pod_id = ...?]; default - Connection is not available, request timed out after 10000ms.; nested exception is java.sql.SQLTransientConnectionException: default - Connection is not available, request timed out after 10000ms.
	at org.jooq_3.13.2.MYSQL.debug(Unknown Source) ~[na:na]
```
### CauseDirect link to heading(cause)

The issue pertains to Clouddriver being unable to establish connections with MySQL, with HA Mode enabled due to the amount of connections being attempted.

| [Previous Clouddriver Logs Show Slow SQL Warnings](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-logs-show-slow-sql-warnings.md) | [Next Clouddriver unable to download artifacts from private github instance due to SSL errors](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-unable-to-download-artifacts-from-private-github-instance-due-to-ssl-errors.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.