---
title: "aws-rds-certificate-update"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/aws-rds-certificate-update.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Amazon announced that they are replacing their [SSL/TLS certificates for a variety of data services](https://aws.amazon.com/blogs/aws/urgent-important-rotate-your-amazon-rds-aurora-and-documentdb-certificates/). This issue only impacts you if you have SSL/TLS enabled for Spinnaker’s connections to Aurora. Spinnaker services that can use Aurora are CloudDriver, Orca, and Front50. The update might require restarting your Aurora instance, which causes your Spinnaker deployment to be temporarily unavailable.During the downtime, any services that use Aurora will display errors. This is expected until the database is available again. Aurora picks up the new certificate after a restart. You can update your certificates during planned downtime or immediately.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

During Pre-Planned Set Maintenance Window \(set within your RDS\) Run the following command via CLI:

```bash
aws rds modify-db-instance --db-instance-identifier database-1 \
--ca-certificate-identifier rds-ca-2019
During the next maintenance window, the update occurs. 
Manually Triggering Update Immediately (SSL)
```
#### You can update the certificates immediately, which will result in downtime. Recommendation is to plan for an outage as a part of your maintenance.Direct link to heading(you-can-update-the-certificates-immediately-which-will-result-in-downtime-recommendation-is-to-plan)

Run the following command:

```bash
aws rds modify-db-instance --db-instance-identifier database-1 \
--ca-certificate-identifier rds-ca-2019 --apply-immediately
```
Manually Triggering Update Immediately \(No SSL\) If you do not use SSL, you can update your certificates without restarting the database. Run the following command:

```bash
aws rds modify-db-instance --db-instance-identifier database-1 \

--ca-certificate-identifier rds-ca-2019 --no-certificate-rotation-restart
```
| [Previous AWS Lambda Plugin stage does not populate the existing Functions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/aws-lambda-plugin-stage-does-not-populate-the-existing-functions.md) | [Next Bake CloudFoundry Manifest Stage Fails without an error message](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/bake-cloudfoundry-manifest-stage-fails-without-an-error-message.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.