---
title: "orca-stuck-in-crashloopbackoff-db-mysql"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/orca-stuck-in-crashloopbackoff-db-mysql.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

The orca pod is stuck in `crashloopbackoff` with an error connecting to mySQL. Example error: `liquibase.exception.DatabaseException: com.mysql.cj.jdbc.exceptions.CommunicationsException: Communications link failure` Restarting the pod is not resolving this issue.

### CauseDirect link to heading(cause)

Orca pods were most likely misconfigured. To dig deeper, we can look into orca pod logs.Since this is related to mySQL, we can check `orca-mysql` pod logs. From the pod logs, we can see it is a connectivity issue due to the `communication link failure` error listed above. We can now look into the spinnaker services to see if all pods have connectivity.Run the command: `kubectl get svc -n spinnaker` *example output:*

We saw that the `orca-mysql` service was using `NodePort`. To further examine, we described the orca-mysql service. To do this, you can run the following command: `kubectl describe svc orca-mysql -n spinnaker` *example output:*

We found the following error under the **events** section: ``*v1.Service spinnaker/orca-mysql failed syncing: Service "orca-mysql" is invalid: spec.ports[0].nodePort: Forbidden: may not be used when `type` is 'ClusterIP'``

| [Previous Orca Operations and Fine Tuning Orca Performance](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/orca-operations-and-fine-tuning-orca-performance.md) | [Next Orca with SQL high memory usage / Tables information dive](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/orca-with-sql-high-memory-usage-tables-information-dive.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.