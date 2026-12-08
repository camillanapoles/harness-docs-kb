---
title: "apex-sdk-reference"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/apex-sdk-reference.md
depth: 5
in_degree: 3
out_degree: 7
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Make sure you read and understand:
- [Feature Flags Overview](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/overview.md)
- [Getting Started with Feature Flags](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/onboarding-guide.md)
- [Client-Side and Server-Side SDKs](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/client-side-and-server-side-sdks.md)
- [Communication Strategy Between SDKs and Harness Feature Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/communication-sdks-harness-feature-flags.md)

### VersionDirect link to heading(version)

Latest SDK version can be found on [GitHub Release Page](https://github.com/harness/ff-apex-server-sdk/releases)

### RequirementsDirect link to heading(requirements)

To use this SDK, make sure you:
- Install [SalesForce SFDX cli](https://developer.salesforce.com/tools/sfdxcli).
- [Download the SDK from our GitHub repository](https://github.com/harness/ff-apex-server-sdk)
- Create an Apex application, or [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) our [sample application](https://github.com/harness/ff-apex-server-sample).
- [Create a Feature Flag on the Harness Platform](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-feature-flag.md). If you are following along with the SDK README sample code, make sure your flag is called harnessappdemodarkmode.
### Install the SDKDirect link to heading(install-the-sdk)

Install the SDK by running the following command:

`$> sfdx force:source:deploy --targetusername='YOUR TARGET ORG' --sourcepath='force-app'`

### Initialize the SDKDirect link to heading(initialize-the-sdk)

To initialize the Apex SDK, you need to:
1. Add your Server SDK key to connect to your Harness Environment.
2. Add a Target that you want to Evaluate against a Feature Flag.
3. \(Optional\) Configure the SDK.
4. Complete the initialization with the SDK using the Server SDK Key, Target, and Configuration parameters you set.

#### Add the Server SDK KeyDirect link to heading(add-the-server-sdk-key)

To connect to the correct Environment that you set up on the Harness Platform, you need to add the Server SDK Key from that Environment. Input the Server SDK Key, for example:

`FFClient client = new FFClient('Your SDK Key', target, config);`

#### Add a TargetDirect link to heading(add-a-target)

What is a Target?

Targets are used to control which users see which Variation of a Feature Flag, for example, if you want to do internal testing, you can enable the Flag for some users and not others. When creating a Target, you give it a name and a unique identifier. Often Targets are users but you can create a Target from anything that can be uniquely identified, such as an app or a machine.

For more information about Targets, go to [Targeting Users With Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-target-management/targeting-users-with-flags.md).

To create a Target, pass in arguments for the following:

**Parameter**

**Description**

**Required?**

**Example**

Unique ID for the Target

`.identifier('Harness')`

Name

Name for this Target. This does not have to be unique. Note: If you don’t provide a value, Harness uses the ID as the name.

Optional

`.name('Harness')`

Regex requirements for target names and identifiers

**Identifier**

Regex: `^[A-Za-z0-9.@_-]*$`
Must consist of only alphabetical characters, numbers, and the following symbols:
. \(period\)
@ \(at sign\)
-\(dash\)
\_ \(underscore\)

For example:

`FFTarget target = FFTarget.builder().identifier('Harness').name('Harness').build();`

#### Configure the SDKDirect link to heading(configure-the-sdk)

When initializing the SDK, you also have the option of providing alternative configurations by using FFConfig.Builder\(\).

You can configure the following base features of the SDK:

Default value

baseURL

The URL used to fetch Feature Flag Evaluations. When using the Relay Proxy, change this to: http://localhost

`https://config.ff.harness.io/api/1.0`

evalExpireAfter

The time \(in seconds\) that evaluations expire. The minimum allowed is 300 seconds.

`300`

evalExpireAuth

The time \(in seconds\) that re-authentication occurs. The minimum allowed is 300 seconds.

cache

The details of your cache. You must set the namespace and partition.

No default - you must set the namespace and partition.

**Complete the initialization**

To complete the initialization, create an instance of the FFClient and pass in the sdkKey, target data, and any configuration options you want to include, for example:

**Sample of initializing the SDK**

### Evaluating a flagDirect link to heading(evaluating-a-flag)

Evaluating a Flag is when the SDK processes all Flag rules and returns the correct Variation of that Flag for the Target you provide.

If a matching Flag can’t be found, or the SDK can’t remotely fetch flags, the default value is returned.

There are different methods for the different Variation types and for each method you need to pass in:
- Identifier of the Flag you want to evaluate
- The Target object you want to evaluate against
- The default Variation

### Test your app is connected to HarnessDirect link to heading(test-your-app-is-connected-to-harness)

When you receive a response showing the current status of your Feature Flag, go to the Harness Platform and toggle the Flag on and off. Then, check your app to verify if the Flag Variation displayed is updated with the Variation you toggled.

The SDK must run for at least 60 seconds before it sends metrics. Please ensure metrics have not been disabled in the SDK.

### Close the SDK clientDirect link to heading(close-the-sdk-client)

In most applications, you won't need to close the SDK client.

However, you should close the SDK client if:
- Your application is about to terminate. Closing the client ensures that all associated resources are released.
- You have determined that you do not need to evaluate flags again in your application lifecycle.

**IMPORTANT**

The SDK does not evaluate flags after the client is closed.

### Sample code for an Apex applicationDirect link to heading(sample-code-for-an-apex-application)

| [Previous Server SDK Guides](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks.md) | [Next Erlang SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/erlang-sdk-reference.md) |

Last updated 2 months ago

Was this helpful?
```
// set cache Namespace and Partition
FFOrgCache cache = new FFOrgCache('local', 'basic');
FFConfig config = new FFConfig.builder().cache(cache).build();
```
```
// Set flagKey to the feature flag key you want to evaluate.
String flag = 'harnessappdemodarkmode';

// Set up the target properties.
FFTarget target = FFTarget.builder().identifier('Harness').name('Harness').build();
FFClient client = new FFClient('Your SDK Key', target, config);
```
```
// Bool evaluation
Boolean value = client.evaluate(flag, false);
System.debug('Feature flag ' + flag + ' is '+ value + ' for this user');
```
```
// Set flagKey to the feature flag key you want to evaluate.
String flag = 'harnessappdemodarkmode';
 
// set cache Namespace and Partition
FFOrgCache cache = new FFOrgCache('local', 'basic');
FFConfig config = new FFConfig.builder().baseUrl(“harness url”).evalExpireAfter(300).authExpireAfter(60*60*24).cache(cache).build();
 
// Set up the target properties.
FFTarget target = FFTarget.builder().identifier('HT_1').name('Harness_Target_1').build();
 
FFClient client = new FFClient('Your SDK Key', target, config);
 
// Bool evaluation
Boolean value = client.evaluate(flag, false);
System.debug('Feature flag ' + flag + ' is '+ value + ' for this user');
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**NOTE**

This SDK is not currently supported on Harness Self-Managed Enterprise Edition \(on premises\).

This SDK is currently in beta. This topic describes how to use the Harness Feature Flags Apex SDK for your Apex application.

For getting started quickly, you can use our [sample code from the Apex SDK README](https://github.com/harness/ff-apex-server-sdk/blob/main/README.md). You can also [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) and run a [sample application](https://github.com/harness/ff-apex-server-sample) from the [Apex SDK GitHub Repository.](https://github.com/harness/ff-apex-server-sdk)