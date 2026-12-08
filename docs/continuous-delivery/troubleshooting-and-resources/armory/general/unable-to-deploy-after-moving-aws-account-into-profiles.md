---
title: "unable-to-deploy-after-moving-aws-account-into-profiles"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-deploy-after-moving-aws-account-into-profiles.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When trying to deploy after making changes to your AWS Account definitions in Halyard, Spinnaker users may run into this error: `Exception ( Create Server Group ) credentials not found (name: default, names: [aws_account_name])`

### CauseDirect link to heading(cause)

If the AWS accounts from Halyard are moved into *Profiles* or changed from using Halyard Config to using Spring Profiles for account configuration, there is a property that also has to be set in the Orca profile \(`orca-profile.yml`\). The Orca default Bake profile entry will also need to be added.

| [Previous Unable to configure permissions on a Spinnaker application with a PostgreSQL database](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-configure-permissions-on-a-spinnaker-application-with-a-postgresql-database.md) | [Next Unable to deploy Spinnaker after changing Operator and Halyard versions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-deploy-spinnaker-after-changing-operator-and-halyard-versions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.