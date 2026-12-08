---
title: "disable-diagnostic-settings-results-in-echo-pod-unable-to-start-armory-2-21-2"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/disable-diagnostic-settings-results-in-echo-pod-unable-to-start-armory-2-21-2.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Under Armory 2.21.2, when diagnostics are disabled in the configuration:

```
 diagnostics:
  enabled: false
  uuid: xxxxxx-0d0f-40c2-aa78-xxxxxxx
  logging:
  enabled: false
  endpoint: https://debug.armory.io/v1/logs
```
And then redeployed to Spinnaker, the Echo pod unable to boot up. The following error can be found in the logs: APPLICATION FAILED TO START
* * *

Description:

Parameter 0 of constructor in io.armory.spinnaker.echo.plugins.events.PluginEventsController required a bean of type 'io.armory.spinnaker.echo.plugins.events.DebugService' that could not be found.

The following candidates were found but could not be injected:
- Bean method 'diagnosticsService' in 'PluginEventsConfig' not loaded because @ConditionalOnProperty \(diagnostics.enabled\) found different value in property 'diagnostics.enabled' Only if the settings are reversed again so that `armory.diagnostic.enabled` flag is changed to `true` and redeployed, will the deployment will succeed.

### CauseDirect link to heading(cause)

There is a bug in 2.21.2 that causes the error in the Echo pod.

| [Previous Disable Deployment Registration banner message "You configured a feature that requires registration"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/disable-deployment-registration-banner-message-you-configured-a-feature-that-requires-registration.md) | [Next While Disabling Policy Engine, Orca Continually Advises that it Cannot Communicate with OPA Server](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/disabling-policy-engine-orca-cannot-communicate-with-opa-server.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.