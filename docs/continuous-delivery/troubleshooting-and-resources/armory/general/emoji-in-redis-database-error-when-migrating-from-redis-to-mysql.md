---
title: "emoji-in-redis-database-error-when-migrating-from-redis-to-mysql"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/emoji-in-redis-database-error-when-migrating-from-redis-to-mysql.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Error returned when migrating from REDIS to MySQL: org.springframework.jdbc.UncategorizedSQLException: jOOQ; uncategorized SQLException for SQL \[insert into pipeline\_stages \(id, legacy\_id, execution\_id, status, updated\_at, body\) values \(?, ?, ?, ?, ?, ?\) on duplicate key update status = ?, updated\_at = ?, body = ? -- agentClass: PipelineMigrationAgent\]; SQL state \[HY000\]; error code \[1366\]; Incorrect string value: '\\x\\x\\x\\x...'

As an example, the incorrect string value will be an emoji icon, e.g. `\xF0\x9F\x94\x90mT...` which is a lock emoji

### CauseDirect link to heading(cause)

Spinnaker doesn't parse the information properly, because it wasn't declared what kind of encoding it should process the data with

| [Previous Editing application permissions yields an error "Cannot read property 'label' of undefined"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/editing-application-permissions-yields-an-error-cannot-read-property-label-of-undefined.md) | [Next Enable Armory Agent for Kubernetes to only discover objects that are discovered by Spinnaker \(or\) Ar](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/enable-armory-agent-for-kubernetes-spinnaker-or-armory-discovery.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.