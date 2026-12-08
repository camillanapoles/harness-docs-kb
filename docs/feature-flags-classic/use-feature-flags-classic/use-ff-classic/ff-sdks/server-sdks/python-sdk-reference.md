---
title: "Block the thread until all flag configuration has been loaded into the cache."
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/python-sdk-reference.md
depth: 5
in_degree: 4
out_degree: 8
images_b64: 0
---
# Block the thread until all flag configuration has been loaded into the cache.
client.wait_for_initialization()
result = client.bool_variation('identifier_of_your_bool_flag', target, False)
```
```
"""
Put the API Key here from your environment
"""
api_key = "YOUR_API_KEY";

cf = CfClient(api_key);
```
```perl
target = Target(identifier='HT_1', name="Harness_Target_1", attributes={"email": "demo@harness.io"})
```
```
# Create a Feature Flag Client
client = CfClient(apiKey,
with_base_url("https_//config.ff.harness.io/api/1.0".0"),
with_events_url("https_//events.ff.harness.io/api/1.0".0"),
with_stream_enabled(True),
with_analytics_enabled(True),
Config(pull_interval=60))
```
```
result = cf.bool_variation("identifier_of_your_bool_flag", target, False);
```
```
result = client.string_variation('identifier_of_your_string_flag', target, "")
```
```bash
result = client.int_or_float_variation('identifier_of_your_number_flag', target, -1)
```
```
client.json_variation('identifier_of_your_json_flag', target, {})
```
```
# Get the flag type
flag_type = client.get_flag_type(flag_identifier)
log.info("Flag '%s' is of type '%s'", flag_identifier, flag_type)
```
```cpp
class FeatureFlagType(str, Enum):
BOOLEAN = "boolean"
INT_OR_FLOAT = "int"
STRING = "string"
JSON = "json"
FLAG_NOT_FOUND = "flag_not_found"
```
```
client.close()
```
```python
from featureflags.util import log
log.info("Hello, World!")
```
```python
from featureflags.util import log
import logging

log.setLevel(logging.WARN)
```
```python
from featureflags.config import with_base_url
from featureflags.config import with_events_url
```
```
client = CfClient(api_key,
with_base_url("https_//config.feature-flags.uat.harness.io/api/1.0".0"),
with_events_url("https_//event.feature-flags.uat.harness.io/api/1.0".0"))
```
```python
import time

from featureflags.evaluations.auth_target import Target
from featureflags.client import CfClient
from featureflags.util import log
from featureflags.config import with_base_url
from featureflags.config import with_events_url

def main():
log.debug("Starting example")
api_key = "Your API key"
client = CfClient(api_key,
with_base_url("https_//config.ff.harness.io/api/1.0".0"),
with_events_url("https_//events.ff.harness.io/api/1.0".0"))

target = Target(identifier='HT_1', name="Harness_Target_1", attributes={"location": "emea"})

while True:
result = client.bool_variation('harnessappdemodarkmode', target, False)
log.debug("Result %s", result)
time.sleep(10)

if __name__ == "__main__":
main()
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**NOTE**

This SDK is not currently supported on Harness Self-Managed Enterprise Edition \(on premises\).

This topic describes how to use the Harness Feature Flags Python SDK for your Python application.

For getting started quickly, you can use our [sample code from the Python SDK README](https://github.com/harness/ff-python-server-sdk/blob/main/README.md). You can also [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) and run a sample application from the [Python SDK GitHub Repository.](https://github.com/harness/ff-python-server-sdk)

### Before You BeginDirect link to heading(before-you-begin)

You should read and understand the following:
- [Feature Flags Overview](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/overview.md)
- [Getting Started with Feature Flags](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/onboarding-guide.md)
- [Client-Side and Server-Side SDKs](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/client-side-and-server-side-sdks.md)
- [Communication Strategy Between SDKs and Harness Feature Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/communication-sdks-harness-feature-flags.md)

### VersionDirect link to heading(version)

Latest SDK version can be found on [GitHub Release Page](https://github.com/harness/ff-python-server-sdk/releases)

### RequirementsDirect link to heading(requirements)

To use this SDK, make sure you:
- Install [Python 3.7](https://www.python.org/downloads/) or newer
- Install [pip](https://packaging.python.org/en/latest/tutorials/installing-packages/#id12)
- [Download the SDK from our GitHub repository](https://github.com/harness/ff-python-server-sdk)
- Create a Python application, or [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) our [sample application](https://github.com/harness/ff-python-server-sdk).
- [Create a Feature Flag on the Harness Platform](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-feature-flag.md). If you are following along with the SDK README sample code, make sure your flag is called `harnessappdemodarkmode`
### Install the SDKDirect link to heading(install-the-sdk)

Install the python SDK using pip

### Initialize the SDKDirect link to heading(initialize-the-sdk)

To initialize the Python SDK, you need to:
1. Add your Server SDK Key to connect to your Harness Environment.
2. Add a Target that you want to Evaluate against a Feature Flag.
3. \(Optional\) Configure the SDK options. For more details on what features you can configure for this SDK, go to .

If the SDK fails to authenticate with the Feature Flags service and cannot initialise, the SDK will operate in a "limited" mode and will only serve the default values you provide in variation calls.

#### Block initializationDirect link to heading(block-initialization)

By default, when initializing the Harness Feature Flags client, the initialization process is non-blocking. This means that the client creation call returns immediately, allowing your application to continue its startup process without waiting for the client to be fully initialized. If you evaluate a flag before the client has finished initializing, the default variation you provided can be returned as the evaluation result, because the SDK has not finished caching your remote Flag configuration stored in Harness.

You can choose to wait for the client to finish initializing before continuing. To achieve this, you can call the `wait_for_initialzation` method, which blocks until the client is fully initialized. Example usage:

#### Add the Server SDK KeyDirect link to heading(add-the-server-sdk-key)

To connect to the correct Environment that you set up on the Harness Platform, you need to add the Server SDK Key from that Environment. Input the Server SDK Key into the `api_key` parameter. For example:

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

`identifier='HT_1'`

Name for this Target. This does not have to be unique. **Note**: If you don’t provide a value, the name will be the same as the identifier.Read **Regex requirements for Target names and identifiers** below for accepted characters.

Optional**Note**: If you don't want to send a name, don't send the parameter. Sending an empty argument will cause an error.

`name="Harness_Target_1"`

`attributes`

Additional data you can store for a Target, such as email addresses or location.

Optional

`attributes={"email": "demo@harness.io"}`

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

You can configure the following features of the SDK:

**Name**

**Default Value**

**baseUrl**

`with_base_url("https_//config.ff.harness.io/api/1.0".0")`

The URL used to fetch Feature Flag Evaluations. When using the Relay Proxy, change this to: `http://localhost`

`https://config.ff.harness.io/api/1.0`

**eventUrl**

`with_events_url("https_//events.ff.harness.io/api/1.0".0")`

The URL for posting metrics data to the Feature Flag service. When using the Relay Proxy, change this to: `http://localhost`

`https://events.ff.harness.io/api/1.0`

**pollInterval**

`Config(pull_interval=60)`

The interval **in seconds** that we poll for changes when you are using stream mode.

`60` \(seconds\)

**streamEnabled**

`with_stream_enabled(True)`

Set to `True` to enable streaming mode. Set to `False` to disable streaming mode.

`True`

**analyticsEnabled**

`with_analytics_enabled(True)`

Set to `True` to enable analytics. Set to `False` to disable analytics.
**Note**: When enabled, analytics data is posted every 60 seconds.

**maxAuthRetries**

with\_max\_auth\_retries\(10\)

The number of retry attempts to make if client authentication fails on a retryable HTTP error

10

### Evaluate a FlagDirect link to heading(evaluate-a-flag)

Evaluating a Flag is when the SDK processes all Flag rules and returns the correct Variation of that Flag for the Target you provide.

If a matching Flag can’t be found, or the SDK can’t remotely fetch flags, the default value is returned, and an error is logged.

There are different methods for the different Variation types and for each method you need to pass in:
- Identifier of the Flag you want to evaluate
- The Target object you want to evaluate against
- The default Variation

#### Evaluate a boolean VariationDirect link to heading(evaluate-a-boolean-variation)

#### Evaluate a string VariationDirect link to heading(evaluate-a-string-variation)

#### Evaluate a number VariationDirect link to heading(evaluate-a-number-variation)

We recommend using the newer `int_or_float_variation` method, which replaces `int_variation` and `number_variation` .

#### Evaluate a JSON VariationDirect link to heading(evaluate-a-json-variation)

If you evaluate a feature flag when initialization fails, the default variation you provided is returned as the evaluation result.

### Check the type of a flagDirect link to heading(check-the-type-of-a-flag)

If you would like to know the type of a flag at any point, you can use the method `get_flag_type`

This is helpful if you don't know the types of flags up front, or if you would like to create a type agnostic wrapper.

Note, this feature is specific to the Python SDK at present, and we have no current plans of rolling it out to other SDK languages.

Flag types are defined as followed:

For a full example, see the [Python SDK GitHub repository](https://github.com/harness/ff-python-server-sdk/blob/main/examples/get_flag_type_example/get_flag_type.py)

### Test your app is connected to HarnessDirect link to heading(test-your-app-is-connected-to-harness)

When you receive a response showing the current status of your Feature Flag, go to the Harness Platform and toggle the Flag on and off. Then, check your app to verify if the Flag Variation displayed is updated with the Variation you toggled.

The SDK must run for at least 60 seconds before it sends metrics. Please ensure metrics have not been disabled in the SDK.

### Close the SDK ClientDirect link to heading(close-the-sdk-client)

In most applications, you won't need to close the SDK client.

However, you should close the SDK client if:
- Your application is about to terminate. Closing the client ensures that all associated resources are released.
- You have determined that you do not need to evaluate flags again in your application lifecycle.

**IMPORTANT**

The SDK does not evaluate flags after the client is closed.

To close the SDK client:
- Assuming you have initialized an SDK client instance named `client`, call the following function:

### Additional optionsDirect link to heading(additional-options)

#### Configure your loggerDirect link to heading(configure-your-logger)

The SDK provides a logger that wraps the standard Python logging package. You can import and use it with the following:

To change the default log level, you can use the standard logging levels

#### Use the Relay ProxyDirect link to heading(use-the-relay-proxy)

When using your Feature Flag SDKs with a [Harness Relay Proxy](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/relay-proxy.md) you need to change the default URL and events URL to `http://localhost` when initializing the SDK. To do this:
1. Import the URL helper functions, for example:
1. Pass the new URLs in when initializing the SDK, for example:

### Sample code for a Python applicationDirect link to heading(sample-code-for-a-python-application)

Here is a sample code for integrating with the Python SDK:

### TroubleshootingDirect link to heading(troubleshooting)

The SDK logs the following codes for certain lifecycle events, for example authentication, which can aid troubleshooting.

**Code**

**1000**

Successfully initialized

**1001**

Failed to initialize due to authentication error

**1002**

Failed to initialize due to a missing or empty API key

**1003**

`wait_for_initialzation` was called and the SDK is waiting for initialization to complete

**2000**

Successfully authenticated

**2001**

Authentication failed with a non recoverable error

**2002**

Authentication failed and is retrying

**2003**

Authentication failed and max retries have been exceeded

**3000**

SDK Closing

**3001**

SDK closed successfully

**4000**

Polling service started

**4001**

Polling service stopped

**4002**

Poller has fetched flags and groups from backend successfully

**5000**

Streaming service started

**5001**

Streaming service stopped

**5002**

Streaming event received

**5003**

Streaming disconnected and is retrying to connect

**5004**

Streaming stopped

**5005**

Stream is still retrying to connect after 4 attempts

**6000**

Evaluation was successfully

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

**7005**

Metrics batch targets sending success

**7006**

Metrics batch targets sending failed

**7007**

Metrics max evaluation size reached

**8005**

Fetching flag by identifier request failed and is retrying

**8006**

Fetching group by identifier request failed and is retrying

**8007**

Fetching all flags request failed and is retrying

**8008**

Fetching all groups request failed and is retrying

**8009**

Fetching flag by identifier request failed

**8010**

Fetching group by identifier request failed

**8011**

Fetching all flags request failed

**8012**

Fetching all groups request failed

| [Previous PHP SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/php-sdk-reference.md) | [Next Ruby SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/ruby-sdk-reference.md) |

Last updated 2 months ago

Was this helpful?
```bash
python -m pip install harness-featureflags
```
```
client = CfClient(api_key)