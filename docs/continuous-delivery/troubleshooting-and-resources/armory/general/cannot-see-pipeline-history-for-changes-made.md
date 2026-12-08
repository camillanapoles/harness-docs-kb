---
title: "cannot-see-pipeline-history-for-changes-made"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/cannot-see-pipeline-history-for-changes-made.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Users can’t see pipeline history for changes made to the pipeline. After making changes to the pipeline in Spinnaker, from the **Pipeline Actions** menu users should be able to select **View Revision History**, but it says **No version history found**.The correct behavior should show as following:

### CauseDirect link to heading(cause)

Spinnaker leverages underlying object versioning capabilities in S3/GCS. Check if the object versioning has been enabled for the underlying bucket.

| [Previous Cannot overwrite images in a Knowledge Articles \(Update them or Adding an Image with Same Name\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/cannot-overwrite-images-in-a-knowledge-articles-update-them-or-adding-an-image-with-same-name.md) | [Next Capacity Provider Concepts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/capacity-provider-concepts.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.