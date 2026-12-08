---
title: "end-to-end-release-walkthrough"
path: /release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/end-to-end-release-walkthrough.md
depth: 3
in_degree: 1
out_degree: 4
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

This topic covers the following tasks.
- How to for the release.
- How to to the process.
- How to .
- How to .
- How to the release.
- How to complete a when a phase requires approval.

### Step 1: Create or select a processDirect link to heading(step-1-create-or-select-a-process)

Start with the process the release will run:
- Create a process using Harness AI \(or select an existing process\).
- Review phases, activities, dependencies, and owners.

### Step 2: Add activities from the activity storeDirect link to heading(step-2-add-activities-from-the-activity-store)

Next, fill the phases with activities:
- Add reusable activities to phases.
- Use pipeline activities for automated steps and manual activities for sign-off and input capture.

### Step 3: Model and schedule the releaseDirect link to heading(step-3-model-and-schedule-the-release)

With the process in place, set up the release:
- Create a release from the process.
- Configure the cadence \(on-demand, scheduled, or recurring release group\).
- Open the release in the Release Calendar.

### Step 4: Pre-execute and provide inputsDirect link to heading(step-4-pre-execute-and-provide-inputs)

Before execution, supply what the release needs:
- Pre-execute the release \(or wait for the scheduled time\).
- Provide the minimum required inputs using the Input Store.

### Step 5: Execute and monitorDirect link to heading(step-5-execute-and-monitor)

Once the release is running:
- Monitor phase and activity progress.
- Review the activity execution history.
- If needed, retry, ignore, or fix-and-continue.

### Step 6: Manual sign-off \(when required\)Direct link to heading(step-6-manual-sign-off-when-required)

If a phase needs approval:
- When a phase is awaiting approval, complete the manual activity and record the sign-off inputs.

### TroubleshootingDirect link to heading(troubleshooting)

If something goes wrong, these pages cover the most likely causes:
- Go to [Execution Failures](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/execution-failures.md) to diagnose an activity or phase that fails.
- Go to [Stuck Releases](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/stuck-releases.md) to resolve a release that stops progressing.

### Next stepsDirect link to heading(related-topics)

Go to [Multi-service release example](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/multi-service-release-example.md) to apply this flow across several services.

| [Previous Use Cases](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases.md) | [Next Multi-Service Release Example](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/multi-service-release-example.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This walkthrough demonstrates the complete lifecycle of a release from creation through execution to completion.