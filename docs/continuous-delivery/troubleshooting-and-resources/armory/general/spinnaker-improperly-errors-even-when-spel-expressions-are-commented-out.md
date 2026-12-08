---
title: "spinnaker-improperly-errors-even-when-spel-expressions-are-commented-out"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-improperly-errors-even-when-spel-expressions-are-commented-out.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Some users may find Spinnaker attempting to evaluate `${}`-wrapped expressions not meant for Spinnaker to evaluate as SpEL. An example may be artifacts that has some comments in it, unfortunately some of the comments are containing valid SpEL expressions.

### CauseDirect link to heading(cause)

Orca's evaluation of the entire pipeline context for SpEL expressions occurs outside the control of individual stages. Due to this, the expressions won't skip over all of the SpEL expressions even if commented out.

| [Previous Spinnaker Fails to Deploy to Google AppEngine Flex Due to Name Being Too Long](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-fails-to-deploy-to-google-appengine-flex-due-to-name-being-too-long.md) | [Next Spinnaker in an Istio Mesh](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-in-an-istio-mesh.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.