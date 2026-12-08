---
title: "control-treatment"
path: /feature-management-experimentation/use-fme/feature-management/setup/control-treatment.md
depth: 4
in_degree: 9
out_degree: 3
images_b64: 0
---
## TroubleshootingDirect link to heading(troubleshooting)

### The SDK returns control right after initializationDirect link to heading(the-sdk-returns-control-right-after-initialization)

The SDK returns **control** when `getTreatment` is called before the SDK finishes downloading the initial feature flag and segment definitions. Wait for the `SDK_READY` event before you call `getTreatment`.

### The SDK returns control for a flag I just createdDirect link to heading(the-sdk-returns-control-for-a-flag-i-just-created)

If you push code that references a feature flag before you define its targeting rules in the user interface, the SDK has no rules or treatments for it and returns **control**. Define the targeting rules for the flag, and allow a running SDK time to cache the new definition.

### Live tail shows the label "targeting rule type unsupported by sdk"Direct link to heading(live-tail-shows-the-label-targeting-rule-type-unsupported-by-sdk)

The SDK evaluated a targeting rule that it cannot support and returned **control**. Upgrade the SDK to a version that supports the rule. Go to to check the minimum versions for SemVer rules.

## Next stepsDirect link to heading(next-steps)
- Go to [Set the default treatment](../../../../feature-management-experimentation/use-fme/feature-management/setup/default-treatment.md) to choose the treatment served when no rule matches.
- Go to [Fallback treatment](../../../../feature-management-experimentation/use-fme/feature-management/setup/fallback-treatment.md) to configure the treatment an SDK returns on error.

| [Previous Dynamic configuration](../../../../feature-management-experimentation/use-fme/feature-management/setup/dynamic-configurations.md) | [Next Set the default treatment](../../../../feature-management-experimentation/use-fme/feature-management/setup/default-treatment.md) |

Last updated 25 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **control** treatment is a reserved treatment in FME. You cannot create a treatment named **control**. The **control** treatment is returned by the SDK in the following scenarios:
- **The targeting rules for a feature flag are not defined.** If you place your code behind a feature flag and push your code to production without defining the targeting rules for that feature flag in the user interface, the SDK does not have any information on the rules or even the possible treatments of this feature flag. In this scenario, the SDK returns the **control** treatment.
- **The SDK does not have the feature cached.** If a feature flag's definition is not already cached and a treatment is evaluated for that feature flag, then the SDK returns *control*. The reasons this could happen are:
 - The SDK has not finished downloading the initial set of feature flag and segment definitions when `getTreatment` is called. This happens when calling `getTreatment` before SDK\_READY event fires after initializing the SDK.
 - A running SDK is asked to evaluate a newly defined feature flag, but the definition has not been cached.
- **The SDK encounters an exception.** SDKs are designed to never throw exceptions or errors. If the SDK encounters an exception, it returns the **control** treatment.
- **The SDK evaluated an unsupported targeting rule.** FME SDKs are distributed as versioned packages to be consumed by applications. As new targeting rules are added to feature flags in Harness FME, the FME SDKs are also updated to support the new targeting rules. If an SDK encounters a new targeting rule that it cannot evaluate, it returns the **control** treatment for that feature flag evaluation. In this case, a special FME feature flag evaluation impression is generated with a targeting rule label of "targeting rule type unsupported by sdk". This impression is sent to Harness cloud and can be seen in Live tail in Data hub.

SemVer \(Semantic Version\) targeting rules are supported by FME SDKs and customer-deployed components. See to verify the minimum FME SDK and customer-deployed component versions for SemVer support.

**TIP**

When evaluating which treatment to show to a customer, Harness recommends handling the *control* treatment in the same way as the default treatment.