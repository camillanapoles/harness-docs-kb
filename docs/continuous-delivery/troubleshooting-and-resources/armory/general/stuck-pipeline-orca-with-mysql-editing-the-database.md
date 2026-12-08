---
title: "stuck-pipeline-orca-with-mysql-editing-the-database"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/stuck-pipeline-orca-with-mysql-editing-the-database.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After going through and attempting other [resolutions for stuck pipelines](https://kb.armory.io/s/article/Cancel-a-stuck-pipeline), the pipeline may still remain and still continue to exist. Therefore, it is then necessary to take a look at the SQL backend and touch the database to remove the stuck execution

### CauseDirect link to heading(cause)

The execution is in such a state that executions from outside of Orca \(e.g. the Swagger UI fix\) cannot resolve the state of the pipeline. As a result, direct intervention on the MySQL Database backend for Orca is necessary.

| [Previous Streaming Spinnaker Events to External Resources with Echo Event Filtering Plugin \(PagerDuty\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/streaming-spinnaker-events-to-external-resources-with-echo-event-filtering-plugin-pagerduty.md) | [Next Suggestions and Recommendations for configuring and optimizing Armory Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/suggestions-and-recommendations-for-configuring-and-optimizing-armory-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.