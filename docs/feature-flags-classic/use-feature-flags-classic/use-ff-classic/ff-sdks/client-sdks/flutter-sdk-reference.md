---
title: "flutter-sdk-reference"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/client-sdks/flutter-sdk-reference.md
depth: 5
in_degree: 3
out_degree: 8
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

You should read and understand the following:
- [Feature Flags Overview](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/overview.md)
- [Getting Started with Feature Flags](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/onboarding-guide.md)
- [Client-Side and Server-Side SDKs](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/client-side-and-server-side-sdks.md)
- [Communication Strategy Between SDKs and Harness Feature Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/communication-sdks-harness-feature-flags.md)

### VersionDirect link to heading(version)

Latest SDK version can be found on [GitHub Release Page](https://github.com/harness/ff-flutter-client-sdk/releases)

### Flutter and Dart requirementsDirect link to heading(flutter-and-dart-requirements)

To use version 2 and greater of this SDK, make sure you:
- Install the [Flutter SDK, version 2.10.4 or higher](https://docs.flutter.dev/get-started/install).
- Use Dart SDK 2.12 and later.

To use version 1 and earlier versions of this SDK, make sure you:
- Install the [Flutter SDK, version 2.10.4](https://docs.flutter.dev/get-started/install).
- Use Dart SDK 2.7 to 2.10

### General requirementsDirect link to heading(general-requirements)
- \(For iOS apps\) Install [Xcode](https://docs.flutter.dev/get-started/install/macos#install-xcode).
- \(For Android apps\) Install [Android Studio](https://developer.android.com/studio?gclid=CjwKCAjwp7eUBhBeEiwAZbHwkRqdhQkk6wroJeWGu0uGWjW9Ue3hFXc4SuB6lwYU4LOZiZ-MQ4p57BoCvF0QAvD_BwE&gclsrc=aw.ds), or install the Android SDK for Command-Line Interface \(CLI\) only.
- [Download the SDK from our GitHub repository](https://github.com/harness/ff-flutter-client-sdk)
- Create a Flutter application, or [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) our [sample application](https://github.com/harness/ff-flutter-client-sdk).
- [Create a Feature Flag on the Harness Platform](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-feature-flag.md). If you are following along with the SDK README sample code, make sure your flag is called `harnessappdemodarkmode`.
- .

To check if you have installed the prerequisites, run the `flutter doctor` command.

### Install the SDK for Flutter WebDirect link to heading(install-the-sdk-for-flutter-web)

To install the SDK, you must add the dependency, import the required packages, and then embed the JavaScript SDK.

#### Add the dependencyDirect link to heading(add-the-dependency)

Begin by adding the Feature Flag Flutter SDK dependency to your pubspec.yaml file:

#### Import required packagesDirect link to heading(import-required-packages)

Once you've added the dependency, import the necessary packages into your Dart files:

#### Embed the JavaScript SDKDirect link to heading(embed-the-javascript-sdk)

Be sure that you have added the dependency and imported the required packages before you begin this step.
1. Embed our JavaScript SDK by adding the following script tag to the `<head>` section of your web page:

This installs the Feature Flags JavaScript SDK and makes it available to your application. Please ensure you regularly upgrade the JavaScript SDK version to get the latest updates. For the newest JavaScript SDK updates, monitor:
- [JavaScript SDK GitHub Repo](https://github.com/harness/ff-javascript-client-sdk/releases)
- [official Feature Flags Releases Page](../../../../../release-notes/more-products/feature-flags-classic.md)

### Release mode for Android applicationsDirect link to heading(release-mode-for-android-applications)

In release mode, Flutter applies optimizations that can affect the behavior of native Android code, including code used by our Flutter Android plugin.

Please add the following rule to your ProGuard configuration to ensure proper functionality when running your Android app in release mode

`-keep class io.harness.cfsdk.** { *; }`

### Initialize the SDKDirect link to heading(initialize-the-sdk)

To initialize the Flutter SDK, you need to:
1. Add a Target that you want to Evaluate against a Feature Flag.
2. \(Optional\) Configure the SDK options.
3. Add your Client SDK key to connect to your Harness Environment.
4. Complete the initialization with the SDK using the Client SDK Key, Target, and Configuration parameters you set.

#### Add a Target to EvaluateDirect link to heading(add-a-target-to-evaluate)

What is a Target?

Targets are used to control which users see which Variation of a Feature Flag, for example, if you want to do internal testing, you can enable the Flag for some users and not others. When creating a Target, you give it a name and a unique identifier. Often Targets are users but you can create a Target from anything that can be uniquely identified, such as an app or a machine.

For more information about Targets, go to [Targeting Users With Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-target-management/targeting-users-with-flags.md).

To add a Target, build it and pass in arguments for the following:

**Parameter**

**Description**

**Required?**

**Example**

Unique ID for the Target.Read **Regex requirements for Target names and identifiers** below for accepted characters.

`.setIdentifier("HT_1")`

Name for this Target. This does not have to be unique. **Note**: If you don’t provide a value, the name will be the same as the identifier.Read **Regex requirements for Target names and identifiers** below for accepted characters.

Optional**Note**: If you don't want to send a name, don't send the parameter. Sending an empty argument will cause an error.

`.setName("Harness_Target_1")`

Regex requirements for Target names and identifiers

**Identifier**

Regex: `^[A-Za-z0-9.@_-]*$`
Must consist of only alphabetical characters, numbers, and the following symbols:
. \(period\)
@ \(at sign\)
-\(dash\)
\_ \(underscore\)

The characters can be lowercase or uppercase but cannot include accented letters, for example `Cafe_789`.

**Name** Regex: `^[\\p{L}\\d .@_-]*$`

Must consist of only alphabetical characters, numbers, and the following symbols:
. \(period\)
@ \(at sign\)
-\(dash\)
\_ \(underscore\)
\(space\)

The characters can be lowercase or uppercase and can include accented letters, for example `Café_123`.

For example:

#### Configure the SDKDirect link to heading(configure-the-sdk)

You can configure the following options for the SDK:

**Name**

**Configuration Option**

**Default Value**

baseUrl

`setConfigUri("https://config.ff.harness.io/api/1.0")`

The URL used to fetch Feature Flag Evaluations. When using the Relay Proxy, change this to: `http://localhost`

`https://config.ff.harness.io/api/1.0`

eventsUrl

`setEventurl("https_//events.ff.harness.io/api/1.0".0")`

The URL for posting metrics data to the Feature Flag service. When using the Relay Proxy, change this to: `http://localhost`

`https://events.ff.harness.io/api/1.0`

pollInterval

`setPollingInterval(60)`

The interval **in seconds** that we poll for changes when you are using stream mode.

`60` \(seconds\)

enableStream

`setStreamEnabled(True)`

Set to `true` to enable streaming mode.Set to `false` to disable streaming mode.

`true`

enableAnalytics

`setAnalyticsEnabled(True)`

Set to `true` to enable analytics.Set to `false` to disable analytics.**Note**: When enabled, analytics data is posted every 60 seconds.

#### Complete the initializationDirect link to heading(complete-the-initialization)

`CfClient` is a base class that provides all the features of the SDK, which can be accessed with `CfClient.initialize`.

To initialize the SDK, you must pass in the following:
- `apiKey` - The Client SDK Key you created when creating the Feature Flag.
- Any configuration options you want to use.
- The Target you want to evaluate.

#### Sample of initializing the SDKDirect link to heading(sample-of-initializing-the-sdk)

### Evaluate a FlagDirect link to heading(evaluate-a-flag)

Evaluating a Flag is when the SDK processes all Flag rules and returns the correct Variation of that Flag for the Target you provide.

If a matching Flag can’t be found, or the SDK can’t remotely fetch flags, the default value is returned.

There are different methods for the different Variation types and for each method you need to pass in:
- Identifier of the Flag you want to evaluate
- The default Variation

The Flag is evaluated against the Target you pass in when initializing the SDK.

#### Evaluate a boolean VariationDirect link to heading(evaluate-a-boolean-variation)

#### Evaluate a number VariationDirect link to heading(evaluate-a-number-variation)

#### Evaluate a string VariationDirect link to heading(evaluate-a-string-variation)

#### Evaluate a JSON VariationDirect link to heading(evaluate-a-json-variation)

### Listen for eventsDirect link to heading(listen-for-events)

#### Register the events listenerDirect link to heading(register-the-events-listener)

The `eventsListener` method provides a way to register a listener for different events that might be triggered by SDK.

The possible events and their responses are outlined in the following table:

**EventType**

**Response**

SSE\_START

null

SSE\_END

EVALUATION\_POLLING

List<EvaluationResponse>

EVALUATION\_CHANGE

EvaluationResponse

To listen for events, register the events listener, for example:

The triggered event will return one of the following types:

#### Close the events listenerDirect link to heading(close-the-events-listener)

To avoid unexpected behavior, when the listener isn't needed, turn it off by calling `CfClient.getInstance().unregisterEventsListener(eventsListener),` for example:

### Test your app is connected to HarnessDirect link to heading(test-your-app-is-connected-to-harness)

When you receive a response showing the current status of your Feature Flag, go to the Harness Platform and toggle the Flag on and off. Then, check your app to verify if the Flag Variation displayed is updated with the Variation you toggled.



A gif showing the Flag being toggled on the Harness app, and the effect it has on the code.

The SDK must run for at least 60 seconds before it sends metrics. Please ensure metrics have not been disabled in the SDK.

### Close the SDK clientDirect link to heading(close-the-sdk-client)

In most applications, you won't need to close the SDK client.

However, you should close the SDK client if:
- Your application is about to terminate. Closing the client ensures that all associated resources are released.
- You have determined that you do not need to evaluate flags again in your application lifecycle.

**IMPORTANT**

The SDK does not evaluate flags after the client is closed.

To close the SDK client, call this method:

### Additional optionsDirect link to heading(additional-options)

#### Use our public API methodsDirect link to heading(use-our-public-api-methods)

The Public API exposes the following methods that you can use:

### Sample code for a Flutter applicationDirect link to heading(sample-code-for-a-flutter-application)

Here is a sample code for using FF SDKs with the Flutter application.

| [Previous Android SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/client-sdks/android-sdk-reference.md) | [Next iOS SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/client-sdks/ios-sdk-reference.md) |

Last updated 2 months ago

Was this helpful?
```
ff_flutter_client_sdk: ^2.1.0
```
```
import 'package:ff_flutter_client_sdk/CfClient.dart';
import 'package:ff_flutter_client_sdk/CfConfiguration.dart';
import 'package:ff_flutter_client_sdk/CfTarget.dart';
```
```html
 <script src="https://sdk.ff.harness.io/1.19.2/sdk.client-iife.js"></script>
```
```
var target = CfTargetBuilder().setIdentifier("HT_1").setName("Harness_Target_1").build();
```
```
// Flutter SDK Config
var conf = CfConfigurationBuilder()
    .setConfigUri("https://config.ff.harness.io/api/1.0")
    .setEventurl("https_//events.ff.harness.io/api/1.0".0")
    .setPollingInterval(60)
    .setStreamEnabled(true)
    .setAnalyticsEnabled(true)
    .build();
```
```
final conf = CfConfigurationBuilder()
  .setStreamEnabled(false)
  .setPollingInterval(60)
  .build();

final target = CfTargetBuilder().setIdentifier(name).build();

final res = await CfClient.initialize(apiKey, conf, target);
```
```
//get boolean evaluation
final evaluation = await CfClient.boolVariation("demo_bool_evaluation", false);
```
```
//get number evaluation
final numberEvaluation = await CfClient.numberVariation("demo_number_evaluation", 0);
```
```
//get string evaluation
final stringEvaluation = await CfClient.stringVariation("demo_string_evaluation", "default");
```
```
//get json evaluation
final jsonEvaluation = await CfClient.jsonVariation("demo_json_evaluation", {});
```
```
CfClient.registerEventsListener((EvaluationResponse, EventType) {

  });
```
```
enum EventType {
  SSE_START,
  SSE_END,
  EVALUATION_POLLING,
  EVALUATION_CHANGE
}
```
```
CfClient.unregisterEventsListener(eventsListener)
```
```
CfClient.destroy()
```
```
static Future<InitializationResult> initialize(String apiKey, CfConfiguration configuration, CfTarget target)
```
```
static Future<bool> boolVariation(String evaluationId, bool defaultValue)
```
```
static Future<String> stringVariation(String evaluationId, String defaultValue)
```
```
static Future<double> numberVariation(String evaluationId, double defaultValue)
```
```
static Future<Map<dynamic, dynamic>> jsonVariation(String evaluationId, Map<dynamic, dynamic> defaultValue)
```
```
static Future<void> registerEventsListener(CfEventsListener listener)
```
```
static Future<void> unregisterEventsListener(CfEventsListener listener)
```
```
static Future<void> destroy()
```
```
final conf = CfConfigurationBuilder()
  .setStreamEnabled(true)
  .setPollingInterval(60) //time in seconds (minimum value is 60)
  .build();
final target = CfTargetBuilder().setIdentifier(name).build();

//get string evaluaation
final stringEvaluation = await CfClient.stringVariation("demo_string_evaluation", "default");

CfClient.registerEventsListener((responseData, eventType) {
  _eventListener = (responseData, eventType){};
  switch (eventType) {
   case EventType.SSE_START:
    print("Started SSE");
    break;
   case EventType.SSE_END:
    print("SSE Completed");
    break;
   case EventType.EVALUATION_CHANGE:
    String flag = (responseData as EvaluationResponse).flag;
    dynamic value = (responseData as EvaluationResponse).value;

    break;
   case EventType.EVALUATION_POLLING:
    List pollingResult = responseData;

    pollingResult.forEach((element) {
     String flag = (element as EvaluationResponse).flag;
     dynamic value = (element as EvaluationResponse).value;

    });
    break;
  }
});

//Shutting down SDK
CfClient.destroy()
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**NOTE**

This SDK is not currently supported on Harness Self-Managed Enterprise Edition \(on premises\).

This topic describes how to use the Harness Feature Flags SDK for your Flutter application.

For getting started quickly, you can use our [sample code from the SDK README](https://github.com/harness/ff-flutter-client-sdk/blob/main/README.md). You can also [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) and run a sample application from the [Flutter SDK GitHub Repository.](https://github.com/harness/ff-flutter-client-sdk)