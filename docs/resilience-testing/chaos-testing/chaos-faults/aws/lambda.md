---
title: "lambda"
path: /resilience-testing/chaos-testing/chaos-faults/aws/lambda.md
depth: 4
in_degree: 2
out_degree: 15
images_b64: 0
---
## FaultsDirect link to heading(faults)

Fault

What it does

Failure type

Reversible

[Lambda block TCP connection](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-block-tcp-connection.md)

Blocks TCP connections from a function to target hosts

Network

Yes

[Lambda delete event source mapping](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-event-source-mapping.md)

Deletes event source mappings of a function

Configuration

Partial

[Lambda delete function concurrency](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-delete-function-concurrency.md)

Removes the reserved concurrency of a function

[Lambda function layer detach](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-function-layer-detach.md)

Detaches a layer from a function

[Lambda inject latency](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-latency.md)

Adds latency to every invocation of a function

HTTP and API

[Lambda inject status code](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-inject-status-code.md)

Overrides the status code a function returns

[Lambda modify response body](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-modify-response-body.md)

Replaces the response body a function returns

[Lambda toggle event mapping state](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-toggle-event-mapping-state.md)

Disables event source mappings of a function

[Lambda update function memory](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-memory.md)

Changes the memory allocation of a function

[Lambda update function timeout](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-function-timeout.md)

Changes the timeout of a function

[Lambda update role permission](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-update-role-permission.md)

Detaches a policy from the execution role of a function
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A Lambda fault leaves the function with the changed configuration

The fault was stopped before it reverted the change. Restore the memory, timeout, concurrency, or layer value the function had before the fault with `aws lambda update-function-configuration` or `put-function-concurrency`.

A Lambda fault fails with a ResourceConflictException

Another update to the function is in progress. Wait for the function `LastUpdateStatus` to be `Successful`, then run the fault again.

A fault in this group fails with an AccessDenied error

The IAM principal the fault runs as is missing an action the fault calls. Go to [AWS fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [AWS fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set up credentials.
- Go to [AWS](../../../../resilience-testing/chaos-testing/chaos-faults/aws.md) to browse other AWS faults.

| [Previous ECS Fargate Memory Hog](../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-memory-hog.md) | [Next Lambda Block TCP Connection](../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda/lambda-block-tcp-connection.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lambda faults act on Lambda functions. Some change the function configuration, such as its memory, timeout, concurrency, layers, or role policies. Others add a runtime wrapper that delays invocations, rewrites responses, or blocks connections. The rest delete or disable event source mappings. Use them to test retries, dead-letter handling, and callers when a function slows down or fails.