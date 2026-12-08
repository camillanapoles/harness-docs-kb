---
title: "troubleshooting"
path: /feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/troubleshooting.md
depth: 3
in_degree: 4
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- **SDK method validation rules:** Understand expected input formats and validation behaviors for getTreatment, track, factory instantiation, and other SDK methods.
- **Common error messages:** Learn how to interpret SDK error messages and control treatment responses \(control is the default fallback treatment returned when SDK cannot evaluate a feature flag\).
- **Troubleshooting patterns:** Resolve SDK readiness issues, impression posting problems \(impressions are records of getTreatment calls sent to Harness for analytics\), and network connectivity errors.
- **Debugging techniques:** Enable SDK logging and diagnose configuration problems.
* * *

## Before you beginDirect link to heading(before-you-begin)

This page covers SDK behavior and troubleshooting. For initial SDK setup and integration, go to [SDK overview](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components.md) for installation instructions and configuration guidance.

Basic familiarity with FME SDKs is recommended. If you are new to Harness FME, start with the SDK documentation for your programming language before using this troubleshooting reference.
* * *

## SDK method validation referenceDirect link to heading(sdk-method-validation-reference)

Below are the expected input data types for the method `getTreatment(key, split_name, attributes)`:
- key: `string` that is less than or equal to 250 characters
- split\_name: `string`
- attributes: `dictionary`

For iOS, Android, and JavaScript, this method also has a signature of `getTreatment(split_name, attributes)`. If you are troubleshooting any of these SDKs, feel free to skip the Key validations section below.

**Key validations**
- `key == null` or `undefined` \(or similar for each language\)
 - SDK will return control
 - SDK will log the following error to the console:
 - No Impression will be logged back to Harness servers
- `key` is longer than 250 characters
 - SDK will return control
 - SDK will log the error:
 - No Impression will be logged back to Harness servers
- `key` is of type number and is finite
 - SDK will perform best effort to stringify the input and return a treatment for the converted response
 - SDK will log the error:
- `key` is not of type string or finite number or object type
 - SDK will return control
 - SDK will log the error:
 - No Impression will be logged back to Harness servers
- `key` is an empty string
 - SDK will return control
 - SDK will log the error:
 - No Impression will be logged back to Harness servers

**Split name validations**
- `split_name == null` or `undefined`
 - SDK will return control
 - SDK will log the error “getTreatment: you passed a null or undefined split name, split name must be a non-empty string”
 - No Impression will be logged back to Harness servers
- `split_name` is not of type string
 - SDK will return control
 - SDK will log the error:
 - No Impression will be logged back to Harness servers
- `split_name` is an empty string
 - SDK will return control
 - SDK will log the error:
 - No Impression will be logged back to Harness servers
- `split_name` has whitespace at the beginning or end
 - SDK will evaluate with the trimmed version of the split name
 - SDK will log the warning:
 - An Impression will be logged with the trimmed split name

### Attributes validationsDirect link to heading(attributes-validations)

The SDK validates the following cases:
- `attributes` is not of type dictionary
 - SDK will return control
 - SDK will log the error:
 - No Impression will be logged back to Harness servers

Below are the errors and expected behavior you can expect from the SDK on the `track(key, traffic_type_name, event_type, value)` method.

For iOS, Android, and JavaScript, this method also has signatures without a `traffic_type_name` or `key`. If you are troubleshooting any of these SDKs, feel free to skip the Key validations and Traffic type validations sections below.

### Key validationsDirect link to heading(key-validations)
- `key == null` or `undefined`
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `key` is of type number
 - SDK will log a warning:
 - SDK will stringify the key and store it as a string
- `key` is not of type string or number
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `key` is an empty string
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `key` is longer than 250 characters
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers

### Event type validationsDirect link to heading(event-type-validations)
- `event_type` is an empty string
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `event_type == null` or `undefined`
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `event_type` not of type string
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `event_type` does not conform to regexp
 - Regular expression: `^[a-zA-Z0-9][-_.:a-zA-Z0-9]{0,79}$`
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers

### Traffic type validationsDirect link to heading(traffic-type-validations)
- `traffic_type_name == null` or `undefined`
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `traffic_type_name` not of type string
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `traffic_type_name` is an empty string
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers
- `traffic_type_name` has capitalized letters
 - SDK will log a warning:
 - Event will be logged back to Harness servers with `traffic_type_name` lowercased

### Value validationsDirect link to heading(value-validations)
- `value` is not null and not a finite number
 - SDK will return `false`
 - SDK will log the error:
 - No event will be logged back to Harness servers

Below is a view of the validation to expect when instantiating the SDK factory

## Validation for the SplitFactoryBuilder.build() methodDirect link to heading(validation-for-the-splitfactorybuilder.build-method)
- `api_key` is an empty string
 - SDK will log the error:
- `api_key` is null or undefined
 - SDK will log the error:
- \(Backend SDKs only\) `api_key` is browser type
 - SDK will log the error:

If any of the above errors occur:
- Any calls to `getTreatment` and `getTreatments` will return control or map of controls
- Any calls to `track` will return `false`
- Any manager methods will return null or an empty collection

## Instantiation with a key \(JavaScript and mobile SDKs only\)Direct link to heading(instantiation-with-a-key-javascript-and-mobile-sdks-only)
- `key` is an empty string
 - SDK will log the error:
- `key` is null or undefined
 - SDK will log the error:
- \(JS only\) `key` is an empty string
 - SDK will log the error:
- \(JS only\) `key` is null or undefined
 - SDK will log the error:

## Validations if ready config is not properly setDirect link to heading(validations-if-ready-config-is-not-properly-set)
- `ready == null` \(Backend SDKs only\)
 - SDK will log the warning:
if no ready config has been set when building the factory
- \(JavaScript SDK only\) No proper callbacks for either the event or the ready promise
 - SDK will log the warning:
- \(JavaScript SDK only\) If readiness events are subscribed to **after** the SDK is ready
 - SDK will log the warning:

Below are the expected input data types for the method `getTreatments(key, split_names)`:
- `key`: string that is less than or equal to 250 characters
- `split_names`: array

## Split names validationsDirect link to heading(split-names-validations)
- `split_names` is null, undefined, or not an array
 - SDK will return `null`
 - SDK will log the error:
 - No Impressions will be logged back to Harness servers
- `split_names` is an empty array
 - SDK will return an empty object or collection
 - SDK will log the error:
 - No Impressions will be logged back to Harness servers

## Validations for each split name in the splitnames arrayDirect link to heading(validations-for-each-split-name-in-the-splitnames-array)

The SDK handles each split name as follows:
- All the same checks as defined in the `getTreatment` section above will be performed on each split name.
- The SDK will validate each split name and log the corresponding error.
- It will filter out any invalid inputs and only include the valid inputs in the returned dictionary.

Below are validations for the `manager.split(split_name)` method:
- `split_name` is null or undefined
 - SDK will return `null`
 - SDK will log the error:
- `split_name` is an empty string
 - SDK will return `null`
 - SDK will log the error:
- `split_name` is not of type string
 - SDK will return `null`
 - SDK will log the error:

## Validation for a destroyed clientDirect link to heading(validation-for-a-destroyed-client)

Below is the behavior you can expect from the client if it is used after it has been destroyed:
- All methods will log the error “Client has already been destroyed - no calls possible”.
- Any calls to `getTreatment` and `getTreatments` will return control or map of controls.
- Any calls to track will return false.
- Any manager methods will return null or an empty collection.
* * *

## Common troubleshooting scenariosDirect link to heading(common-troubleshooting-scenarios)

### Network and connectivity issuesDirect link to heading(network-and-connectivity-issues)

**Tracked events not showing**

Events sent via `client.track()` may not appear in the Harness FME UI even if the call succeeds. This usually happens because the FME Cloud silently rejects requests with invalid data.

Common causes include event type names containing invalid characters, such as spaces \(e.g., `client.track("userId", "client", "my conversion");`\), or specifying a traffic type that does not exist in your Split organization \(e.g., `client.track("userId", "IncorrectTrafficType", "conversion");`\).

To resolve this, ensure event type names and traffic types follow the guidelines in [SDKs and Customer-Deployed Components](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components.md), and verify that the traffic types you use are defined in your organization.

**SDK never gets ready regardless of ready timeout value**

The SDK never reaches the ready state, no matter how long the ready timeout is set.

There are several possible reasons for this issue:
- If you are using a server-side SDK \(Python, Ruby, Go, PHP, Node.js, or Java\) but the API key provided is for client-side usage, the Harness FME servers expect different calls for Segment information depending on API key type, causing readiness failure.
- Extremely large segments in your FME environment can delay SDK readiness significantly. Segments containing tens of thousands of records require a long time to download into the SDK cache.
- Slow network connection to `sdk.split.io` can impact readiness. To verify network speed, you can run `curl https://sdk.split.io -s -o /dev/null -w "%{time_starttransfer}\n"`. This command returns the time taken to start the response for the GET request.

Ensure you are using the correct type of API key for your SDK \(server-side keys for server SDKs, client-side keys for client SDKs\) and avoid extremely large segments where possible to reduce SDK cache download time.

## SDK readiness timeout in Kubernetes with Istio proxyDirect link to heading(sdk-readiness-timeout-in-kubernetes-with-istio-proxy)

When running an application that uses the FME SDK in a Kubernetes container configured with an Istio proxy, the SDK may consistently throw a "not ready" exception.

Enabling SDK debug logging shows HTTP requests to the FME API failing with `connection refused` errors, for example:

The SDK requests are being blocked by a proxy or firewall within the Kubernetes environment. To verify connectivity, SSH into the pod and run the following command: `curl -v https://sdk.split.io`.

If the response is a `404`, the host is reachable and the issue is likely related to the Istio mesh configuration. Ensure the application container starts only after the Istio sidecar proxy is ready.

Add the following setting to the Istio configuration:

## SDK fails to fetch flag data on some devices because of adblockersDirect link to heading(sdk-fails-to-fetch-flag-data-on-some-devices-because-of-adblockers)

The SDK fails to fetch flag data on a small percentage of end-user devices. The cause can be an adblocker or privacy tool rather than a problem with the service or the device connectivity.

These cases often appear as generic network blocked or DNS resolution failures, with nothing that points to a specific cause. If fewer than 2% of devices are affected and no other errors are logged, adblockers are the likely cause.

### What is happeningDirect link to heading(what-is-happening)

Many ad and tracker blocking tools rely on community-maintained filter lists. These tools can run on the device, such as a browser extension, or on the network, such as a Pi-hole, another DNS-level blocker, or VPN-based adblocking. Some of these lists include `*.split.io` domains, which host the FME SDK APIs. When one of these lists is active anywhere along the request path, the SDK network requests are blocked or fail to resolve.

The request never reaches Harness FME infrastructure, so the SDK cannot detect or work around the block. For affected users, the SDK returns the fallback treatment or a stale cached value. SDK initialization also times out, and the `SDK_READY_TIMED_OUT` event fires.

**THIS IS NOT A SERVICE ISSUE**

Independent third parties build and maintain filter lists, not Harness. Those parties decide which domains to add and whether to remove them later. Harness FME does not automatically track anything or create tracking cookies. Domains such as these can be listed because FME customers can track personally identifiable information \(PII\) in their events. Harness cannot change the contents of these lists.

### Resolve the issueDirect link to heading(resolve-the-issue)

Use one of the following approaches.

Put the [Harness Proxy](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/customer-deployed-components/harness-proxy.md) or a reverse proxy of your own in front of the default FME endpoints. Use a domain that is not on any adblocker list. Then update the endpoint URLs in your SDK factory configuration to point to your proxy domain instead of the defaults.

The SDK still talks to the same underlying service and gets the same data. Only the domain name changes.

If flag evaluation happens on your server, there is no client-side network call to a blocked domain, because the call happens inside your own infrastructure.

Install any [server-side SDK](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/server-side-sdks.md) on your application server to retrieve the feature flags for a user. For example, you can evaluate at application startup, from an endpoint on demand, or during rendering.

Optionally, deploy the [Split Evaluator](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/customer-deployed-components/split-evaluator.md), an FME-maintained, dockerized microservice that exposes SDK functionality over an HTTP interface. You can deploy it in your infrastructure and scale it as needed. It is practical when evaluation performance is not a concern.

## Incomplete list of feature flags returned by Split ManagerDirect link to heading(incomplete-list-of-feature-flags-returned-by-split-manager)

When using the SDK factory Manager object to fetch a list of information about feature flags, the list might be incomplete and missing some flags that exist in the environment. This happens if the SDK cache has not been completely downloaded and the SDK status is not yet ready. In this case, the Manager object returns a partial list based on the current contents of the cache.

To avoid this, make sure the SDK is ready before using the factory Manager object, which is the same requirement that applies when calling `getTreatment`. Check each SDK’s documentation for details on how to check SDK readiness.

## getTreatment called with a feature flag name that does not exist in the environmentDirect link to heading(gettreatment-called-with-a-feature-flag-name-that-does-not-exist-in-the-environment)

When using an FME SDK and calling getTreatment with a list of feature flag names, errors like the following may appear in the logs:

This error is part of the SDK’s validation mechanism. It occurs if the `getTreatment` call includes a feature flag name that does not exist in the environment associated with the API key used. Since the SDK cannot calculate a treatment for a non-existent feature flag, it throws this error.

Ensure that the feature flag names passed to `getTreatment` exist in the environment. One way to avoid passing incorrect flag names is to use the SDK’s Manager object to retrieve the list of valid feature flag names in the environment, then verify against that list before making `getTreatment` calls.

For example, in Java:

### SDK behavior issuesDirect link to heading(sdk-behavior-issues)

**Always getting control treatments from getTreatment**

When using the SDK, the control treatment is either always or very often returned from the `getTreatment` call.

A control treatment return usually means one of the following:
- There is an issue with the network connection to Harness FME servers and HTTP calls are timing out. Enable the SDK debugging log file to verify if there are any network errors.
- The SDK is still downloading relevant feature flag definitions and Segments from Harness FME servers and has not finished by the time the getTreatment call is executed.

Control treatments are most commonly returned when using the mobile SDKs \(JavaScript, Android, and iOS\) because these SDKs run on users' devices that may have slow or unreliable network connections.

To avoid this, always call `getTreatment` only after the SDK has fired the `SDK_READY` event. This ensures the SDK has completed downloading all necessary information from Harness FME servers and helps prevent control treatments from being returned prematurely.

For example, in the JavaScript SDK:

## SDKs making hundreds of network calls without using getTreatment or track methodsDirect link to heading(sdks-making-hundreds-of-network-calls-without-using-gettreatment-or-track-methods)

When using any FME SDK library, you might notice the SDK making hundreds of network calls to Harness FME servers even though neither `getTreatment` nor `track` methods are being called.

If the FME SDK library is encapsulated in a class and a new instance of the factory and client objects is created each time the client object is needed, then all these objects remain live in memory and continue synchronizing feature flag and segment changes with Harness FME servers, generating excessive network traffic.

Harness recommends using a singleton factory object and a single client object, especially if you use only one traffic type and customer ID. If you need to change either, instantiate only the client object from the existing factory, as in this example:

## Impressions not showing in Harness FMEDirect link to heading(impressions-not-showing-in-harness-fme)

When using any SDK and calling the `getTreatment` method, the call returns a correct treatment value. However, the impression is not sent to Harness FME servers and does not appear in the Live Tail view of a feature flag or in the Data Hub.
- When using Redis and Split Synchronizer:
 - The Synchronizer may be unable to read the Impression key in Redis. Check for errors in the Synchronizer debug log or via the Synchronizer admin console \(`http://[Synchronizer host]:3010/admin/dashboard`\) to diagnose the problem.
 - The Synchronizer may not be keeping up with the volume of impressions flowing from the SDK. Go to for solutions.
- When the SDK connects directly to Harness FME servers:
 - All SDKs run a thread that frequently checks the SDK cache for unpublished events and impressions. This frequency is controlled by the `impressionsRefreshRate` parameter for impressions and `eventsPushRate` for events. If the application exits while there is still unpublished cache, these will not be posted to Harness servers.
 - The Key ID \(e.g., customer or account ID\) used for the impression exceeds 250 characters.
 - If the SDK runs in an environment that does not support multi-threading \(such as Ruby Unicorn or Python Gunicorn\), only the main thread runs to calculate treatments, but the post-impressions thread does not run.

To resolve this:
- For mobile SDKs \(Android and iOS\), use the `client.Flush()` method to post impressions on demand, for example when the application is sent to the background.
- Always call the `destroy()` method on the client object before exiting your application. This flushes all unpublished impressions and events. Check the SDK language-specific documentation for method syntax. It is recommended to add a delay or wait after calling `destroy()` to allow internal impression posting threads to complete.
- Ensure the Key ID string used in `getTreatment` calls is no longer than 250 characters.
- Verify that your application server supports multi-threading. If it does not, install the Synchronizer and Redis, and configure the SDK to connect to Redis for cache management.

## SDKREADY event handler never called when using the client.on methodDirect link to heading(sdkready-event-handler-never-called-when-using-the-client.on-method)

When using the `client.on` method in JavaScript Browser, Android, or iOS SDKs, the code block inside the `SDK_READY` event handler sometimes never gets executed, indicating that the `SDK_READY` event does not fire as expected.

The `SDK_READY` event fires only once, after the SDK factory has downloaded all necessary data to calculate treatments from Harness FME servers. If the `client.on` method is called after the `SDK_READY` event has already fired, the callback will never execute because the event does not re-fire.

Even if a cache exists before SDK factory initialization, the SDK will always make an HTTP call to sync with Harness FME servers before firing `SDK_READY`. To ensure your event handler runs, call `client.on` immediately *after* initializing the factory, before any awaited operations. It is recommended to create a wrapper around the SDK client that tracks readiness via an `isSDKReady` flag set inside the `SDK_READY` event callback.

Below are example implementations for each SDK language \(JavaScript, Android, iOS\) demonstrating the recommended pattern.

In the Android wrapper class, we are using a static variable to indicate the SDK is ready. This will work if you have only one instance of the wrapper class.
* * *

## Next stepsDirect link to heading(next-steps)

You have reviewed SDK validation rules and troubleshooting guidance for Harness FME SDKs. For additional SDK documentation and support resources:
- [SDK overview](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components.md): Complete SDK reference and installation guides for all supported languages.
- : Synchronizer-specific issues and configuration guidance.
- [Harness Support](mailto:support@harness.io): Contact Harness Support for unresolved SDK issues or assistance with SDK integration.

| [Previous Deploy a Synchronizer Docker container in Amazon AWS](../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/synchronizer-docker-ecs.md) | [Next Feature Management](../../../feature-management-experimentation/use-fme/feature-management.md) |

Last updated 18 days ago

Was this helpful?
```
getTreatment: you passed a null or undefined key, the key must be a non-empty string
```
```
getTreatment: key too long - must be 250 characters or less
```
```
getTreatment: you passed an invalid key type, key must be a non-empty string
```
```
getTreatment: you passed an empty string, key must be a non-empty string
```
```
getTreatment: you passed an invalid split name, split name must be a non-empty string
```
```
getTreatment: split name “X” has extra whitespace, trimming
```
```
getTreatment: attributes must be of type dictionary
```
```
track: you passed a null or undefined key, key must be a non-empty string
```
```
track: key X is not of type string, converting to string
```
```
track: you passed an invalid key, key must be a non-empty string
```
```
track: you passed an empty key, key must be a non-empty string
```
```
track: key too long - must be 250 characters or less
```
```
track: you passed an empty event_type, event_type must be a non-empty String
```
```
track: you passed a null or undefined event_type, event_type must be a non-empty String
```
```
track: you passed an invalid event_type, event_type must be a non-empty String
```
```
track: you passed “EVENT_TYPE_VALUE”, event name must adhere to the regular expression [a-zA-Z0-9][-_.:a-zA-Z0-9]{0,79}. This means an event name must be alphanumeric, cannot be more than 80 characters long, and can only include a dash, underscore, period, or colon as separators of alphanumeric characters
```
```
track: you passed a null or undefined traffic_type_name, traffic_type_name must be a non-empty string
```
```
track: you passed an invalid traffic_type_name, traffic_type_name must be a non-empty string
```
```
track: you passed an empty traffic_type_name, traffic_type_name must be a non-empty string
```
```
track: traffic_type_name should be all lowercase - converting string to lowercase
```
```
track: value must be a number
```
```
factory instantiation: you passed an empty api_key, api_key must be a non-empty string
```
```
factory instantiation: you passed a null or undefined api_key, api_key must be a non-empty string
```
```
factory instantiation: you passed a browser type api_key, please grab an api key from the Split console that is of type sdk
```
```
factory instantiation: you passed an empty key, key must be a non-empty string
```
```
factory instantiation: you passed a null or undefined key, key must be a non-empty string
```
```
client instantiation: you passed an empty key, key must be a non-empty string
```
```
client instantiation: you passed a null or undefined key, key must be a non-empty string
```
```
no ready parameter has been set - incorrect control treatments could be logged
```
```
No listeners for SDK Readiness detected. Incorrect control treatments could be logged if you call getTreatment while the SDK is not yet ready
```
```
A listener was added for {event name} on the SDK, which has already fired and won’t be emitted again. The callback won’t be executed.
```
```
getTreatments: split_names must be a non-empty array
```
```
split: you passed a null or undefined split name, split name must be a non-empty string
```
```
split: you passed an empty split name, split name must be a non-empty string
```
```
split: you passed an invalid split name, split name must be a non-empty string
```
```
DEBUG - 2021/09/13 12:48:07 [GET] https://sdk.split.io/api/splitChanges?since=-1
DEBUG - 2021/09/13 12:48:07 Authorization [ApiKey]: xxxx...xxxx
DEBUG - 2021/09/13 12:48:07 Headers: map[Accept-Encoding:[gzip] Content-Type:[application/json] Splitsdkmachineip:[x.x.x.x] Splitsdkmachinename:[ip-x-x-x-x] Splitsdkversion:[go-6.0.2]]
ERROR - 2021/09/13 12:48:07 Error requesting data to API: https://sdk.split.io/api/splitChanges?since=-1 Get "https://sdk.split.io/api/splitChanges?since=-1": dial tcp 151.101.3.9:443: connect: connection refused
ERROR - 2021/09/13 12:48:07 Error fetching split changes Get "https://sdk.split.io/api/splitChanges?since=-1": dial tcp 151.101.3.9:443: connect: connection refused
```
```bash
--set meshConfig.defaultConfig.holdApplicationUntilProxyStarts=true
```
```
admin   10 May 2019, 18:10:12  2019-05-10T17:10:12,445 ERROR [admin] [f0f338a964a0e3e1/07cfe07d08568096] [SplitClientImpl:256] - getTreatment: you passed "SPLIT NAME" that does not exist in this environment, please double check what Splits exist in the web console.
```
```
SplitFactory splitFactory = SplitFactoryBuilder.build("YOUR_API_KEY");
// Some code
boolean checkIfSplitExists(String splitName) {
  List<String> splitNames = splitFactory.manager().splitNames();
  for (int i = 0; i < splitNames.size(); i++) {
    if (splitNames.get(i).equals(splitName))
      return true;
  }
  return false;
}
```
```javascript
client.on(client.Event.SDK_READY, function() {
 var treatment = client.getTreatment("SPLIT_NAME");
 if (treatment == "on") {
   // insert code here to show on treatment
 } else if (treatment == "off") {
   // insert code here to show off treatment
 } else {
   // insert your control treatment code here
 }
});
```
```cpp
class SplitIO {
  constructor() {
    this.factory = splitio({
      core: {
        authorizationKey: 'xxxx',
        key: 'CUSTOMER_ID',
        trafficType: 'client'
      }
    });
    this.client = this.factory.client();
  }
}
mySplit = new SplitIO();
mySplit2 = new SplitIO();
mySplit3 = new SplitIO();
```
```cpp
class SplitIO {
  constructor() {
    this.factory = splitio({
      core: {
        authorizationKey: 'xxxx',
        key: 'CUSTOMER_ID',
        trafficType: 'client'
      }
    });
  }
  createClient(key, trafficType) {
    return this.factory.client(key, trafficType);
  }
}
mySplit = new SplitIO();
client1 = mySplit.createClient(myKey, myTrafficType);
client2 = mySplit.createClient(myKey2, myTrafficType2);
```
```
client.on(SplitEvent.SDK_READY, new SplitEventTask() {
  treatment = client.getTreatment("Split Name")
});
```
```java
public class SplitSDK {
  public SplitClient client;
  public static boolean isSDKReady=false;
  SplitSDK(String APIKey, Key userId, Context appContext) throws Exception {
    SplitClientConfig config = SplitClientConfig.builder()
        .build();
    try {
      SplitFactory splitFactory = SplitFactoryBuilder.build(APIKey, userId, config, appContext);
      this.client = splitFactory.client();
      this.client.on(SplitEvent.SDK_READY, new SplitEventTask() {
         @Override
         public void onPostExecutionView(SplitClient client) {
           SplitSDK.isSDKReady = true;
         }
       });
    } catch (Exception e) {
      System.out.print("Exception: " + e.getMessage());
    }
  }
}
```
```javascript
class SplitWrapper {
  var isSDKReady=false
  var client:SplitClient
  init(apiKey: String, key: Key) {
    let config = SplitClientConfig()
    let builder = DefaultSplitFactoryBuilder()
    let factory = builder.setApiKey(apiKey)
      .setKey(key)
      .setConfig(config)
      .build()
    self.client = factory!.client
    self.client.on(event: SplitEvent.sdkReady) {
      self.isSDKReady=true
    }
  }
}
```
```javascript
class SplitIO {
  constructor() {
    this.isSDKReady=false;
    this.factory = splitio({
      core: {
        authorizationKey: APIKEY,
        key: userKey,
        trafficType: userTrafficType
      },
      startup: {
        readyTimeout: 4
      },
    });
    this.client = this.factory.client();
    this.client.on(this.client.Event.SDK_READY, () => {
      this.isSDKReady=true;
    });
  }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page provides SDK validation rules and troubleshooting guidance for Harness Feature Management Experimentation \(FME\) SDKs. The validation reference explains expected input formats and error behaviors for SDK methods. The troubleshooting scenarios help resolve common SDK integration issues.

Harness FME SDKs have standardized validation for method inputs. If you encounter unexpected return values or behaviors, use the validation reference below to understand error messages and SDK responses.

**LEGACY HOSTNAME REFERENCES**

Some SDK endpoints still use legacy split.io hostnames \(sdk.split.io, events.split.io\) but are part of Harness FME infrastructure. This is expected behavior and does not indicate a configuration problem.