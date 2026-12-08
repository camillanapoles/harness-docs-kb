---
title: "Config for \"project 1\""
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/erlang-sdk-reference.md
depth: 5
in_degree: 3
out_degree: 9
images_b64: 0
---
# Config for "project 1"
config :elixirsample, project1:
[
api_key: System.get_env("FF_API_KEY_1"),
config: [name: :project1]
]

# Config for "project 2"
config :elixirsample, project2:
[
api_key: System.get_env("FF_API_KEY_2"),
config: [name: :project2]
]
```
```
# Config for "project 1"
config :elixirsample, project1:
[
start_default_instance: false,
# The remaining tuples will be ignored, so you can choose to include or omit them.
api_key: System.get_env("FF_API_KEY_1"),
config: [name: :project1]
]
```
```ruby
def init(_opts) do
project_1_config = Application.get_env(:elixirsample, :project1, [])
project_2_config = Application.get_env(:elixirsample, :project2, [])
children = [
%{
id: :project1_cfclient_instance,
start: {:cfclient_instance, :start_link, [project_1_config]},
type: :supervisor
},
%{
id: :project2_cfclient_instance,
start: {:cfclient_instance, :start_link, [project_2_config]},
type: :supervisor
},
]
Supervisor.init(children, strategy: :one_for_one)
end
```
```scala
defmodule ElixirSample.EvaluationSample do
require Logger

def getFlagLoop() do
target = %{
identifier: "harness",
name: "Harness",
anonymous: false,
attributes: %{}
}

# Default instance
flag = "projectflag"
result = :cfclient.bool_variation(flag, target, false)

Logger.info(
"SVariation for Flag #{flag} with Target #{inspect(target)} is: #{result}"
)

# Instance 1
project_1_flag = "project1flag"
project_1_result = :cfclient.number_variation(:project1, project_1_flag, target, 3)

Logger.info(
"SDK instance 1: Variation for Flag #{project_1_flag} with Target #{inspect(target)} is: #{project_1_result}"
)

# Instance 2
project_2_flag = "project2flag"
project_2_result = :cfclient.bool_variation(:project2, project_2_flag, target, false)

Logger.info(
"SDK instance 2: Variation for Flag #{project_2_flag} with Target #{inspect(target)} is: #{project_2_result}"
)

Process.sleep(10000)
getFlagLoop()

# Default instance
default_project_flag = "defaultflag"
default_project_result = :cfclient.bool_variation(default_project_flag, target, false)

Logger.info(
"Default instance: Variation for Flag #{default_project_flag} with Target #{inspect(target)} is: #{default_project_result}"
)

Process.sleep(10000)
getFlagLoop()
end
end
```
```
[{cfclient, [
{api_key, {envrionment_variable, "YOUR_API_KEY_ENV_VARIABLE"},
{config, [
{config_url, "http://localhost"},
{events_url, "http://localhost"},
]},
]}]
```
```
config :cfclient,
[api_key: System.get_env("FF_API_KEY_0"),
# For additional config you can pass in, see Erlang SDK docs: https://github.com/harness/ff-erlang-server-sdk/blob/main/docs/further_reading.md#further-reading
# we are just using the main config url here as an example.
config: [
config_url: "http://localhost",
events_url: "http://localhost",
]]
```
```bash
-module(getting_started).

get_flag_loop() ->
Target = #{identifier => "Harness_Target_1",
name => "HT_1",
%% Attribute keys must be atoms.
%% Values must be either bitstrings, atoms, or a list of bitstrings/atoms - see Targets with custom attributes section below.
attributes => #{email => <<"demo@harness.io">>}
},
FlagIdentifier = "harnessappdemodarkmode",
Result = cfclient:bool_variation(FlagIdentifier, Target, false),
logger:info("Varaion for Flag ~p witih Target ~p is: ~p~n", [FlagIdentifier, maps:get(identifier, Target), Result]),
timer:sleep(10000),
get_flag_loop().
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**NOTE**

This SDK is not currently supported on Harness Self-Managed Enterprise Edition \(on premises\).

This topic describes how to use the Harness Feature Flags Erlang SDK for your Erlang or Elixir based application.

For getting started quickly:
1. For **Erlang** based applications, you can clone our sample Erlang application in [GitHub](https://github.com/harness-apps/ff-erlang-server-sample).
2. For **Elixir** based applications, you can clone our sample Elixir application in [GitHub](https://github.com/harness/ff-elixir-server-sample).

### Before you beginDirect link to heading(before-you-begin)

Make sure you read and understand:
- [Feature Flags Overview](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/overview.md)
- [Getting Started with Feature Flags](../../../../../feature-flags-classic/new-to-feature-flags-classic/get-started/onboarding-guide.md)
- [Client-Side and Server-Side SDKs](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/client-side-and-server-side-sdks.md)
- [Communication Strategy Between SDKs and Harness Feature Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/sdk-overview/communication-sdks-harness-feature-flags.md)

### VersionDirect link to heading(version)

Latest SDK version can be found on [GitHub Release Page](https://github.com/harness/ff-erlang-server-sdk/releases)

### RequirementsDirect link to heading(requirements)
- **For Erlang** applications, install:
 - Erlang/OTP 24 or later
 - Rebar3 3.20.0 or later
 - Important, since version 2.0.0 the SDK depends on an Elixir hashing library, so the following is also required for Erlang applications:
  - Elixir 1.13.4 or later available on your build system
  - Rebar3 `rebar_mix` plugin installed in your Rebar3 plugins
- **For Elixir** applications, install:
 - Elixir version 1.13.4 or later
 - OTP 24 or later

To follow along with our test code sample, make sure you:
- [Create a Feature Flag](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-feature-flag.md) on the Harness Platform called `harnessappdemodarkmode`.
- and made a copy of it.

### Install the SDKDirect link to heading(install-the-sdk)

#### For Erlang applicationsDirect link to heading(for-erlang-applications)

To install the SDK for Erlang based applications:
1. Add the SDK as a dependency to your `rebar.config` file:
1. Add the `rebar_mix` plugin to your `rebar.config` file:

Imporatant: for this plugin to work ensure you have Elixir 1.13.4 or later installed onto your build system
1. Add the dependency to your project's `app.src`.

#### For Elixir applicationsDirect link to heading(for-elixir-applications)

To install the SDK for Elixir based applications:
- Add the SDK as a dependency to `mix.exs` `deps()`:

### Initialize the SDKDirect link to heading(initialize-the-sdk)

To initialize the Erlang SDK:
1. Add your server SDK key to connect to your Harness environment.
2. Add a target that you want to evaluate against a Feature Flag.
3. \(Optional\) Configure the SDK.
4. Complete the initialization with the SDK using the server SDK key, target, and configuration parameters you set.

#### Add the server SDK keyDirect link to heading(add-the-server-sdk-key)
- **Add the server SDK key for Erlang applications**
 To connect to the correct environment that you set up on the Harness Platform, add the server SDK key from that environment. Input the server SDK key into the `api_key` tuple, for example:
 Provide your API key in `config/sys.config` using an environment variable:
 Or you may provide the API key directly if required:
- **Add the server SDK key for Elixir applications**
 To connect to the correct environment that you set up on the Harness Platform, add the server SDK key from that environment. Input the server SDK key into the `api_key` key, for example:
 Provide your API key in `config/config.exs` using an environment variable:
 Or you may provide the API key directly if required:

#### Add a target for Erlang and Elixir applicationsDirect link to heading(add-a-target-for-erlang-and-elixir-applications)

What is a target?

Targets are used to control which users see which variation of a Feature Flag. For example, if you want to do internal testing, you can enable the flag for some users but not others. When creating a target, you give it a name and a unique identifier. Targets are often users, but you can create a target from anything that can be uniquely identified, such as an app or a machine.

For more information about targets, go to [Target Users With Flags](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-target-management/targeting-users-with-flags.md).

To create a target, create a map and add the following keys:

Parameter

Description

Required?

Example

**Identifier**

Unique ID for the Target

**Key:** atom
**Value:** bitstring / atom / string

`identifier => <<"HT_1">>`

**Name**

Name for this target. This does not have to be unique. **Note:** If you don’t provide a value, Harness uses the ID as the name.

Value: bitstring / atom / string

Optional

`name => <<"Harness_Target_1">>`

**Attributes**

Additional data you can store for a target, such as email addresses or location.

**Key:** atom
**Value:** bitstring / atom / list of bitstrings or atom

**Note:** lists of strings are not supported.

See [Erlang SDK GitHub Repository](https://github.com/harness/ff-erlang-server-sdk#targets-with-custom-attributes) for more information.

`%% Bitstring`
`attributes => #{beta => <<"beta_group_1">>}`

`%% Atom`
`attributes => #{alpha => alpha_group_1}`

`%% Atom in Elixir syntax` `attributes => #{alpha => :alpha_group_1}`

`%% List`
`attributes => #{beta => [<<"beta_group_1">>, beta_group_2}]}` \|

#### Configure the SDKDirect link to heading(configure-the-sdk)

When initializing the SDK, you have the option of providing alternative configuration.
- **Configure Erlang applications**
 Configure Erlang applications using the `config/sys.config` file, for example:
- **Configure Elixir applications**
 Configure Elixir applications using the `config/config.exs` file, for example:

You can configure the following base options of the SDK:

Erlang Example

Elixir Example

Default value

**ConfigURL**

`{config_url, "https://config.ff.harness.io/api/1.0"}`

The URL used to fetch Feature Flag Evaluations. When using the Relay Proxy, change this to:
`http://localhost`

`https://config.ff.harness.io/api/1.0`

**EventUrl**

`{events_url, "https://events.ff.harness.io/api/1.0"}`

The URL for posting metrics data to the Feature Flag service. When using the Relay Proxy, change this to:
`http://localhost`

`https://events.ff.harness.io/api/1.0`

**PollingInterval**

`{poll_interval, 60000}`

The interval in seconds that we poll for changes when you are using stream mode.

`60` \(seconds\)

**AnalyticsEnabled**

`{analytics_enabled, true}`

Set to true to enable analytics. Set to false to disable analytics.
**Note:** When enabled, analytics data is posted every 60 seconds.

`true`

#### Complete the initializationDirect link to heading(complete-the-initialization)

To complete the initialization, provide the `api_key` and any optional configuration options. The SDK will then boot along with your application at run time.

### Evaluate a flagDirect link to heading(evaluate-a-flag)

Evaluating a flag is when the SDK processes all flag rules and returns the correct variation of that flag for the target you provide. If a matching flag can’t be found, or the SDK can’t remotely fetch flags, the default value is returned.

There are different methods for the different variation types and for each method you need to pass in:
- Identifier of the flag you want to evaluate
- The target object you want to evaluate against
- The default variation

Below are examples of evaluating different types of flag variations for Erlang and Elixir applications.

#### Examples for Erlang applicationsDirect link to heading(examples-for-erlang-applications)
- **Boolean variation**
- **Number variation:**
- **String variation:**
- **JSON variation:**

#### Examples for Elixir applicationsDirect link to heading(examples-for-elixir-applications)

### Test your app is connected to HarnessDirect link to heading(test-your-app-is-connected-to-harness)

When you receive a response showing the current status of your Feature Flag, go to the Harness Platform and toggle the flag on and off. The SDK polls for changes every 60 seconds by default. Check your app after this interval to verify if the flag variation displayed is updated with the variation you toggled.

The SDK must run for at least 60 seconds before it sends metrics. Please ensure metrics have not been disabled in the SDK.

### Close the SDK clientDirect link to heading(close-the-sdk-client)

In most applications, you won't need to close the SDK client.

However, you should close the SDK client if:
- Your application is about to terminate. Closing the client ensures that all associated resources are released.
- You have determined that you do not need to evaluate flags again in your application lifecycle.

**IMPORTANT**

The SDK does not evaluate flags after the client is closed.

To close the SDK, run one of the following commands:
- **For Erlang applications:**
- **For Elixir applications:**

### Additional optionsDirect link to heading(additional-options)

#### Set log level of the SDKDirect link to heading(set-log-level-of-the-sdk)

Optionally, you may set the required log level of the SDK. If a log level is not provided, the SDK defaults to `warning`.

**Elixir logging configuration example**

**Erlang logging configuration example**

#### Enable verbose evaluation logsDirect link to heading(enable-verbose-evaluation-logs)

Evaluation logs contain statements relating to flag evaluations. These logs are set at `debug` level by default. If required, you can change the evaluation log level to `info`, for example, if your production environment doesn't use `debug` level, but you need to see verbose evaluation logs.

The examples below set `log_level` to `error`, but override that for the evaluation logs, which are set to `info` \(more verbose\).

This will only affect evaluation log statements. The `log_level` you set applies to all other log statements.

**To enable verbose evaluation logs:**
- Set `verbose_evaluation_logs: true`.
 This changes the evaluation log level to `info`. Other log levels are unaffected.
 **Elixir example**
 **Erlang example**

#### Run multiple instances of the SDKDirect link to heading(run-multiple-instances-of-the-sdk)

The SDK by default starts up a single instance called `default` which is configured with your project API key. If different parts of your application need to use specific [projects](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-project.md), you can start up additional client instances using by defining additional configuration for each unique project.

If the default instance fails to start, for example, due to an authentication error with the API key, then the SDK fails to boot and any additional instances do not start. To prevent the default instance from starting, go to and .

**Erlang Project Config**
1. Create project configurations for each new instance you would like to start in your `config/sys.config` file. The additional project config is defined in `sys.config`
  The following `sys.config` snippet starts up two additional instances along with the default instance:
  If you don't require the default instance to be started up, you can do:
2. In your application supervisor, for example, `src/myapp_sup.erl`, start up a `cfclient_instance` for each of the project configurations you provided above:
3. To use a specific SDK instance, provide the instance name to the public function you are calling. For example, use `bool_variation/4` instead of `bool_variation/3` - see the following code sample:

**Elixir project config**
1. Create project configurations for each new instance you would like to start in your `config/config.exs` file:

If you don't require the default instance to be started up, you can do:
1. In your application supervisor, for example, `lib/myapp/supervisor.ex`, start up `cfclient_instance` for each of the project configurations you provided above:
2. To use a specific SDK instance, you provide the instance name to the public function you are calling. For example, use `bool_variation/4` instead of `bool_variation/3` - see the following code sample:

#### Use the Relay ProxyDirect link to heading(use-the-relay-proxy)

When using your Feature Flag SDKs with a [Harness Relay Proxy](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/deploy-relay-proxy.md) you must change the default URL and events URL to `http://localhost` when initializing the SDK.

To do this, pass the new URLs in when initializing the SDK, as shown below.
- **Erlang example:**
- **Elixir example:**

### Sample codeDirect link to heading(sample-code)
- **Sample code for Erlang applications**
 Ensure you have configured your application by following the steps in above.

You can also find a sample Erlang application that uses the Erlang SDK in [GitHub](https://github.com/harness-apps/ff-erlang-server-sample).
- **Sample code for Elixir applications**
 You can find a sample Elixir application that uses the Erlang SDK in [GitHub](https://github.com/harness/ff-elixir-server-sample).

| [Previous Apex SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/apex-sdk-reference.md) | [Next Go SDK Reference](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks/server-sdks/feature-flag-sdks-go-application.md) |

Last updated 2 months ago

Was this helpful?
```
{deps, [{cfclient, "1.0.0", {pkg, harness_ff_erlang_server_sdk}}]}.
```
```
{project_plugins, [rebar_mix]}.
```
```
{applications,
[kernel, stdlib, cfclient]
},
```
```
defp deps do
[
{:cfclient, "~> 2.0.0", hex: :harness_ff_erlang_server_sdk}
]
```
```
[
{cfclient, [
{api_key, {environment_variable, "YOUR_API_KEY_ENV_VARIABLE"},
]}
].
```
```
[
{cfclient, [
{api_key, "YOUR_API_KEY"},
]}
].
```
```
config :cfclient,
api_key: System.get_env("YOUR_API_KEY_ENVIRONMENT_VARIABLE")
```
```
config :cfclient,
api_key: "YOUR_API_KEY"
```
```
[{cfclient, [
{api_key, {envrionment_variable, "YOUR_API_KEY_ENV_VARIABLE"},
{config, [
{config_url, "https://config.ff.harness.io/api/1.0"},
{events_url, "https://config.ff.harness.io/api/1.0"},
{poll_interval, 60},
{analytics_enabled, true},
]},
]}]
```
```
import Config
config :cfclient,
[api_key: System.get_env("FF_API_KEY_0"),
# For additional config you can pass in, see Erlang SDK docs: https://github.com/harness/ff-erlang-server-sdk/blob/main/docs/further_reading.md#further-reading
# we are just using the main config url here as an example.
config: [
config_url: "https://config.ff.harness.io/api/1.0",
events_url: "https://events.ff.harness.io/api/1.0",
poll_interval: 60000,
analytics_enabled: true
]]
```
```
cfclient:bool_variation(FlagIdentifier, Target, false).
```
```bash
cfclient:number_variation(FlagIdentifier, Target, -1).
```
```
cfclient:string_variation(FlagIdentifier, Target, "default_string").
```
```
cfclient:json_variation(FlagIdentifier, Target, #{dark_mode => <<”false”>>}).
```
```
%% Close the default instance
cfclient:close().

%% Close a named instance
cfclient:close(instance_name_1).
```
```
config :cfclient,
# Set the log level of the SDK to debug
log_level: :debug
[api_key: System.get_env("FF_API_KEY_0"),
# For additional config you can pass in, see Erlang SDK docs: https://github.com/harness/ff-erlang-server-sdk/blob/main/docs/further_reading.md#further-reading
# we are just using the main config url here as an example.
config: [
config_url: "https://config.ff.harness.io/api/1.0",
events_url: "https://events.ff.harness.io/api/1.0",
poll_interval: 60000,
analytics_enabled: true
]]
```
```
[{cfclient, [
%% Set the log level of the SDK to debug
{log_level, debug},
{api_key, {envrionment_variable, "YOUR_API_KEY_ENV_VARIABLE"},
{config, [
{config_url, "https://config.ff.harness.io/api/1.0"},
{events_url, "https://config.ff.harness.io/api/1.0"},
{poll_interval, 60},
{analytics_enabled, true},
]},
]}]
```
```
config :cfclient,
log_level: :error,
verbose_evaluation_logs: true,
[api_key: System.get_env("FF_API_KEY_0"),
config: [
poll_interval: 60000
]]
```
```
[{cfclient, [
{log_level, error},
{verbose_evaluation_logs, true},
{api_key, {envrionment_variable, "YOUR_API_KEY_ENV_VARIABLE"},
{config, [
{poll_interval, 60}
]},
]}]
```
```
[
%% Project config name: This is an arbitrary identifier, but it must be unique per project config you define.
{harness_project_1_config, [
{cfclient, [
{config, [
%% Instance name: This must be unique across all of the project configs. E.g. it cannot be the same as an instance name
%% in another project config.
%% It will be the name you use when calling SDK API functions like `bool_variation/4`,
{name, instance_name_1}
]},
%% The API key for the Harness project you want to use with this SDK instance.
{api_key, {environment_variable, "PROJECT_1_API_KEY"}}]
}
]},

{harness_project_2_config, [
{cfclient, [
{config, [
{name, instance_name_2}
]},
{api_key, {environment_variable, "PROJECT_2_API_KEY"}}]
}
]},

{cfclient, [
{api_key, {environment_variable, "FF_API_KEY"}},
{config, [
{config_url, "https://config.ff.harness.io/api/1.0"},
{events_url, "https://config.ff.harness.io/api/1.0"}
]},
{analytics_push_interval, 60000}
]
}].
```
```
% ... additional project config

{cfclient, [
{start_default_instance, false},
%% The remaining tuples will be ignored, so you can choose to include or omit them.
{api_key, {environment_variable, "FF_API_KEY"}},
{config, [
{config_url, "https://config.ff.harness.io/api/1.0"},
{events_url, "https://config.ff.harness.io/api/1.0"}
]},
{analytics_push_interval, 60000}
]
},
```
```javascript
init(Args) ->
HarnessProject1Args = application:get_env(harness_project_1_config, cfclient, []),
HarnessProject2Args = application:get_env(harness_project_2_config, cfclient, []),

ChildSpec1 = #{id => project1_cfclient_instance, start => {cfclient_instance, start_link, [HarnessProject1Args]}},
ChildSpec2 = #{id => project2_cfclient_instance, start => {cfclient_instance, start_link, [HarnessProject2Args]}},

MaxRestarts = 1000,
MaxSecondsBetweenRestarts = 3600,
SupFlags = #{strategy => one_for_one,
intensity => MaxRestarts,
period => MaxSecondsBetweenRestarts},

{ok, {SupFlags, [ChildSpec1, ChildSpec2]}}.
```
```bash
-module(multi_instance_example).

-export([multi_instance_evaluations/0]).

multi_instance_evaluations() ->
Target = #{
identifier => "Harness_Target_1",
name => "HT_1",
attributes => #{email => <<"demo@harness.io">>}
},

%% Instance 1
Project1Flag = <<"harnessappdemodarkmodeproject1">>,
Project1Result = cfclient:bool_variation(instance_name_1, Project1Flag, Target, false),
logger:info("Instance Name 1 : Variation for Flag ~p with Target ~p is: ~p~n",
[Project1Flag, maps:get(identifier, Target), Project1Result]),

%% Instance 2
Project2Flag = <<"harnessappdemodarkmodeproject2">>,
Project2Result = cfclient:bool_variation(instance_name_2, Project2Flag, Target, false),
logger:info("Instance name 2 Variation for Flag ~p with Target ~p is: ~p~n",
[Project2Flag, maps:get(identifier, Target), Project2Result]).
```
```