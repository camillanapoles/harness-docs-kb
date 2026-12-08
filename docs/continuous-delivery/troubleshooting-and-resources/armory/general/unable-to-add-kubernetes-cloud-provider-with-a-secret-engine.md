---
title: "unable-to-add-kubernetes-cloud-provider-with-a-secret-engine"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-add-kubernetes-cloud-provider-with-a-secret-engine.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When adding a Cloud Provider Account using a secret, the SpinnakerServices validator will throw an error stating that there isn't sufficient permissions to access the cluster: `The kubeconfig does not have explicit permissions to the target cluster's resources`. for: "STDIN": admission webhook "webhook-spinnakerservices-v1alpha2.spinnaker.armory.io" denied the request: SpinnakerService validation failed: Validator for account 'spinnaker' detected an error: error listing namespaces in account "spinnaker": Get https://$CLUSTER\_URL\_HERE/api/v1/namespaces: exec: exit status 255

### CauseDirect link to heading(cause)

The kubeconfig does not have explicit permissions to the target cluster's resources, and this will need to be defined.

| [Previous Unable to add ECS cluster to Spinnaker \(not authorized\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-add-ecs-cluster-to-spinnaker-not-authorized.md) | [Next Unable to configure permissions on a Spinnaker application with a PostgreSQL database](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-configure-permissions-on-a-spinnaker-application-with-a-postgresql-database.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.