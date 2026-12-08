---
title: "unlock-the-databasechangeloglock-table"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unlock-the-databasechangeloglock-table.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

There may be instances where the Spinnaker pods may be crashing and there are errors in the log showing something similar to:

```
Error executing SQL UPDATE orca.DATABASECHANGELOGLOCK SET `LOCKED` = 1, LOCKEDBY = 'spin-orca-6755dcb97b-psszz (10.42.5.22)', LOCKGRANTED = '2020-10-16 15:34:11.084' WHERE ID = 1 AND `LOCKED` = 0: Lock wait timeout exceeded; try restarting transaction
```
Or

```
2020-04-22 15:47:14.200 INFO 1 --- [      main] liquibase.executor.jvm.JdbcExecutor   : SELECT `LOCKED` FROM clouddriver.DATABASECHANGELOGLOCK WHERE ID=1
```
The lock can be caused because Liquibase reads from the [DATABASECHANGELOG table](https://docs.liquibase.com/secure/user-guide-5-1/what-is-the-databasechangelog-table) to determine which changeset*s* need to run, If Liquibase does not exit cleanly, the lock row may be left as locked. The solution is to clear out the current lock.

### PrerequisitesDirect link to heading(prerequisites)

Run the following command to confirm what the status of the table is in:

If the LOCKED field is set to 1, then the table is currently locked as Liquibase is running against this database. You can also see what pod has caused the issue, but often, the pod has already been replaced.An example of the output would be:

```
+----+--------+---------------------+-------------------------------------------------+
| ID | LOCKED | LOCKGRANTED     | LOCKEDBY                    |
+----+--------+---------------------+-------------------------------------------------+
| 1 |    | 2020-04-18 12:34:08 | spin-clouddriver-7xx7x09x97-x9xc2 (10.10.0.20) |
+----+--------+---------------------+-------------------------------------------------+
```
### InstructionsDirect link to heading(instructions)
- Connect to the SQL serverRun the command:

***Make take some time for the table to unlock*** This can take a few minutes.

**Note:** Also the command `liquibase releaseLocks` will run `UPDATE DATABASECHANGELOGLOCK SET LOCKED=0`

You can then run the select command again to confirm.

| [Previous Uninstalling Armory Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/uninstalling-armory-spinnaker.md) | [Next Updates of Previously Cached gitrepo Fails on Artifact Fetches](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/updates-of-previously-cached-gitrepo-fails-on-artifact-fetches.md) |

Last updated 4 days ago

Was this helpful?
```
UPDATE DATABASECHANGELOGLOCK SET LOCKED=0, LOCKGRANTED=null, LOCKEDBY=null;​
```
```
select * from DATABASECHANGELOGLOCK;
​````
Which should provide the following table:

```
+----+--------+-------------+----------+
| ID | LOCKED | LOCKGRANTED | LOCKEDBY |
+----+--------+-------------+----------+
| 1 |    | NULL    | NULL   |
+----+--------+-------------+----------+​
```
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.