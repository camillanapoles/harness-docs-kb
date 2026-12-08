---
title: "spinnaker-only-supports-unique-account-names-across-both-aws-and-ecs"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-only-supports-unique-account-names-across-both-aws-and-ecs.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When the same account name is provided in AWS and ECS, some issues can arise such as incorrect credentials being used by the Lambda plugin, as it cannot distinguish between accounts defined with the same name in both resources in the manifest. As an example, in Operator, if `example-account` is defined in both AWS and ECS as below, it will cause issues when being referred to in Lambda stages spec: spinnakerConfig: config: providers: aws: enabled: true accounts: - name: example-account providerVersion: V1 accountId: '1234567890' regions: - name: us-east-2 assumeRole: role/some-assumeRole lifecycleHooks: \[\] primaryAccount: example-account ecs: enabled: true accounts: - name: example-account awsAccount: example-account primaryAccount: example-account

### CauseDirect link to heading(cause)

Conflict in reference from other services about which account and access credentials should be used.

| [Previous Spinnaker not removing the old Auto Scaling Group after a new deployment](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-not-removing-the-old-auto-scaling-group-after-a-new-deployment.md) | [Next Spinnaker pipelines not displaying in Infrastructure tab](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-pipelines-not-displaying-in-infrastructure-tab.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.