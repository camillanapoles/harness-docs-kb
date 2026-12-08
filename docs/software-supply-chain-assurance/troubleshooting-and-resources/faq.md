---
title: "faq"
path: /software-supply-chain-assurance/troubleshooting-and-resources/faq.md
depth: 2
in_degree: 1
out_degree: 2
images_b64: 0
---
### General questionsDirect link to heading(general-questions)

#### 1. In which Harness stages can I use SCS steps?Direct link to heading(id-1-in-which-harness-stages-can-i-use-scs-steps)
- You can use SCS steps in the Harness CI, CD, and Security stages.

#### 2. Can you use Harness SCS through GitHub Actions?Direct link to heading(id-2-can-we-use-harness-scs-via-github-actions)
- Yes. [Harness GitHub Actions](https://github.com/harness/github-actions) integrate Harness SCS capabilities into GitHub workflows. You can use this GitHub Action for supply chain security tasks with specific sub-actions.

#### 3. After we sign or attest the artifacts, do the existing .sig or .att files get overridden?Direct link to heading(id-3-after-we-sign-or-attest-the-artifacts-do-the-existing-sig-or-att-files-get-overridden)
- After you attest an artifact, the `.att` file is not overwritten; each new attestation is appended to the existing file.
- After you sign an artifact, the `.sig` file is not overwritten; each new signature is appended to the existing file, but only if Attach Signature to Artifact Registry is enabled.

#### 4. What is the difference between attestation and signing?Direct link to heading(id-4-what-is-the-difference-between-attestation-and-signing)
- Attestation provides cryptographic proof of an artifact’s origin based on how and where it was created. It captures metadata about the build environment and verifies the artifact’s integrity before it is signed. Attestation serves as a trusted statement regarding the artifact’s provenance and the conditions under which it was produced.
- Signing involves applying a cryptographic signature to the artifact to ensure that the artifact has not been altered or tampered with after it was created.

#### 5. What does Cosign do behind the scenes during the time of attestation and signing?Direct link to heading(id-5-what-does-cosign-do-behind-the-scenes-during-the-time-of-attestation-and-signing)
- Behind the scenes, Cosign computes a digest \(fingerprint\) of the artifact, creates a digital signature or attestation using a private key, and then stores that signature/attestation as an OCI artifact in the registry. It also records the event in Rekor transparency log, ensuring the artifact’s authenticity, integrity, and provenance can later be verified.

#### 6. How do the SLSA/SBOM verification steps identify the appropriate attestation file from the artifact registry?Direct link to heading(id-6-how-does-the-slsasbom-verification-steps-identify-the-appropriate-attestation-file-from-the-art)
- The SLSA/SBOM verification step uses the artifact’s digest as a key to automatically locate and pull the corresponding `.att` file from the artifact registry.

#### 7. Which Cosign key types do you support?Direct link to heading(id-7-what-are-the-cosign-key-types-do-you-support)
- Harness SCS supports Cosign key type `ecdsa-p256`.

#### 8. How do you enable Rekor logs in the Artifact Signing step?Direct link to heading(id-8-how-to-enable-the-rekor-logs-in-the-artifact-signing-step)
- Rekor logs are disabled by default. To enable them, navigate to **Project Settings**, select **Default Settings**, then disable Airgap mode in Supply Chain Security.

### SMPDirect link to heading(smp)

#### 1. Does Harness SCS support SMP?Direct link to heading(id-1-does-harness-scs-support-smp)
- Yes. Harness SCS supports SMP. Go to to review the features supported on SMP.

#### 2. How do I verify that all required SCS microservices are running on SMP?Direct link to heading(id-2-how-do-i-verify-that-all-required-scs-microservices-are-running-on-smp)
- Once you run this command, `kubectl get pods -n <your-namespace>`. You should see both the `ssca-manager` and `ssca-ui` pods running.

#### 3. Where are my uploaded SBOMs and artifact signing signatures stored?Direct link to heading(id-3-where-are-my-uploaded-sboms-and-artifact-signing-signatures-stored)
- First, you need to setup the minio:
- Then exec into minio pod `kubectl exec -it <minio-pod-name> -n <namespace> -- /bin/sh`
- Then type `ls /data`, will show all the buckets created inside minio. `sbom-store` should be one of them. if not then create it with these command
- `mc --help` this is to validate if `mc client` is present in pod.
- If `mc client` is not present you can install it with `mc alias set myminio http://localhost MINIO_ACCESS_KEY MINIO_SECRET_KEY`
- Once mc is installed, create the bucket using the command `mb myminio/sbom-store`

#### 4. Do I need additional configuration when using Amazon S3 or another S3-compatible object store instead of MinIO?Direct link to heading(id-4-do-i-need-additional-configuration-when-using-amazon-s3-or-another-s3-compatible-object-store-i)

Yes. By default, the SBOM attestation workflow uploads artifacts to MinIO. For SMP deployments that use Amazon S3 or another S3-compatible storage service instead of MinIO, you must configure S3 connectivity and credentials for both the **component-service** and **ssca-manager** services.

The following example shows how to configure both services when using Amazon S3 or another S3-compatible object store instead of MinIO:

If the **ssca-manager** service is not configured with valid S3 credentials, the SBOM attestation step may fail with `HTTP 500` errors when attempting to upload attestation artifacts.

#### 5. Installed SMP via Harness Helm charts, how do I add other modules?Direct link to heading(id-5-installed-smp-via-harness-helm-charts-how-do-i-add-other-modules)
- The Harness Helm chart installs only the core platform components. To add other modules \(like SCS, STO, etc.\), you need to edit the `override.yaml` file and enable them explicitly.

| [Previous Component Summary](../../software-supply-chain-assurance/use-scs/dashboards-and-reports/component-summary.md) | [Next How to Guides](../../software-supply-chain-assurance/troubleshooting-and-resources/how-to-guides.md) |

Last updated 1 month ago

Was this helpful?
```
ssca:
 component-service:
  componentService:
   bucketName: "your-bucket-name"
  config:
   S3_ENDPOINT: "https://your-s3-endpoint.com"
   S3_REGION: "us-west-2"
  secrets:
   kubernetesSecrets:
    - secretName: "your-s3-secret"
     keys:
      S3_ACCESS_KEY_ID: "accessKey"
      S3_ACCESS_SECRET_KEY: "secretKey"

 ssca-manager:
  ssca:
   bucketName: "your-bucket-name"
  config:
   S3_ENDPOINT: "https://your-s3-endpoint.com"
   S3_REGION: "us-west-2"
  secrets:
   kubernetesSecrets:
    - secretName: "your-s3-secret"
     keys:
      S3_ACCESS_KEY_ID: "accessKey"
      S3_ACCESS_SECRET_KEY: "secretKey"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.