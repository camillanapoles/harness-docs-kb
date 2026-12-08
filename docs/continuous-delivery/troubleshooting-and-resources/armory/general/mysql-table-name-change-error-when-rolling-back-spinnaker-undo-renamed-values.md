---
title: "mysql-table-name-change-error-when-rolling-back-spinnaker-undo-renamed-values"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/mysql-table-name-change-error-when-rolling-back-spinnaker-undo-renamed-values.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Rolling back Spinnaker versions causes pods to continually have errors in the logs, including the following first example for Front50 \(example is rolling back from 2.19.x to 2.18.x

```
2020-06-22 21:52:27.001 INFO 1 --- [      main] .s.f.m.p.DefaultPluginArtifactRepository : Warming Cache
2020-06-22 21:52:27.723 ERROR 1 --- [      main] .s.f.m.p.DefaultPluginArtifactRepository : Unable to warm cache: {}

org.springframework.jdbc.BadSqlGrammarException: jOOQ; bad SQL grammar [select max(last_modified_at) as `last_modified_at` from plugin_artifacts]; nested exception is java.sql.SQLSyntaxErrorException: Table 'front50_kinnon.plugin_artifacts' doesn't exist
	at org.jooq_3.12.3.MYSQL.debug(Unknown Source) ~[na:na]
	at org.springframework.jdbc.support.SQLExceptionSubclassTranslator.doTranslate(SQLExceptionSubclassTranslator.java:93) ~[spring-jdbc-5.1.14.RELEASE.jar:5.1.14.RELEASE]
```
### CauseDirect link to heading(cause)

When upgrading, the values change, and when reverting, the values do not change back to the old values, thus errors will occur accessing the database.Example from 2.18.x to 2.19.x, `plugin_artifacts` table does get renamed to `plugin_info` and does not revert back when downgrading.

| [Previous MySQL communication failure when using TLS1.1](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/mysql-communication-failure-when-using-tls1-1.md) | [Next Network latency between Clouddriver and Agent causing Timeout issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/network-latency-between-clouddriver-and-agent-causing-timeout-issues.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.