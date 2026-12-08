---
title: "customize-harness-ui"
path: /harness-ai/use-harness-platform/customize-harness-ui.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### PrerequisitesDirect link to heading(prerequisites)

You must be an account administrator or have `Edit` permission for the **Branding** resource.

### Customization optionsDirect link to heading(customization-options)

You can customize the favicon and logo by following the guidelines listed below.

#### FaviconDirect link to heading(favicon)

A favicon is an icon for a website that shows in your browser tabs, bookmarks, and shortcuts. The default favicon is the Harness logo.

Customize the appearance of the favicon by replacing it with your own favicon. You can use any image that is less than 50 KB in size, and the recommended dimensions are 32 × 32 px.

Currently, custom favicons are not supported on the pipeline execution page. During pipeline execution, the favicon automatically switches to the Harness default to indicate status: green for success, red for failure, and blue for running, as shown in the image below. When you navigate away from the page, it reverts to your custom favicon.



#### LogoDirect link to heading(logo)

Logos appear in multiple places throughout Harness. This feature allows you to customize the sidebar and sign-in page logos specifically. Upload your own logos to replace the default Harness branding in these locations. All logos must be under 300 KB in file size.

**Customize sidebar logo**
- Small Logo \(Sidebar Collapsed - Dark Background\): When the sidebar is collapsed, a small logo appears at the top-left corner against a dark background. The recommended dimensions are 50 × 50 px.

- Large Logo \(Sidebar Expanded - Dark Background\): When the sidebar is expanded, a large logo appears at the top-left corner. The recommended dimensions are 225 × 50 px.


**Customize sign-in page**

**IMPORTANT NOTE**

Customizations on the sign-in page \(including favicon and logo\) are only supported for accounts with a .
- Large Logo \(Sign-in Page - Light Background\): This logo appears at the top of the sign-in form. The recommended dimensions are 225 × 50 px.


### Steps to customize branding in Harness UIDirect link to heading(steps-to-customize-branding-in-harness-ui)
1. Navigate to **Account Settings** -> **General** -> **Branding**.
2. Customize your favicon and logo files:
  - **Favicon**: Click **Upload** to add a favicon \(recommended: 32 × 32 px, under 50 KB, PNG format\). This will appear in browser tabs, bookmarks, and shortcuts. Use **Delete** to reset to default.
  - **Logo**: Click **Upload** to add logos for the sidebar \(Small: 50 × 50 px, Large: 225 × 50 px, under 300 KB, PNG format\). Use **Delete** to reset to default.
3. Enable the **Apply branding changes to the sign-in page** checkbox to update the logo on your sign-in and registration pages. This option is only available for accounts that have a vanity URL.
4. Click **Save Changes** to apply your settings.

After saving changes to the logo or favicon, updates are applied immediately. However, due to browser caching, they may not appear right away. Perform a hard refresh \(Ctrl \+ Shift \+ R on Windows/Linux or Cmd \+ Shift \+ R on macOS\) to view the latest version.

| [Previous Platform Resource Limits](../../harness-ai/use-harness-platform/account-license-limits.md) | [Next Knowledge Graph](../../harness-ai/use-harness-platform/knowledge-graph.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**FEATURE AVAILABILITY**

This feature is available behind `PL_ENABLE_BRANDING` feature flag. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

This feature allows you to customize the Harness UI to match your organization’s branding by updating the logo and favicon. This document explains how to configure these settings and outlines the available customization options.