---
title: "working-with-techdocs-locally"
path: /internal-developer-portal/use-idp/software-catalog/integrate-tools/techdocs/working-with-techdocs-locally.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before working with TechDocs locally, ensure you have the following installed:

#### 1. Install MkDocsDirect link to heading(id-1-install-mkdocs)

```
pip install mkdocs
```
#### 2. Install TechDocs core pluginDirect link to heading(id-2-install-techdocs-core-plugin)

Install the `techdocs-core` plugin which includes all essential plugins:

```
pip install mkdocs-techdocs-core
```
For additional plugins, see the [TechDocs Plugins Overview](../../../../../internal-developer-portal/use-idp/software-catalog/integrate-tools/techdocs/techdocs-plugins-overview.md).

#### 3. Install TechDocs CLI \(recommended\)Direct link to heading(id-3-install-techdocs-cli-recommended)

The [TechDocs CLI](https://backstage.io/docs/features/techdocs/cli) helps you build and serve documentation locally, mimicking the Harness IDP environment:

```bash
npm install -g @techdocs/cli
```
* * *

### Local development workflowDirect link to heading(local-development-workflow)

#### Step 1: Navigate to documentation directoryDirect link to heading(step-1-navigate-to-documentation-directory)

Navigate to the directory containing your documentation files:
* * *

#### Step 2: Serve documentation locallyDirect link to heading(step-2-serve-documentation-locally)

You have two options for serving documentation locally:

**Option 1: Using MkDocs \(basic\)**

Serve your documentation using the standard MkDocs server:

Access your documentation at `http://localhost`.

**REQUIREMENTS**

This command requires an `mkdocs.yml` file in your documentation directory.
* * *

**Option 2: Using TechDocs CLI \(recommended\)**

Use the TechDocs CLI to mimic the Harness IDP build process:

**Benefits:**
- Renders documentation exactly as it appears in Harness IDP
- Automatically generates `mkdocs.yml` if not present
- Better compatibility with TechDocs-specific features

**Enable verbose logging for debugging:**

**LIMITATIONS**
- **iFrames**: Cannot be rendered locally; they only work when hosted in Harness IDP
- **Auto-generated config**: If no `mkdocs.yml` exists, TechDocs generates a basic configuration automatically

**CUSTOMIZATION**

To customize your documentation \(add plugins, modify structure, etc.\), create an `mkdocs.yml` file in your docs directory.
* * *

#### Step 3: Iterate and testDirect link to heading(step-3-iterate-and-test)

To iterate on your docs, complete the following steps:
1. **Edit** your Markdown files
2. **Refresh** your browser to see changes in real-time
3. **Verify** navigation, plugins, and content rendering
4. **Test** all links and embedded media
* * *

### TroubleshootingDirect link to heading(troubleshooting)

#### Plugin errorsDirect link to heading(plugin-errors)

**Symptoms:**
- "Plugin not found" or "Plugin not installed" errors
- Missing features or functionality

**Solutions:**
- Ensure all required plugins are installed: `pip install mkdocs-techdocs-core`
- Verify plugin compatibility with your MkDocs version
- Check that plugins are correctly listed in your `mkdocs.yml`
- Use `techdocs-core` instead of individual plugins \(go to [TechDocs Plugins](../../../../../internal-developer-portal/use-idp/software-catalog/integrate-tools/techdocs/techdocs-plugins-overview.md)\)
* * *

#### Render issuesDirect link to heading(render-issues)
- Content not displaying correctly
- Broken formatting or layout
- Missing navigation elements
- Test with both `mkdocs serve` and `techdocs-cli serve` to identify discrepancies
- Review your `mkdocs.yml` configuration for syntax errors
- Verify all Markdown files use correct syntax
- Check that image and file paths are correct
* * *

#### Build warnings and errorsDirect link to heading(build-warnings-and-errors)
- Build fails or produces warnings
- Documentation does not generate properly

Run a clean build to identify issues:

Review the output for specific error messages and warnings, then address them accordingly.
* * *

| [Previous TechDocs Plugins](../../../../../internal-developer-portal/use-idp/software-catalog/integrate-tools/techdocs/techdocs-plugins-overview.md) | [Next Best Practices](../../../../../internal-developer-portal/use-idp/software-catalog/integrate-tools/techdocs/techdocs-bestpractices.md) |

Last updated 2 months ago

Was this helpful?
```
cd /path/to/docs
```
```
mkdocs serve
```
```
techdocs-cli serve
```
```bash
techdocs-cli serve -v
```
```bash
mkdocs build --clean
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Working with TechDocs locally allows you to preview changes, test plugins, and troubleshoot issues before pushing your documentation to the repository.