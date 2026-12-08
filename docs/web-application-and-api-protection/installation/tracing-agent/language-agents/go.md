---
title: "Change /path-to-app to the location of your app"
path: /web-application-and-api-protection/installation/tracing-agent/language-agents/go.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 1
---
# Change /path-to-app to the location of your app
go build -tags 'traceable_filter' -o /path-to-app/myapp
```
```bash
# Change /path-to-app to the location of your app
curl -sSL https://raw.githubusercontent.com/Traceableai/goagent/main/filter/traceable/copy-library.sh | bash -s -- /path-to-app
```
```
import(
// ...
github.com/Traceableai/goagent/config
// ...
)
// loads the config from the config file configured with the TA_CONFIG_FILE
// env var and env vars. The env vars override the values in the file.
cfg := config.Load()

// overrides statically the service name. If you do not specify a service name, you
// will not see traces.
// If you have set the service name in the file configured with the env var
// TA_CONFIG_FILE, there's no need to set this.
cfg.Tracing.ServiceName = config.String("myservice")
// An example of how to override the http headers request data capture.
cfg.Tracing.DataCapture.HTTPHeaders.Request = config.Bool(true)
```
```
// loads the config from the specified file and env vars
cfg := config.LoadFromFile("path/to/config.yml")
...
```
```
// used to identify your service on the platform UI. Rename this to the service name
// you want to identify your app.
service_name: my-go-service
// agent enabled
enabled: true
// otel trace propagation formats. allowed types are TRACECONTEXT and B3
propagation_formats:
  - TRACECONTEXT
// request and response data capture.
data_capture:
http_headers:
request: true
response: true
http_body:
request: true
response: true
rpc_metadata:
request: true
response: true
rpc_body:
request: true
response: true
// maximum body size captured. default is 128KiB
body_max_size_bytes: 131072
// maximum body size involved in processing such as blocking evaluation.
body_max_processing_size_bytes: 1048576
// traces reporting endpoint config.
reporting:
endpoint: localhost:4317
secure: false
trace_reporter_type: OTLP
opa:
enabled: true
endpoint: http://localhost/
poll_period_seconds: 30
blocking_config:
enabled: true
debug_log: false
modsecurity:
enabled: true
// whether to consider the request body when doing blocking evaluation.
evaluate_body: true
region_blocking:
enabled: true
// skip internal requests to this service when doing blocking evaluation. i.e
// requests originating from private IPs
skip_internal_request: true
// config for Traceable Platform Agent endpoint to fetch blocking evaluation rules
remote_config:
enabled: true
endpoint: localhost:5441
poll_period_seconds: 30
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Go language, or Go lang, is used in a wide range of applications, including web servers, database systems, networking tools, and distributed systems. It is also popular for building microservices and for developing command-line tools and utilities. Traceable’s Go agent is based on OpenTelemetery and enhances the spans within a Trace with security-focused attributes. Traceable’s agent can capture all the traffic that flows through your Go application, including request and response headers along with the body of the request and response.

The following diagram shows a high-level deployment architecture for your Go application with Traceable's Go agent:

![][img-1]
* * *

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following points before you start with the deployment:
- **Operating System –** Traceable's Go agent supports Debian, CentOS, Amazon Linux 2, and Alpine operating systems.
- **Go version –** Traceable's Go agent is supported for Go 1.15 and later versions.
- Make sure that you have already installed Traceable's Platform agent. The Go agent sends the traces to Traceable's Platform agent and also fetches the OPA and blocking configuration from it.
- Traceable's Go agent is an SDK based Go package. Installing the Go agent requires some code change in the application where you wish to inject the Go agent. Make sure that you have reasonable knowledge of Go language.
* * *

## Supported frameworksDirect link to heading(supported-frameworks)

Servers

Clients

Net HTTP net/http

GRPC Server google.golang.org/grpc

GRPC Client google.golang.org/grpc

Gorilla Mux github.com/gorilla/mux

SQL database/sql
* * *

## Download Go agentDirect link to heading(download-go-agent)

Traceable's Go agent is available in Traceable's git repository. Enter the following command to download the latest Go agent:

## InstallationDirect link to heading(installation)

To make Traceable's Go agent available, you need to make it available in your `go.mod` file. For example:

You can set up the Go agent in a few lines as shown below:

### Traceable filterDirect link to heading(traceable-filter)

Traceable filter inspects your traffic and identifies and blocks \(optional\) any requests that fail to meet your security configuration. By default, Traceable's Go agent includes the Traceable filter into the server instrumentation, for example, HTTP server or GRPC server. To run the Traceable filter, you need to first compile the binary using the build tag `traceable_filter`. For example:

Copy the library to the same directory as the compiled binary.

### Apply the SDKDirect link to heading(apply-the-sdk)

Follow the following two links to understand what code to add along with examples to instrument:
- [Go agent](https://github.com/Traceableai/goagent#go-agent)
- [Examples](https://github.com/Traceableai/goagent/tree/main/_examples)
* * *

## ConfigurationDirect link to heading(configuration)

You can configure Go agent in multiples ways, such as making changes in the code, configuring the environment variables, or using a configuration file.

### In codeDirect link to heading(in-code)

You can configure Traceable’s Go module with a few lines as shown below. Following is a snippet with only a few configurations in the main.go file.

You can define the configuration variables in a JSON or YAML file, for example, `config.yml`. Alternatively, you can use environment variables to define the configuration variables or in the code as shown above. In the above snippet:
- `myservice` is the name of the service with which you would want it to be identified on Traceable’s Platform
- `cfg.Tracing.DataCapture.HTTPHeaders.Request` is set to `true`. This captures the HTTP request headers.

### Environment variablesDirect link to heading(environment-variables)

The environment variable can also be used to overwrite the default values. For example, you can set the environment variable to `TA_DATA_CAPTURE_HTTP_HEADERS_RESPONSE=false` to overwrite the value set in the configuration file or through the code. To check the entire list of environment variables, refer to these links:
- [HT environment variables](https://github.com/hypertrace/agent-config/blob/main/ENV_VARS.md)
- [TA environment variables](https://github.com/Traceableai/agent-config/blob/main/ENV_VARS.md)

### Configuration fileDirect link to heading(configuration-file)

You can overwrite the location of the configuration JSON or YAML file by providing the path in the environment variable `TA_CONFIG_FILE`. The path of the configuration file can also be set in the code, as shown in the snippet below:

**Sample YAML file**

The following is a sample YAML file to configure the various values like collector and OPA address. You can configure based on your environment’s requirements.

You can check more documentation on configuration option by navigating to the proto files defining the configurations:
* * *

## Verify deploymentDirect link to heading(verify-deployment)

To verify the deployment of the Go agent, log into your Traceable Dashboard and click on **Services**. If the deployment was successful, you will see your service listed under the **Name** column. If you have enabled blocking you should be able to see additional attributes on your spans such as `traceableai.blocked`, `traceableai.blocked.exemptions.count` and `traceableai.blocked.violations.count`.
* * *

## UpgradeDirect link to heading(upgrade)

To upgrade the agent, run `go get github.com/Traceableai/goagent && go mod tidy` in your Go app directory. This upgrades to the latest version. Since the Go agent is SDK based, you might need to fix any compile issues. You can also navigate to the releases page and get the version you want and change it in your `go.mod` file. Then run `go mod tidy`.
* * *

## UninstallDirect link to heading(uninstall)

Complete the following steps to uninstall the Go agent:
1. Comment out or remove the instrumentation code added to your app.
2. Remove the Traceable Go agent package from the `go.mod` file.
3. Rerun `go mod tidy` in the same folder as your ```go.mod``.```
4. Rebuild your go app.

| [Previous Language Agents](../../../../web-application-and-api-protection/installation/tracing-agent/language-agents.md) | [Next Java agent](../../../../web-application-and-api-protection/installation/tracing-agent/language-agents/java-agent.md) |

Last updated 1 month ago

Was this helpful?
```
go get github.com/Traceableai/goagent
```
```
module github.com/example/myapp

go 1.15

require (
github.com/Traceableai/goagent v0.3.1
github.com/gorilla/mux v1.8.0
)
```
```go
import (
"github.com/Traceableai/goagent"
"github.com/Traceableai/goagent/config"
)

//...

func main() {
cfg := config.Load()

cfg.Tracing.ServiceName = config.String("myservice")

shutdown := goagent.Init(cfg)
defer shutdown()
}
```
```

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
