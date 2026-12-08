---
title: "clouddriver-logs-show-slow-sql-warnings"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-logs-show-slow-sql-warnings.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Clouddriver logs SQL calls as Slow SQL. An example of such logs can be found below.

```perl
2021-09-16 12:18:14.692 WARN 1 --- [gentScheduler-0] c.n.s.k.s.telemetry.JooqSlowQueryLogger : Slow SQL (1800ms):
insert into cats_agent_locks (
 agent_name,
 owner_id,
 lock_acquired,
 lock_expiry
)
values (
 'some-agent-running/KubernetesUnregisteredCustomResourceCachingAgent[1/1]',
 'spin-clouddriver-123453678:1@spin-clouddriver-123453678',
 12345678,
 12345678
)
```
### CauseDirect link to heading(cause)

The exact cause of this issue is unclear as we are continuing research on this topic however, we have concluded that this seems to be an issue with the SQL agent scheduler.

| [Previous Clouddriver is not caching subnets or server groups](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-is-not-caching-subnets-or-server-groups.md) | [Next Clouddriver shows "Connection is not available, request timed out after 10000ms."](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-shows-connection-is-not-available-request-timed-out-after-10000ms.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.