---
title: "how-to-override-spinnakers-default-signer-encryption-algorithm-for-s3"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-override-spinnakers-default-signer-encryption-algorithm-for-s3.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

If you aren't using the default S3 signer encryption algorithm, Front50 and Clouddriver may not be able to connect to the S3 provider. As of Armory 2.26, it's possible to specify the signer algorithm used with S3 in Front50 and Clouddriver's custom profile. You need to make this change if you're seeing errors that look like this: `An error occurred (InvalidDigest) when calling the PutObject operation: StorageFabric: UNSIGNED-PAYLOAD PUT is not allowed` Related PR: [spinnaker/clouddriver\#5307](https://github.com/spinnaker/clouddriver/pull/5307)

### PrerequisitesDirect link to heading(prerequisites)

Armory Spinnaker v2.26\+

### InstructionsDirect link to heading(instructions)

To override the default S3 signer algorithm in Spinnaker, we need to make adjustments to custom profiles for Front50 and Clouddriver: Add the following to `front50-local.yml` and `clouddriver-local.yml` replacing `S3SignerType` with the signer type that the service should use to connect to S3:

```
 s3:
  enabled: true
  accounts:
  - name: s3
   signerOverride: S3SignerType​
```
More information can be found in the AWS docs:
- [Signing and authenticating REST requests in S3](https://docs.aws.amazon.com/AmazonS3/latest/API/)\* [getSignerOverride\(\) in the AWS SDK](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/ClientConfiguration.md#getSignerOverride--)

| [Previous How to Modify Custom Readiness, Liveness and Startup Probes \(HTTP, TCP socket, Exec\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-modify-custom-readiness-liveness-and-startup-probes.md) | [Next How to parse Terraform Plan Status Code for your Spinnaker Pipeline Logic](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-parse-terraform-plan-status-code-for-your-spinnaker-pipeline-logic.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.