---
title: "net-sdk-reference"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/net-sdk-reference.md
depth: 5
in_degree: 3
out_degree: 8
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Make sure you read and understand:
- [Feature Flags Overview](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/overview.md)
- [Getting Started with Feature Flags](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/onboarding-guide.md)
- [Client-Side and Server-Side SDKs](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/client-side-and-server-side-sdks.md)
- [Communication Strategy Between SDKs and Harness Feature Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/communication-sdks-harness-feature-flags.md)

### VersionDirect link to heading(version)

Latest SDK version can be found on [GitHub Release Page](https://github.com/harness/ff-dotnet-server-sdk/releases)

If you are using an older version of the .NET Framework, it may not default the security protocol to TLS 1.2. For compatibility with this SDK, set the protocol to TLS 1.2 by using the following:

```
System.Net.ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12;
```
### RequirementsDirect link to heading(requirements)

To use this SDK, make sure you:
- Install [.NET Framework 4.8](https://dotnet.microsoft.com/en-us/download/dotnet-framework/net48) or newer, or [.Net 5.0.104](https://docs.microsoft.com/en-us/nuget/quickstart/install-and-use-a-package-using-the-dotnet-cli) or newer.

The library is packaged as multi-target and supports the netstandard 2.0 set of API's as well as net461 for older frameworks.\*
- [Download the SDK from our GitHub repository](https://github.com/harness/ff-dotnet-server-sdk)
- Create a .NET application, or [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) our [sample application](https://github.com/harness/ff-dotnet-server-sdk).
- [Create a Feature Flag on the Harness Platform](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-feature-flag.md). If you are following along with the SDK README sample code, make sure your flag is called `harnessappdemodarkmode`.
### Install the SDKDirect link to heading(install-the-sdk)

Install the SDK by using the `dotnet add package` command, for example:

To initialize the .NET SDK, you need to:
1. Add your Server SDK key to connect to your Harness Environment.
2. Add a Target that you want to Evaluate against a Feature Flag.
3. \(Optional\) Configure the SDK.
4. Complete the initialization with the SDK using the Server SDK Key, Target, and Configuration parameters you set.

#### Add the Server SDK KeyDirect link to heading(add-the-server-sdk-key)

To connect to the correct Environment that you set up on the Harness Platform, you need to add the Server SDK Key from that Environment. Input the Client SDK Key into the `sdkKey` parameter, for example:

#### Add a TargetDirect link to heading(add-a-target)

What is a Target?

Targets are used to control which users see which Variation of a Feature Flag, for example, if you want to do internal testing, you can enable the Flag for some users and not others. When creating a Target, you give it a name and a unique identifier. Often Targets are users but you can create a Target from anything that can be uniquely identified, such as an app or a machine.

For more information about Targets, go to [Targeting Users With Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-target-management/targeting-users-with-flags.md).

To add a Target, build it and pass in arguments for the following:

**Parameter**

**Description**

**Required?**

**Example**

Unique ID for the Target.Read **Regex requirements for Target names and identifiers** below for accepted characters.

`.Identifier("HT_1")`

Name for this Target. This does not have to be unique. **Note**: If you don’t provide a value, the name will be the same as the identifier.Read **Regex requirements for Target names and identifiers** below for accepted characters.

Optional**Note**: If you don't want to send a name, don't send the parameter. Sending an empty argument will cause an error.

`.Name("Harness_Target_1")`

`Attributes`

Additional data you can store for a Target, such as email addresses or location.

Optional

`.Attributes(new Dictionary<string, string>(){{"email", "demo@harness.io"}})`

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

When initializing the SDK, you also have the option of providing alternative configuration by using `Config.Builder()`.

You can configure the following base features of the SDK:

**Name**

**Default Value**

configUrl

`Configurl("https_//config.ff.harness.io/api/1.0".0")`

The URL used to fetch Feature Flag Evaluations. When using the Relay Proxy, change this to: `http://localhost`

`https://config.ff.harness.io/api/1.0`

eventUrl

`Eventurl("https_//events.ff.harness.io/api/1.0".0")`

The URL for posting metrics data to the Feature Flag service. When using the Relay Proxy, change this to: `http://localhost`

`https://events.ff.harness.io/api/1.0`

pollingInterval

`SetPollingInterval(60000)`

The interval **in milliseconds** that we poll for changes when you are using stream mode.

`60000` \(milliseconds\)

streamEnabled

`SetStreamEnabled(true)`

Set to `true` to enable streaming mode.Set to `false` to disable streaming mode.

`true`

analyticsEnabled

`SetAnalyticsEnabled(true)`

Set to `true` to enable analytics.Set to `false` to disable analytics.**Note**: When enabled, analytics data is posted every 60 seconds.

#### Complete the initializationDirect link to heading(complete-the-initialization)

To complete the initialization, create an instance of the `cfClient` and pass in the `apiKey` and `Config.Builder`, for example:

#### Sample of initializing the SDKDirect link to heading(sample-of-initializing-the-sdk)

### Evaluate a FlagDirect link to heading(evaluate-a-flag)

Evaluating a Flag is when the SDK processes all Flag rules and returns the correct Variation of that Flag for the Target you provide.

If a matching Flag can’t be found, or the SDK can’t remotely fetch Flags, the default value is returned.

There are different methods for the different Variation types and for each method you need to pass in:
- Identifier of the Flag you want to evaluate
- The Target object you want to evaluate against
- The default Variation

#### Evaluate a boolean VariationDirect link to heading(evaluate-a-boolean-variation)

#### Evaluate a number VariationDirect link to heading(evaluate-a-number-variation)

#### Evaluate a string VariationDirect link to heading(evaluate-a-string-variation)

#### Evaluate a JSON VariationDirect link to heading(evaluate-a-json-variation)

### Listen for eventsDirect link to heading(listen-for-events)

This method provides a way to listen to the different events that might be triggered by the SDK, indicating a specific change in the SDK.

### Test your app is connected to HarnessDirect link to heading(test-your-app-is-connected-to-harness)

When you receive a response showing the current status of your Feature Flag, go to the Harness Platform and toggle the Flag on and off. Then, check your app to verify if the Flag Variation displayed is updated with the Variation you toggled.

**NOTE**

The SDK must run for at least 60 seconds before it sends metrics. Please ensure metrics have not been disabled in the SDK.

### Close the SDK clientDirect link to heading(close-the-sdk-client)

In most applications, you won't need to close the SDK client.

However, you should close the SDK client if:
- Your application is about to terminate. Closing the client ensures that all associated resources are released.
- You have determined that you do not need to evaluate flags again in your application lifecycle.

**IMPORTANT**

The SDK does not evaluate flags after the client is closed.

### Additional optionsDirect link to heading(additional-options)

#### Develop on your local environmentDirect link to heading(develop-on-your-local-environment)

By default, you are connected to the Harness environment but you can use a local connector to develop in your local environment, for example:

#### Store flags offlineDirect link to heading(store-flags-offline)

You can store your last Flag configuration for the SDK to use if your application is offline or you have an asynchronous startup. For example:

If you don’t store your Flag configuration and your application is offline, the Flags will be evaluated based on the `defaultValue`.

#### Configure your loggerDirect link to heading(configure-your-logger)

### 1.2.x - Microsoft.Extensions.LoggingDirect link to heading(id-12x-microsoftextensionslogging)

With version 1.2.x and above you can use `Microsoft.Extensions.Logging` to provide an `ILoggerFactory` on the config builder. For example:

`dotnet add package Serilog.Extensions.Logging` `dotnet add package Serilog.Sinks.Console`

### 1.1.x - SerilogDirect link to heading(id-11x-serilog)

On older SDK versions you need to use Serilog as your logger for that SDK. To do this, add the Serilog package, for example:

`dotnet add package Serilog`

You can then configure the logger to write to the console with debug, for example:

#### Use the Relay ProxyDirect link to heading(use-the-relay-proxy)

When using your Feature Flag SDKs with a [Harness Relay Proxy](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/relay-proxy.md) you need to change the default ConfigURL and EventURL that we use. You can pass the URLs in when initializing the SDK, for example:

### Sample code for a .NET applicationDirect link to heading(sample-code-for-a-net-application)

Here is a sample code for integrating with the .NET SDK:

### TroubleshootingDirect link to heading(troubleshooting)

The SDK logs the following codes for certain lifecycle events, for example authentication, which can aid troubleshooting.

**Code**

**Log Level**

**1000**

Successfully initialized

Info

**1001**

Failed to initialize due to authentication error

Error

**1002**

Failed to initialize due to a missing or empty API key

**1003**

`WaitForInitialization` configuration option was provided and the SDK is waiting for initialization to finish

**2000**

Successfully authenticated

**2001**

Authentication failed with a non-recoverable error

**2002**

Authentication failed and is retrying

Warn

**2003**

Authentication failed and max retries have been exceeded

**3000**

SDK closing

**3001**

SDK closed successfully

**4000**

Polling service started

**4001**

Polling service stopped

**5000**

Streaming connected

**5001**

Streaming disconnected

**5002**

Streaming event received

Debug

**5003**

Streaming disconnected and is retrying to connect

**5004**

Streaming service stopped

**5005**

Stream is still retrying to connect after 4 attempts

**6000**

Evaluation was successful

**6001**

Evaluation failed and the default value was returned

**7000**

Metrics service has started

**7001**

Metrics service has stopped

**7002**

Metrics posting failed

**7003**

Metrics posting success

**7004**

Metrics max target size exceeded

**7007**

Metrics max evaluation size reached

| [Previous Java SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/integrate-feature-flag-with-java-sdk.md) | [Next Node.js SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/node-js-sdk-reference.md) |

Last updated 2 months ago

Was this helpful?
```bash
dotnet add package ff-dotnet-server-sdk --version 1.4.0
```
```
public static String apiKey = "YOUR_API_KEY";
```
```perl
Target target = Target.builder()
    .Name(".NET SDK Target 1")
    .Identifier("DotNetTarget1")
    .Attributes(new Dictionary<string, string>(){{"email", "demo@harness.io"}})
    .build();
```
```
CfClient.Instance.Initialize(apiKey, Config.Builder()
    .Configurl("https_//config.ff.harness.io/api/1.0".0")
    .Eventurl("https_//events.ff.harness.io/api/1.0".0")
    .SetPollingInterval(60)
    .SetStreamEnabled(true)
    .SetAnalyticsEnabled(true)
    .Build());
```
```
CfClient.Instance.Initialize(apiKey, Config.Builder().Build());
```
```
        public static String apiKey = Environment.GetEnvironmentVariable("FF_API_KEY");
        public static String flagName = Environment.GetEnvironmentVariable("FF_FLAG_NAME") is string v && v.Length > 0 ? v : "harnessappdemodarkmode";

        static void Main(string[] args)
        {

            // Create a feature flag client
            CfClient.Instance.Initialize(apiKey, Config.Builder().Build());
            CfClient.Instance.WaitForInitialization();

            // Create a target (different targets can get different results based on rules)
            Target target = Target.builder()
                            .Name("DotNetSDK") 
                            .Identifier("dotnetsdk")
                            .Attributes(new Dictionary<string, string>(){{"location", "emea"}})
                            .build();
```
```
public bool boolVariation(string key, dto.Target target, bool defaultValue)
```
```
public double numberVariation(string key, dto.Target target, double defaultValue)
```
```
public string stringVariation(string key, dto.Target target, string defaultValue)
```
```
public JObject jsonVariation(string key, dto.Target target, JObject defaultValue)
```
```javascript
client.InitializationCompleted += (sender, e) =>
{
  // fired when authentication is completed and recent configuration is fetched from server
  Console.WriteLine("Notification Initialization Completed");
};
client.EvaluationChanged += (sender, identifier) =>
{
  // Fired when flag value changes.
  Console.WriteLine($"Flag changed for {identifier}");
};
```
```
LocalConnector connector = new LocalConnector("local");
client = new CfClient(connector);
```
```
FileMapStore fileStore = new FileMapStore("Non-Freemium");
LocalConnector connector = new LocalConnector("local");
client = new CfClient(connector, Config.builder().store(fileStore).build()); 
```
```
var loggerFactory = new SerilogLoggerFactory(
    new LoggerConfiguration()
      .MinimumLevel.Verbose()
      .WriteTo.Console()
      .CreateLogger());

var config = Config.Builder()
    ...
    .LoggerFactory(loggerFactory)
    .Build();
```
```
// Logger
Log.Logger = new LoggerConfiguration()
    .MinimumLevel.Debug()
    .WriteTo.Console()
    .CreateLogger();
```
```
CfClient.Instance.Initialize(apikey, Config.Builder()
            .Configurl("http_//localhost".html)
            .Eventurl("http_//localhost".html)
            .Build());
```
```csharp
using System;
using System.Collections.Generic;
using io.harness.cfsdk.client.dto;
using io.harness.cfsdk.client.api;
using System.Threading;

namespace getting_started
{
    class Program
    {

            // Create a feature flag client
            CfClient.Instance.Initialize(apiKey, Config.Builder().Build());
            CfClient.Instance.WaitForInitialization();
            
            // Create a target (different targets can get different results based on rules)

            Target target = Target.builder()
                            .Name("Harness_Target_1") 
                            .Identifier("HT_1")
                            .Attributes(new Dictionary<string, string>(){{"email", "demo@harness.io"}})
                            .build();

            // Loop forever reporting the state of the flag
            while (true)
            {
                bool resultBool = CfClient.Instance.boolVariation(flagName, target, false);
                Console.WriteLine("Flag variation " + resultBool);
                Thread.Sleep(10 * 1000);
            }
        }
    }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In Version 1.1.4 of the .NET SDK, the package name for installing the SDK changed from **ff-netF48-server-sdk** to **ff-dotnet-server-sdk**. To use this version, make sure you remove the old package name and use the new one. You can do this by using the following commands: **Remove the old package**
`dotnet remove package ff-netF48-server-sdk`
**Add the new package**`dotnet add package ff-dotnet-server-sdk`

This topic describes how to use the Harness Feature Flags .NET SDK for your .Net application.

For getting started quickly, you can use our [sample code from the .NET SDK README](https://github.com/harness/ff-dotnet-server-sdk). You can also [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) and run a sample application from the [.NET SDK GitHub Repository.](https://github.com/harness/ff-dotnet-server-sdk)