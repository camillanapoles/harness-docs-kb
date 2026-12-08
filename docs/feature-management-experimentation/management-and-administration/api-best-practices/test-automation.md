---
title: "test-automation"
path: /feature-management-experimentation/management-and-administration/api-best-practices/test-automation.md
depth: 3
in_degree: 3
out_degree: 3
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [Creating unit tests for code using FME SDKs](../../../feature-management-experimentation/management-and-administration/api-best-practices/unit-tests.md) to run unit tests against every treatment using localhost mode.
- Go to [Managing segments](../../../feature-management-experimentation/management-and-administration/api-best-practices/segments.md) to manage the segments that group your tester IDs.

| [Previous Creating Unit Tests](../../../feature-management-experimentation/management-and-administration/api-best-practices/unit-tests.md) | [Next Examples](../../../feature-management-experimentation/management-and-administration/api-best-practices/examples.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Many users of Harness FME leverage automated testing tools as part of their QA process, and run automations against the deployed feature flags to identify potential regressions when releasing new features. Typically, these regression tests will run using every treatment, and you will want to avoid any manual intervention as you cycle between test runs.

To start, you can create an individually targeted list for each treatment. You can use a single User ID, or use segments, which might include automated and manual tester IDs. When you call `getTreatment`, the users will get their corresponding treatment.

There are a few ways you can switch between treatments:
1. Switch the IDs in the automated testing system to use a consistent set of IDs and/or segments for each treatment. In this case you do not have to modify anything in Split since you are flipping between IDs in the testing system.
If you are using a segment, you can [dynamically move the IDs from segment to segment](https://docs.split.io/reference#segments-overview) using the REST API, calling `getTreatment` with the same IDs as you repeat the process for each treatment. In this case, you would still use a consistent set of IDs/segments.
2. Whether you are using individual IDs or segments, you can programmatically switch the IDs between treatments. In this case, you can use the same IDs for each treatment, you would then [modify the feature flag](https://docs.split.io/reference/feature-flag-overview) to re-target the keys for each test run. Keep in mind that modifying the feature flag will create a new version, though that probably does not matter in this context.

Using an automated system with the FME SDK in regression tests will return the correct treatment\(s\) to the automated user, as expected. However, you might find that the impressions \(and/or events\) might not get posted to the FME cloud.

While the SDK stores the impression and events in the cache, another thread posts the cache to the FME cloud. Based on the SDK default settings, this thread runs every 60 seconds \(except in iOS and Android, where it runs every 30 min\). If the test code exits before the thread finishes, the cache will not be posted.

This may not matter, since the main point of automated testing is to deliver the correct treatment and assess the validity of the code/app. That said, it is useful to see that everything is working end-to-end.

For JavaScript and Java SDK, using `client.destroy` will flush the cache and post events and impressions, so it is recommended to use client.destroy before the test code exits.

For the other SDKs, you can configure how frequently these threads run by changing `impressionsRefreshRate` and `eventFlushIntervalInMillis` parameters in the config object. If possible, depending on your needs around test execution time, recommended settings are 2-5 seconds for the above parameters while making sure the test code waits for 5\+ seconds before exiting.

For unit testing, you can use `mock` to switch between the various treatments. And each SDK has a localhost mode for developers.