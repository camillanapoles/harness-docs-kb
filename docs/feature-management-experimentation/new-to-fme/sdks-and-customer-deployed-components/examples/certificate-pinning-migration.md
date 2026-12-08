---
title: "certificate-pinning-migration"
path: /feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/certificate-pinning-migration.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
## Streaming fallback behaviorDirect link to heading(streaming-fallback-behavior)

If the SDK cannot establish a streaming connection during migration or certificate rotation, the SDK automatically falls back to . No additional configuration is required for fallback behavior.

## Next stepsDirect link to heading(next-steps)
- Go to [Validate your SDK setup](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/validate-sdk-setup.md) to confirm that your SDK is configured correctly.
- Go to [Troubleshooting](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/troubleshooting.md) to resolve common SDK connection issues.

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Applications using strict certificate pinning may reject newly deployed streaming infrastructure endpoints unless the updated certificate hashes are trusted.

This only applies if:
- is enabled
- Certificate pinning is configured for `streaming.split.io`

Harness recommends validating certificate pinning behavior in staging environments before production rollout and ensuring all mobile application releases containing updated pins are fully deployed before removing older pins.

Add the following SHA-256 hashes for `streaming.split.io` to your certificate pinning configuration:

```
sha256/uSrlkr2jGS90xWYIve6B5AXAjLGM007lAwC+z1u/oQg=
sha256/yxDRqYvQxLYRrI1aLLCiDqU0F3UvNpi1lhL3hs/gUTw=
sha256/s1JscMD9xgtY/27NPHzO4zyr6OFXxhr362lmdgcWREY=
sha256/rMvxo1yIbyYMwHuas7KtVlwY5UvDs5P44mYfcaa1XUk=
sha256/3K7Fs56s8ttWmmzCMddXr11LwV2dRp0Opb2VvZr/mhs=
```
Keep your existing streaming certificate pins configured during the migration period. Removing legacy pins too early may interrupt streaming connectivity.

Configure certificate pinning with `CertificatePinningConfiguration`:

```
CertificatePinningConfiguration certPinningConfig = CertificatePinningConfiguration.builder()
  .addPin(...)
  .addPin(...)
  .addPin("streaming.split.io", "sha256/uSrlkr2jGS90xWYIve6B5AXAjLGM007lAwC+z1u/oQg=")
  .addPin("streaming.split.io", "sha256/yxDRqYvQxLYRrI1aLLCiDqU0F3UvNpi1lhL3hs/gUTw=")
  .addPin("streaming.split.io", "sha256/s1JscMD9xgtY/27NPHzO4zyr6OFXxhr362lmdgcWREY=")
  .addPin("streaming.split.io", "sha256/rMvxo1yIbyYMwHuas7KtVlwY5UvDs5P44mYfcaa1XUk=")
  .addPin("streaming.split.io", "sha256/3K7Fs56s8ttWmmzCMddXr11LwV2dRp0Opb2VvZr/mhs=")
  .build();

SplitClientConfig config = SplitClientConfig.builder()
  .certificatePinningConfiguration(certPinningConfig)
  .build();
```
Configure certificate pinning with `CertificatePinningConfig`:

```javascript
let config = SplitClientConfig()

let certBuilder = CertificatePinningConfig.builder()
  .addPin(...)
  .addPin(...)
  .addPin(host: "streaming.split.io", hashKey: "sha256/uSrlkr2jGS90xWYIve6B5AXAjLGM007lAwC+z1u/oQg=")
  .addPin(host: "streaming.split.io", hashKey: "sha256/yxDRqYvQxLYRrI1aLLCiDqU0F3UvNpi1lhL3hs/gUTw=")
  .addPin(host: "streaming.split.io", hashKey: "sha256/s1JscMD9xgtY/27NPHzO4zyr6OFXxhr362lmdgcWREY=")
  .addPin(host: "streaming.split.io", hashKey: "sha256/rMvxo1yIbyYMwHuas7KtVlwY5UvDs5P44mYfcaa1XUk=")
  .addPin(host: "streaming.split.io", hashKey: "sha256/3K7Fs56s8ttWmmzCMddXr11LwV2dRp0Opb2VvZr/mhs=")

config.certificatePinningConfig = try? certBuilder.build()
```