---
title: "build"
path: /harness-platform/new-experience/harness-pipelines/overview/overview/build.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What a Build stage is and when to use one over a blank canvas stage
- How to choose a language or runtime, and which steps Harness adds for it
- How to review and change the code and build settings of the stage

## What build stages are used forDirect link to heading(what-build-stages-are-used-for)
- Compiling and building application code
- Running unit tests, integration tests, and code coverage
- Building and pushing Docker images or other artifacts
- Running static analysis, security scans, or linting
- Publishing build artifacts to a registry

## Code and build configurationDirect link to heading(code-and-build-configuration)

To add a Build stage, select the **\+** button on the canvas, and then select **Build** in the **Add stage** panel. The panel asks you to select the language or runtime for the build stage. Each option has a short description:

Option

Description

**Java with Gradle**

Build and test Java projects with Gradle.

**Java with Maven**

Build and test Java projects with Maven.

**Python**

Build and test Python projects with pip and pytest.

**Node.js**

Build and test JavaScript or TypeScript projects with npm.

**.NET**

Build and test projects with the .NET SDK.

**Go**

Build and test Go modules.

**Java with Bazel**

Build and test Java projects with Bazel.

**Ruby**

Build and test Ruby projects with Bundler and RSpec.

Scroll the panel to see any additional options. Select **Back** to return to the stage types.

When you select a language or runtime, Harness adds the corresponding steps to the stage. For example, **Java with Gradle** creates a stage named **Java Gradle Build and Test on Harness Cloud \(Linux\)** with these steps:

Step

**Setup Java**

Installs a verified JDK distribution. This step uses a template.

**Setup Gradle**

Sets up Gradle. This step uses a template.

**Build**

Runs `./gradlew build`.

**Test**

Runs test scripts and captures results.

**Upload coverage**

Runs `hcli cov upload`.

Steps that come from a template show a **Template** tag on the canvas. You can add, remove, reorder, or edit any of these steps.

### Edit code and build settingsDirect link to heading(edit-code-and-build-settings)

After you add the stage, select **Edit** from the stage menu to open the **Edit stage** panel. The **Code & build** section contains:
- **Connector**: the source code connector pointing to your Git repository
- **Build infrastructure**: where the build runs
- **Clone settings**: whether to clone the repository and how \(depth, submodules, LFS\)

All other stage sections \(**Inputs & outputs**, **Execution controls**, **Runtime Environment**\) are also available and work the same way as in any other stage type.

## Full documentationDirect link to heading(full-documentation)

For full documentation on configuring builds, test intelligence, caching, artifact publishing, and build infrastructure, go to the [Continuous Integration documentation](../../../../../continuous-integration/new-experience.md).

## Next stepsDirect link to heading(next-steps)
- Go to [Stage overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to understand how stages work and how to add them to a pipeline.
- Go to [Blank canvas](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/blank-canvas.md) to start a stage without any pre-configured sections.
- Go to [Steps overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review the step types you can add to the stage.
- Go to the [Continuous Integration documentation](../../../../../continuous-integration/new-experience.md) for full build configuration, test intelligence, and artifact publishing.

| [Previous Blank canvas](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/blank-canvas.md) | [Next Deploy](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/deploy.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A **Build** stage is a guided starting point for compiling source code, running tests, building container images, and publishing artifacts. When you select **Build** in the **Add stage** panel, Harness asks for the language or runtime of your project and adds the matching steps, so you start with a working build and test flow instead of an empty stage.

The Build type is not a restriction. You can add deployment steps, run scripts, or call APIs from within a Build stage. The label describes intent, not capability.