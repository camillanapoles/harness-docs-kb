---
title: "parallel-step-for-logging"
path: /continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/articles/parallel-step-for-logging.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 1
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If you need to debug failures that are not captured in the standard , you can add two Run steps to your pipeline that run in parallel with the failing step. The Run steps contain commands that monitor the activity of the failing step and generate logs that can help you debug the failing step.

In your pipeline's YAML, add the two debug monitoring steps, as shown in the following example, alongside the failing step, and group the three steps in parallel. Make sure the `timeout` is long enough to cover the time it takes for the failing step to fail; otherwise the debug steps will timeout before capturing the full logs for the failing step.

After adding the debug monitoring steps, run your pipeline, and then check the debug steps' .

**PARALLEL STEPS**

Your parallel group \(under the `-parallel` flag\) should include only the two debug monitoring steps and the failing step.

You can arrange steps in parallel in the Visual editor by dragging and dropping steps to rearrange them.

![][img-1]

| [Previous Use a GitHub App to push commits](../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/articles/github-app-pat-dispenser.md) | [Next Monitor CI pod events without CloudWatch](../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/articles/monitor-ci-pod-events-without-cloudwatch.md) |

Last updated 1 month ago

Was this helpful?

```bash
       - parallel:
         - step:
           type: Run
           name: failing step
           ...
         - step:
           type: Run
           name: Debug monitor 1
           identifier: debug_monitor_1
           spec:
            connectorRef: YOUR_DOCKER_CONNECTOR ## Specify your Docker connector's ID.
            image: alpine ## Specify an image relevant to your build.
            shell: Sh
            command: top -d 10
           timeout: 10m ## Allow enough time to cover the failing step.
         - step:
           type: Run
           name: Debug monitor 2
           identifier: debug_monitor_2
           spec:
            connectorRef: YOUR_DOCKER_CONNECTOR ## Specify your Docker connector's ID.
            image: alpine ## Specify an image relevant to your build.
            shell: Sh
            command: |-
             i=0
             while [ $i -lt 10 ]
             do
               df -h
               du -sh *
               sleep 10
               i=`expr $i + 1`
             done
           timeout: 10m ## Allow enough time to cover the failing step.
         - step:
           type: Run
           name: Background Monitor ## This step lists what background tasks are running which impacts step completion.
           identifier: debug_monitor_3
           spec:
            connectorRef: YOUR_DOCKER_CONNECTOR
            image: alpine
            shell: Sh
            command: |-
             i=0
             while [ $i -lt 10 ]
             do
               ps -ef ##
               sleep 10
               i=`expr $i + 1`
             done
           timeout: 10m
       - step: ## Other steps are outside the parallel group.
         type: Run
         name: Run 3
         ...
```

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
