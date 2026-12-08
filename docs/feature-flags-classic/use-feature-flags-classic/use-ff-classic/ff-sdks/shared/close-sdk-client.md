---
title: "close-sdk-client"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/shared/close-sdk-client.md
depth: 5
in_degree: 1
out_degree: 0
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In most applications, you won't need to close the SDK client.

However, you should close the SDK client if:
- Your application is about to terminate. Closing the client ensures that all associated resources are released.
- You have determined that you do not need to evaluate flags again in your application lifecycle.

**IMPORTANT**

The SDK does not evaluate flags after the client is closed.

Last updated 2 months ago

Was this helpful?