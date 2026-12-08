---
title: "redis-to-sql-migration-cant-see-old-history"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/redis-to-sql-migration-cant-see-old-history.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After Migration from Redis to AWS Elasticache SQ, users cannot see the old execution history. When going to the Spinnaker UI, the pipelines that have the old history. Get the `pipeline ID` by clicking on configure and copying the last part of the URL after `/configure/`. This will be referred to as `${PIPELINE-ID}` in the rest of the article. The Redis in production needs to have execution keys, and users will need this execution key to proceed.

### CauseDirect link to heading(cause)

None

| [Previous Quiet the Echo Service](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/quiet-the-echo-service.md) | [Next Reduce kubeconfig Size](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/reduce-kubeconfig-size.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.