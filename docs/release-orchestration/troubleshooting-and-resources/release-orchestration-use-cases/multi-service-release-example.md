---
title: "multi-service-release-example"
path: /release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/multi-service-release-example.md
depth: 3
in_degree: 2
out_degree: 4
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to design a that sequences multiple dependent services across preparation, build, testing, staging, and production phases.
- How to configure so a service deploys only after the services it depends on complete.
- How to use for independent builds and tests while keeping production deployment sequential.

### ScenarioDirect link to heading(scenario)

Release three services:
- **Service A**: Core service
- **Service B**: Depends on Service A
- **Service C**: Depends on Service A and B

### Process designDirect link to heading(process-design)

The process is organized into five phases, from preparation through production.

**Phase 1: Preparation**
- Code freeze
- Branch creation
- Dependency validation

**Phase 2: Build**

Build all services in parallel:
- Build Service A
- Build Service B
- Build Service C

**Phase 3: Integration testing**
- Deploy to the integration environment
- Run integration tests
- Validate dependencies

**Phase 4: Staging**
- Deploy to staging
- User acceptance testing
- Approval required

**Phase 5: Production**
- Production approval
- Deploy Service A
- Deploy Service B \(after A\)
- Deploy Service C \(after A and B\)
- Post-deployment validation

### Key featuresDirect link to heading(key-features)

The process relies on two key features: dependency management and parallel execution.

### Dependency managementDirect link to heading(dependency-management)
- Service B depends on Service A
- Service C depends on Services A and B
- Sequential deployment in production

### Parallel executionDirect link to heading(parallel-execution)
- Build phase: Parallel builds
- Testing: Parallel where possible
- Production: Sequential deployment

### TroubleshootingDirect link to heading(troubleshooting)

If something goes wrong, these pages cover the most likely causes:
- Go to [Execution Failures](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/execution-failures.md) to diagnose an activity or phase that fails.
- Go to [Stuck Releases](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/stuck-releases.md) to resolve a release that stops progressing.

### Next stepsDirect link to heading(related-topics)

Go to [End-to-end release walkthrough](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/end-to-end-release-walkthrough.md) to follow a single release from start to finish.

| [Previous End-to-End Release Walkthrough](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/end-to-end-release-walkthrough.md) | [Next Passing Activity Outputs to Later Activities](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/passing-activity-outputs.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This example demonstrates how to orchestrate a release across multiple interdependent services.