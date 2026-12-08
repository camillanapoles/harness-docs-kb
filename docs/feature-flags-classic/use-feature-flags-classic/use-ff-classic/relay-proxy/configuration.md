---
title: "configuration"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/configuration.md
depth: 4
in_degree: 7
out_degree: 2
images_b64: 0
---
### General configuration guidelinesDirect link to heading(general-configuration-guidelines)

The following is general configuration information.

#### Docker containerDirect link to heading(docker-container)

When running the docker container, you must pass configuration as environment variables. This is most commonly done by passing a `.env` file when starting the container.

#### Compiled exe'sDirect link to heading(compiled-exes)

When running a compiled exe you can run either passed flags or environment variables.

#### File format for .envDirect link to heading(file-format-for-env)

The format of the `.env` file is a standard `variable=value` format. See the examples directory for a [sample `.env` file](https://github.com/harness/ff-proxy/tree/main/examples/tls_reverse_proxy/.env)

#### Passing .env fileDirect link to heading(passing-env-file)

When running as a docker container the `.env` file can be passed like this:

`docker run -d -p 7000:7000 --env-file .env ff-proxy`

#### Passing flagsDirect link to heading(passing-flags)

When running the compiled exe's flags can be passed like this:

`./ff-proxy.exe --admin-service-token=${TOKEN} --auth-secret=${SECRET} --account-identifier=${ACCOUNT_IDENTIFIER} --org-identifier=${ORG_IDENTIFIER} --api-keys=${API_KEYS}`

### Configuration optionsDirect link to heading(configuration-options)

#### Required configurationDirect link to heading(required-configuration)

When running in online mode, these configuration options are the minimum required to run the relay proxy.

Environment Variable

Flag

Description

Type

Default

ACCOUNT\_IDENTIFIER

An account identifier to load remote config.

string

ADMIN\_SERVICE\_TOKEN

Token to use to communicate with the ff service

ORG\_IDENTIFIER

An org identifier to load remote config.

API\_KEYS

API keys to connect with ff-server for each environment. Requires only one server API key per environment in a comma separated string

#### Redis cacheDirect link to heading(redis-cache)

These are the configuration options to connect to redis. Only `REDIS_ADDRESS` is required to connect, the others only need to be set if they differ from the defaults.

REDIS\_ADDRESS
*\(Required\)*

redis-address

Redis host:port address. See below for info on connecting via TLS

REDIS\_PASSWORD

redis-db

\(Optional\) Database to be selected after connecting to the server.

\(Optional\) Redis password.

int

`0`

**Connecting to Redis via TLS:**

To connect to a redis instance that has TLS enabled, you prepend `rediss://` to the beginning of your REDIS\_ADDRESS URL, for example, `rediss://localhost`.

#### LoggingDirect link to heading(logging)

Control the log level.

LOG\_LEVEL

Controls the log level. Valid options are `INFO`, `DEBUG`, and `ERROR`

`INFO`

#### Offline modeDirect link to heading(offline-mode)

These are the configuration options applicable for running in offline mode

GENERATE\_OFFLINE\_CONFIG

if set to true, the proxy produces an offline configuration in the mounted /config directory, then terminates.

boolean

`false`

CONFIG\_DIR

Specify a path for the offline config directory. The default is /config.

`/config`

OFFLINE

Enables side loading of data from the config directory.

#### PortDirect link to heading(port)

Adjust the port the relay proxy runs on.

PORT

Port that the proxy service is exposed on.

`7000`

**NOTE**

When running the docker container PORT cannot be set to 8000 as it is reserved for an internal service.

#### Connection mode between Relay Proxy and Harness SaaSDirect link to heading(connection-mode-between-relay-proxy-and-harness-saas)

Some corporate networks may be highly restrictive on allowing SSE connections. If you find that the Relay Proxy starts successfully but fails to receive any updates you may want to use these settings to force the Relay Proxy to poll for changes instead of streaming them.

FLAG\_STREAM\_ENABLED

Specifies whether the proxy connects to Harness in streaming mode to get flag changes. Set to `false` if your network absorbs SSE events.

`true`

FLAG\_POLL\_INTERVAL

How often in seconds the proxy should poll for flag updates \(if stream not connected\)

`1`

#### Adjust timingsDirect link to heading(adjust-timings)

Adjust how often certain actions are performed.

TARGET\_POLL\_DURATION

How often in seconds the proxy polls feature flags for Target changes. Set to 0 to disable.

`60`

METRIC\_POST\_DURATION

How often in seconds the proxy posts metrics to Harness. Set to 0 to disable.

HEARTBEAT\_INTERVAL

How often in seconds the proxy polls pings it's health function. Set to 0 to disable.

#### TLSDirect link to heading(tls)

TLS\_ENABLED

If `true`, the proxy will use the tlsCert and tlsKey to run with https enabled.

TLS\_CERT

Path to TLS cert file. Required if TLS enabled is true.

TLS\_KEY

Path to TLS key file. Required if TLS enabled is `true`.

#### Harness URLsDirect link to heading(harness-urls)

You may need to adjust these if you pass all your traffic through a filter or proxy rather than sending the requests directly.

ADMIN\_SERVICE

URL of the ff admin service

`https://app.harness.io/gateway/cf`

CLIENT\_SERVICE

URL of the ff client service

`https://config.ff.harness.io/api/1.0`

METRIC\_SERVICE

URL of the ff metric service

`https://events.ff.harness.io/api/1.0`

SDK\_BASE\_URL

URL for the embedded SDK to connect to

SDK\_EVENTS\_URL

URL for the embedded SDK to send metrics to

#### AuthDirect link to heading(auth)

BYPASS\_AUTH

Bypasses authentication for connecting sdks

AUTH\_SECRET

The secret used for signing the authentication token generated by the Proxy.

`secret`

#### DevelopmentDirect link to heading(development)

Flags that can help when developing the proxy.

PPROF

Enables pprof on port 6060

GCP\_PROFILER\_ENABLED

Enables the gcp cloud profiler

| [Previous Deploy the Relay Proxy](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/deploy-relay-proxy.md) | [Next Enable TLS](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/tls.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.