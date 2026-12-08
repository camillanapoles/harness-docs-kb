---
title: "xamarin-sdk-reference"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/client-sdks/xamarin-sdk-reference.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
### Before You BeginDirect link to heading(before-you-begin)

Make sure you read and understand the following:
- [Feature Flags Overview](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/overview.md)
- [Getting Started with Feature Flags](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/onboarding-guide.md)
- [Client-Side and Server-Side SDKs](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/client-side-and-server-side-sdks.md)
- [Communication Strategy Between SDKs and Harness Feature Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/communication-sdks-harness-feature-flags.md)

### VersionDirect link to heading(version)

Latest SDK version can be found on [GitHub Release Page](https://github.com/harness/ff-xamarin-client-sdk/releases)

### PrerequisitesDirect link to heading(prerequisites)
- [Download the SDK from our GitHub repository](https://github.com/harness/ff-xamarin-client-sdk)
- Create a Xamarin application, or [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) our [sample application](https://github.com/harness/ff-xamarin-client-sample).
- [Create a Feature Flag on the Harness Platform](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-feature-flag.md). If you are following along with the SDK README sample code, make sure your flag is called `harnessappdemodarkmode`.
### Xamarin for AndroidDirect link to heading(xamarin-for-android)

The Xamarin SDK uses a Harness binding library in a NuGet package for Android.

#### Install the SDKDirect link to heading(install-the-sdk)

To use this SDK for Android, you must provide Google GSON bindings, for example:

Then, install the SDK package in your application, for example:

#### Initialize the SDKDirect link to heading(initialize-the-sdk)

To initialize the Xamarin Android SDK, you need to:
1. Add your Client SDK key to connect to your Harness Environment.
2. Add a Target that you want to Evaluate against a Feature Flag.
3. \(Optional\) Configure the SDK options.
4. Complete the initialization with the SDK using the Listener, Client SDK Key, Target, and Configuration parameters you set.

For example:

**Evaluate a Flag**

Evaluating a Flag is when the SDK processes all Flag rules and returns the correct Variation of that Flag for the Target you provide.

If a matching Flag can’t be found, or the SDK can’t remotely fetch flags, the default value is returned.

There are different methods for the different Variation types and for each method you need to pass in:
- Identifier of the Flag you want to evaluate
- The default Variation

There are different methods for the different Flag Variation types:
- Boolean Variation
- Number Variation
- String Variation
- JSON Variation

#### Listen for eventsDirect link to heading(listen-for-events)

#### Test your app is connected to HarnessDirect link to heading(test-your-app-is-connected-to-harness)

When you receive a response showing the current status of your Feature Flag, go to the Harness Platform and toggle the Flag on and off. Then, check your app to verify if the Flag Variation displayed is updated with the Variation you toggled.

The SDK must run for at least 60 seconds before it sends metrics. Please ensure metrics have not been disabled in the SDK.

### Close the SDK clientDirect link to heading(close-the-sdk-client)

In most applications, you won't need to close the SDK client.

However, you should close the SDK client if:
- Your application is about to terminate. Closing the client ensures that all associated resources are released.
- You have determined that you do not need to evaluate flags again in your application lifecycle.

**IMPORTANT**

The SDK does not evaluate flags after the client is closed.

### Xamarin for iOSDirect link to heading(xamarin-for-ios)

The Xamarin SDK uses a Harness binding library in a NuGet package for iOS.

#### Install the SDKDirect link to heading(install-the-sdk-1)

Install the SDK package in your application, for example:

#### Initialize the SDKDirect link to heading(initialize-the-sdk-1)

#### Evaluate a FlagDirect link to heading(evaluate-a-flag)

There are different methods for the different Variation types:

#### Listen for eventsDirect link to heading(listen-for-events-1)

#### Test your app is connected to HarnessDirect link to heading(test-your-app-is-connected-to-harness-1)

| [Previous React Native SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/client-sdks/react-native-sdk-reference.md) | [Next React Client SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/client-sdks/react-client.md) |

Last updated 2 months ago

Was this helpful?
```bash
Install-Package GoogleGson -Version 2.8.5
```
```bash
Install-Package ff-android-xamarin-client-sdk -Version 0.5.4
```
```
CfConfiguration configuration = new CfConfiguration.Builder()
    .EnableStream(true)
    .EnableAnalytics(true)
    .Build();

  Target target = new Target()
    .InvokeName(account)
    .InvokeIdentifier(account);

   // Initialize authentication. Update API_KEY with your key.
   // Listener object should implement IAuthCallback interface:
  CfClient.Instance.Initialize(this.context, API_KEY, configuration, target, listener);
```
```
bool flag1 = CfClient.Instance.BoolVariation("flag1", false);
```
```csharp
using System;
using System.Linq;
using IO.Harness.Cfsdk.Cloud.Events;
using IO.Harness.Cfsdk.Cloud.Model;
using IO.Harness.Cfsdk.Cloud.Oksse;
using IO.Harness.Cfsdk.Cloud.Oksse.Model;
using Java.Interop;
using Java.Util;
using IO.Harness.Cfsdk;

public class CfListener : Java.Lang.Object, IAuthCallback, IEventsListener
{

  public CfListener()
  {
     // Subscribe on getting events from native Android library
    CfClient.Instance.RegisterEventsListener(this);
  }
  public void AuthorizationSuccess(AuthInfo p0, AuthResult p1)
  {
    // p1.Success contains status of authorization
    // In case of error p1.Error contains error message
  }
  public void OnEventReceived(StatusEvent p0)
  {
    var eventType = p0.EventType;
    if(StatusEvent.EVENT_TYPE.SseStart == eventType)
    {
      // Stream started
    }
    else if( StatusEvent.EVENT_TYPE.SseEnd == eventType)
    {
      // Stream Ended
    }
    else if (StatusEvent.EVENT_TYPE.EvaluationChange == eventType)
    {
      Java.Lang.Object payload = p0.ExtractPayload();
      var ev = payload as IO.Harness.Cfsdk.Cloud.Core.Model.Evaluation;
      // Flag changed event
    }
    else if (StatusEvent.EVENT_TYPE.EvaluationReload == eventType)
    {
      Java.Lang.Object payload = p0.ExtractPayload();

      var t = payload.JavaCast<ArrayList>();
      var arr = t.ToEnumerable<IO.Harness.Cfsdk.Cloud.Core.Model.Evaluation>().ToArray();

      // Each pulling interval we will receive array of available flags.

    }
  }
}
```
```bash
Install-Package ff-ios-xamarin-client-sdk -Version 0.5.1
```
```
// Create configuration:
  var config = new CfConfigurationProxy
  {
    StreamEnabled = true,
    AnalyticsEnabled = true
  };

  // Set selected identifier:
  var target = new CfTargetProxy
  {
    Identifier = "target_identifier",
    Name = "target_name"
  };

  // Initialize authentication. Update API_KEY with your key:
  CfClientProxy.Shared.InitializeWithApiKey(API_KEY, config, target);
```
```csharp
using System;
using ff_ios_client_sdk_proxy;

public class CfListener : CfClientDelegate
{

  public CfListener()
  {
    // Subscribe on getting events from native iOS library
    CfClientProxy.Shared.Delegate = this;
  }
  // Received in case of error
  public override void OnErrorWithError(CfErrorProxy error){}

  // Contains array with flags received each pooling interval
  public override void OnPollingEventReceivedWithEvaluations(CxEvaluation[] evaluations){}

  // Event when flag value is changed
  public override void OnStreamEventReceivedWithEvaluation(CxEvaluation evaluation){}

  // Message received from library event
  public override void OnMessageReceivedWithMessage(CxMessage message){}

  // On Stream opened event
  public override void OnStreamOpened() {}

  // On Stream closed event
  public override void OnStreamCompleted() {}
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**NOTE**

This SDK is not currently supported on Harness Self-Managed Enterprise Edition \(on premises\).

This topic describes how to use the Harness Feature Flags SDK for your Xamarin application. You can use the Xamarin SDK for Android and iOS.

For getting started quickly, you can [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) and run a sample application from the [Xamarin Client Sample GitHub Repository](https://github.com/harness/ff-xamarin-client-sample).