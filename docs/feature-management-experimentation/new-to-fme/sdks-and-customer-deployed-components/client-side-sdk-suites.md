---
title: "client-side-sdk-suites"
path: /feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/client-side-sdk-suites.md
depth: 3
in_degree: 4
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Which client-side SDK suite to use for your platform
- How to update certificate pinning for streaming-enabled suites

## Certificate pinningDirect link to heading(certificate-pinning)

If your application uses certificate pinning with streaming-enabled Harness FME SDK suites, you may need to update your certificate pinning configuration to support streaming infrastructure migrations and future SDK capabilities. Applications using strict certificate pinning may reject updated streaming infrastructure endpoints unless the required certificate hashes are trusted.

This only applies if:
- is enabled
- Certificate pinning is configured for `streaming.split.io`

Harness recommends validating certificate pinning behavior in staging environments before production rollout and ensuring all application releases containing updated pins are fully deployed before removing older pins.

Go to the [Certificate Pinning Migration Guide](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/certificate-pinning-migration.md) for required certificate hashes and configuration examples.

## Get startedDirect link to heading(get-started)

Choose a suite to enable feature flagging and experimentation in your frontend application.


**Android Suite**


**Browser Suite**


**iOS Suite**

| [Previous JavaScript Thin SDK](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/client-side-sdks/client-side-thin-sdks/javascript-thin-sdk.md) | [Next Android Suite](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/client-side-sdk-suites/android-suite.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness FME provides client-side SDK suites which bundle core Harness FME functionality with additional utilities, integrations, and framework-specific enhancements.

They provide a faster path to production by packaging pre-built configurations, dependency integrations, and performance optimizations for your chosen tech stack.