---
title: "gatling"
path: /resilience-testing/shared-capabilities/integrations/performance-testing/gatling.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Before setting up your Gatling load test, ensure you have:
- Access to a Gatling Enterprise instance
- A configured Gatling simulation ready to run
- Appropriate permissions to create and execute pipelines in Harness

## Required variablesDirect link to heading(required-variables)

The following table outlines the essential variables required to configure your Gatling load test:

Variable

Description

Type

Required

`simulation_id`

Unique identifier for your Gatling simulation \(found in your Gatling Enterprise dashboard under Simulations\)

String

Yes

`token`

Authentication token for Gatling Enterprise API access \(generated in your Gatling Enterprise user settings\)

`gatling_url`

Base URL of your Gatling Enterprise instance \(e.g., https://your-gatling-instance.com\)

### Interactive setup guideDirect link to heading(interactive-setup-guide)

Follow along with this interactive guide to learn how to set up Gatling load testing with chaos experiments:

Run Chaos Experiment in Harness

## Set up a chaos experiment with a load testDirect link to heading(set-up-a-chaos-experiment-with-a-load-test)

This integration allows you to run chaos experiments while your system is under load, providing realistic testing conditions to validate your system's resilience.

### 1. Set up your pipelineDirect link to heading(id-1-set-up-your-pipeline)

Create a new pipeline or select an existing pipeline in your project.

### 2. Create a stage and add the load test stepDirect link to heading(id-2.-create-a-stage-and-add-the-load-test-step)

Add a new stage to your pipeline. For this example, we have chosen a custom stage.

Then click **Add Step** and choose **Use Template**.

Select the Gatling step template from the Harness template library.

Name your step template and click **Apply Changes**.

### 3. Run the pipeline to test the load setupDirect link to heading(id-3.-run-the-pipeline-to-test-the-load-setup)

After saving your changes in the pipeline, run the pipeline to execute the Gatling load test and verify that everything is set up correctly. Then, click **Run**.

Add your Gatling credentials in the next step and click **Run the Pipeline**.

If the build is successful, your Gatling load test setup is complete.

### 4. Add chaos experiment to run in parallelDirect link to heading(id-4-add-chaos-experiment-to-run-in-parallel)

Go back to your pipeline and add a step parallel to your Gatling load test. This allows the chaos experiment to run simultaneously while your system is under load, creating realistic testing conditions.

Click **Add Step** parallel to the Gatling step.

Search for **Chaos** to add a new chaos experiment.

Name your experiment and choose a chaos experiment. You can select an existing experiment or create a new one.

Click **Apply Changes**.

Now, run the pipeline again to execute the Gatling load test and the chaos experiment in parallel. This simulates real-world conditions where your system faces both traffic load and infrastructure failures.

## How it worksDirect link to heading(how-it-works)

The Gatling integration in Harness Chaos Engineering follows this workflow:

### 1. Prerequisites validationDirect link to heading(id-1-prerequisites-validation)

In this phase, the script does the following:
- Ensures `jq` is installed \(installs automatically if missing\)
- Validates that all required variables are provided

### 2. Start simulationDirect link to heading(id-2-start-simulation)
- Makes an API call to start your configured Gatling simulation
- Receives a unique run ID for tracking the execution

### 3. Monitor executionDirect link to heading(id-3-monitor-execution)
- Continuously monitors the simulation status through these phases:
 - **Building**: Preparing the simulation environment
 - **Deploying**: Setting up load generators
 - **Deployed**: Ready to start traffic generation
 - **Injecting**: Actively running the load test
 - **Completed**: Load test finished

### 4. Parallel chaos executionDirect link to heading(id-4-parallel-chaos-execution)
- While the load test runs, chaos experiments execute simultaneously
- This combination tests your system's behavior under both normal load and failure conditions
- Results from both tests help validate your system's overall resilience

### 5. CompletionDirect link to heading(id-5-completion)
- Both the load test and chaos experiment complete
- Combined results provide insights into system performance under realistic stress conditions

## TroubleshootingDirect link to heading(troubleshooting)

The Gatling step fails before the simulation starts

The script validates that all required variables are provided before it starts the simulation. Check that `simulation_id`, `token`, and `gatling_url` are all set when you run the pipeline, using the simulation ID from the Gatling Enterprise dashboard, a token generated in your Gatling Enterprise user settings, and the base URL of your Gatling Enterprise instance.

The chaos experiment runs after the load test instead of during it

The experiment runs under load only when the Chaos step runs in parallel with the Gatling step. Edit the stage and add the Chaos step in parallel with the Gatling step, not after it.

| [Previous Performance Testing](../../../../resilience-testing/shared-capabilities/integrations/performance-testing.md) | [Next Integrate HCE with Google Cloud Build](../../../../resilience-testing/shared-capabilities/integrations/google-cloud-build.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Gatling is an open-source load testing framework designed for high-performance testing of web applications, APIs, and microservices. It helps you evaluate your system's performance and resilience under various load conditions by simulating thousands of concurrent users and generating detailed performance reports.

In the context of chaos engineering, Gatling-based load testing experiments help you:
- **Identify Performance Bottlenecks**: Discover where your system slows down under load
- **Test Scalability**: Understand how your system scales with increased demand
- **Validate SLA Compliance**: Ensure your system meets performance requirements
- **Improve Resilience**: Build confidence in your system's ability to handle traffic spikes
- **Generate Detailed Reports**: Get comprehensive performance analytics and visualizations