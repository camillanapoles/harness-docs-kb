---
title: "unable-to-configure-permissions-on-a-spinnaker-application-with-a-postgresql-database"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-configure-permissions-on-a-spinnaker-application-with-a-postgresql-database.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

With authentication and authorization enabled, when a user selects a role for a new or existing Spinnaker application, and presses the `Create` or `Update` button - an error similar to the following comes up on the form: `jOOQ; bad SQL grammar [insert into applications (id, body, created_at, last_modified_at, last_modified_by, is_deleted) values (?, ?, ?, ?, ?, ?) on duplicate key update body =?, last_modified_at = ?, last_modified_by = ?, is_deleted = ? --executionId: user: ; nested exception is org.postgresql/util.PSQLException: ERROR: syntax error at or near "duplicate" Position 132` This prevents the user from configuring application permissions.

### CauseDirect link to heading(cause)

Database `dialect` settings for either or all of the following services may not have been configured: Front50, Orca and Clouddriver. If not explicitly set, Spinnaker defaults to ***MySQL dialect*** syntax.

| [Previous Unable to Add Kubernetes Cloud Provider with a Secret Engine](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-add-kubernetes-cloud-provider-with-a-secret-engine.md) | [Next Unable to Deploy After Moving AWS Account into Profiles](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-deploy-after-moving-aws-account-into-profiles.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.