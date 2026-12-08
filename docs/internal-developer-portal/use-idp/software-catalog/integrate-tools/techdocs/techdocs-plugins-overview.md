---
title: "techdocs-plugins-overview"
path: /internal-developer-portal/use-idp/software-catalog/integrate-tools/techdocs/techdocs-plugins-overview.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- **The core bundle:** What the `techdocs-core` plugin includes and why you should not configure those plugins one by one.
- **Supported plugins:** Which MkDocs plugins Harness IDP supports for TechDocs.
- **How to configure them:** What belongs in `mkdocs.yml` for the plugins you need.
* * *

### TechDocs core pluginDirect link to heading(techdocs-core-plugin)

The `techdocs-core` plugin is an all-in-one solution that bundles multiple essential plugins for generating high-quality documentation. It eliminates the need to configure individual plugins separately.

#### Included pluginsDirect link to heading(included-plugins)

The `techdocs-core` plugin includes:
- `mkdocs-material`: Material Design theme for MkDocs
- `markdown_inline_graphviz_extension`: Inline Graphviz diagram support
- `mkdocs-monorepo-plugin`: Multi-repository documentation support
- `plantuml-markdown`: PlantUML diagram rendering
- `mdx_truly_sane_lists`: Improved list formatting
- `pymdown-extensions`: Extended Markdown syntax
- `pygments`: Syntax highlighting for code blocks
- `mkdocs-redirects`: URL redirect management

**IMPORTANT**

Do not configure the above plugins individually in your `mkdocs.yml` file. Using them separately will result in a "plugin not installed" error. Always use the `techdocs-core` plugin to access these features.

**Configuration:**
* * *

### Additional supported pluginsDirect link to heading(additional-supported-plugins)

#### mkdocs-videoDirect link to heading(mkdocs-video)

Enables embedding videos directly in your Markdown documentation.

**Features:**
- Embed videos from external sources \(YouTube, Vimeo, etc.\)
- Support for self-hosted videos on custom domains
- Simple syntax for video integration

**Use Cases:**
- Tutorial videos and walkthroughs
- Product demonstrations
- Presentation recordings

**Examples:**

**Self-hosted video:**

**YouTube video:**
* * *

#### mkdocstringsDirect link to heading(mkdocstrings)

Auto-generates API documentation directly from docstrings in your source code.

**Supported Languages:**
- **Python**: Processes Python docstrings for classes, functions, and modules
- **Crystal**: Supports docstring extraction for Crystal projects
- **VBA**: Handles VBA \(Visual Basic for Applications\) docstrings
- Automatic API documentation generation
- Seamless MkDocs integration
- Support for multiple programming languages
- Preserves existing docstring formatting
- API and library documentation
- Projects with well-maintained docstrings
- Automated reference documentation

**Example:**

**1. Write docstrings in your code:**

**2. Reference in Markdown:**

The plugin automatically generates formatted documentation from the docstring.
* * *

| [Previous Setup TechDocs](../../../../../internal-developer-portal/use-idp/software-catalog/integrate-tools/techdocs/enable-docs.md) | [Next Configure TechDocs locally](../../../../../internal-developer-portal/use-idp/software-catalog/integrate-tools/techdocs/working-with-techdocs-locally.md) |

Last updated 1 month ago

Was this helpful?
```
plugins:
 - techdocs-core
```
```
<video controls>
 <source src="https://www.example.com/path-to-video.mp4" type="video/mp4">
</video>
```
```
[youtube](https://www.youtube.com/watch?v=example_video_id)
```
```ruby
def greet(name: str) -> str:
  """
  Greets the user.

  Args:
    name (str): Name of the user.

  Returns:
    str: A greeting message.
  """
  return f"Hello, {name}!"
```
```
::: my_package.my_module.greet
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

TechDocs supports a variety of MkDocs plugins to enhance your documentation. This guide provides an overview of all supported plugins in Harness IDP.