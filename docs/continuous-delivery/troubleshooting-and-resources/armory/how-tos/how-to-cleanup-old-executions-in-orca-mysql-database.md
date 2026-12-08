---
title: "how-to-cleanup-old-executions-in-orca-mysql-database"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-cleanup-old-executions-in-orca-mysql-database.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Some customers may have reasons for clearing old pipeline and task execution data out of Spinnaker, such as compliance requirements. This explains how to run a few queries to remove old pipeline and task execution data.Important Tables:
- orchestration\_stages: Task Stage Executions \(ref back to orchestrations\)\* orchestrations: Tasks \(in Tasks tab\)\(e.g. Save Pipeline Task\)\* pipeline\_stages: Stage Executions \(ref back to pipelines\)\* pipelines: Pipeline Executions

### PrerequisitesDirect link to heading(prerequisites)

MySQL client access to the Orca database

### InstructionsDirect link to heading(instructions)

#### To Remove Pipeline Executions:Direct link to heading(to-remove-pipeline-executions)

Create temporary tables with the IDs of rows to remove: `CREATE TEMPORARY TABLE old_pipelines SELECT id FROM pipelines WHERE (updated_at / 1000)`

Remove rows:

```
DELETE FROM pipeline_stages WHERE id IN (SELECT id FROM old_pipeline_stages);
DELETE FROM pipelines WHERE id IN (SELECT id FROM old_pipelines);​
Cleanup the temporary tables:
DROP TABLE old_pipeline_stages;
DROP TABLE old_pipelines;​
```
#### To Remove Orchestration Executions \(Tasks Tab\):Direct link to heading(to-remove-orchestration-executions-tasks-tab)

Create temporary tables with the IDs of rows to remove: `CREATE TEMPORARY TABLE old_orchestrations SELECT id FROM orchestrations WHERE (updated_at / 1000)`

| [Previous How to Change Spinnaker's Login Session Timeout](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-change-spinnakers-login-session-timeout.md) | [Next How to cleanup Rosco bakes older than specific days from Redis](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-cleanup-rosco-bakes-older-than-specific-days-from-redis.md) |

Last updated 1 month ago

Was this helpful?
```
DELETE FROM orchestration_stages WHERE id IN (SELECT id FROM old_orchestration_stages);
DELETE FROM orchestrations WHERE id IN (SELECT id FROM old_orchestrations);​
Cleanup the temporary tables:
DROP TABLE old_orchestration_stages;
DROP TABLE old_orchestrations;​
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.