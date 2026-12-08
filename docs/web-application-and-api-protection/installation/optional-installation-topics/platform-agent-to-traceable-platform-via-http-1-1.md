---
title: "platform-agent-to-traceable-platform-via-http-1-1"
path: /web-application-and-api-protection/installation/optional-installation-topics/platform-agent-to-traceable-platform-via-http-1-1.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Make a note of the following points:
- **Linux Environment:** This setup is only supported on Linux. The features required for the Envoy proxy conversion are dependent on Linux capabilities.
- **Platform Details:** You need the Platform's endpoint and port \(default is `443`\).
- **Proxy Configuration:** You must have the details of your proxy, including IP address, port, and Base64-encoded credentials for authentication.
- **Configuration Tools:** Helm, Terraform, or `install.sh` can be used to configure this setup.
* * *

## ConfigurationDirect link to heading(configuration)

Complete the following steps to deploy the Envoy proxy:

### Step 1: Modify values.yam file \(Helm\)Direct link to heading(step-1-modify-values.yam-file-helm)

The following is an example of the `values.yaml` file for configuring the Platform agent to communicate with the Platform through an Envoy sidecar, converting gRPC to HTTP/1.1:

Following is an explanation of the above YAML:

Parameter

Description

`endpoint: 127.0.0.1`

This specifies the local address where the Platform agent sends its messages, which in this case is the Envoy sidecar running on the same machine.

`endpointPort: 9090`

The port that Envoy listens on for gRPC traffic from the Platform agent.

`secure: false`

Envoy does not have certificates by default. However, it upgrades requests to HTTPS automatically.

`grpcToHttp.enabled: true`

This enables the gRPC to HTTP/1.1 conversion feature in Envoy, allowing the Platform agent to communicate through the proxy.

`grpcToHttp.port: 9090`

This is the port on which Envoy listens for gRPC requests from the Platform agent.

`grpcToHttp.image: envoyproxy/envoy:v1.30.2`

The version of the Envoy proxy Docker image that will be used.

`grpcToHttp.platformHost: api.traceable.ai`

This is the HTTP endpoint of the Traceable platform, where the HTTP/1.1 requests will be sent after conversion.

`grpcToHttp.platformPort: 443`

The port that is used to communicate with the Traceable Platform which is typically `443` for HTTPS.

`grpcToHttp.proxyHost: 3.90.35.167`

The IP address of your proxy through which Envoy will send the converted HTTP/1.1 requests. This field is optional if the proxy is not present.

`grpcToHttp.proxyPort: 8080`

The port of the user’s proxy, which is `8080` in this example. This field is optional if the proxy is not present.

`grpcToHttp.proxyCredentialsEncoded: b64encoded_user:password`

The Base64-encoded credentials \(username and password\) required for authentication with the proxy.

### Step 2: Install the Envoy sidecar \(VM\)Direct link to heading(step-2-install-the-envoy-sidecar-vm)

If you deploy the Platform agent on a virtual machine, the Envoy sidecar can be installed alongside TPA using the `install.sh` script. Here is an example command:

Following is an explanation of the command:
- The `-e` and `-s` flags specify the environment and service for TPA.
- The `--with-grpc-to-http-proxy` flag enables the Envoy sidecar.
- The `--platform-host` and `--platform-port` flags provide the Traceable platform host and port.
- The `--proxy-host` and `--proxy-port` flags provide the user’s proxy details.
- The `--proxy-credentials-encoded` flag prompts you to enter the Base64-encoded credentials when you run the `install.sh` script. The password is not entered on the command line.

### Optional: Configure with TerraformDirect link to heading(optional-configure-with-terraform)

If you manage your infrastructure using Terraform, you can configure the Envoy sidecar using the Terraform script. This configuration mirrors the Helm configuration but allows for automation and management through infrastructure as code.

> **Note**
>
>
>
> This step is optional for users utilizing Terraform for infrastructure management. If you are using Helm or the `install.sh` script, you can skip this step.

After configuring the Terraform template, apply the changes with `terraform apply` command.

| [Previous Agent ports](../../../web-application-and-api-protection/installation/optional-installation-topics/agent-ports.md) | [Next Generate self-signed certificate](../../../web-application-and-api-protection/installation/optional-installation-topics/generate-self-signed-certificate.md) |

Last updated 1 month ago

Was this helpful?
```
endpoint: 127.0.0.1 # This is where TPA will send messages, in this case to Envoy sidecar
endpointPort: 9090  # Port where Envoy listens
secure: false       # Envoy does not have certs by default, but will upgrade requests to HTTPS

grpcToHttp:
  enabled: true               # Enable the Envoy sidecar for gRPC to HTTP conversion
  port: 9090                  # Port where Envoy listens for gRPC requests
  image: envoyproxy/envoy:v1.30.2  # Envoy image version
  platformHost: api.traceable.ai  # Traceable platform HTTP endpoint
  platformPort: 443                # Port of the platform (likely 443 unless on-prem)
  proxyHost: 3.90.35.167           # IP address of the user’s proxy
  proxyPort: 8080                  # Proxy port
  proxyCredentialsEncoded: b64encoded_user:password # Base64-encoded credentials
```
```bash
sudo ./install.sh tpa-only -e myEnvironment -s myService -t \
--with-grpc-to-http-proxy \
--platform-host api2.traceable.ai \
--platform-port 443 \
--port 80 \
--proxy-host 3.90.35.167 \
--proxy-port 8080 \
--proxy-credentials-encoded
```
```
endpoint       = "127.0.0.1"
endpoint_port  = 9090
secure         = false
token          = ""
grpc_to_http = {
  image                     = "envoyproxy/envoy:v1.30.2"
  platform_host             = "api2.traceable.ai"
  platform_port             = 443
  enabled                   = true
  port                      = 9090
  proxy_host                = "3.90.35.167"
  proxy_port                = 8080
  proxy_credentials_encoded = "b64encoded_user:password"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If your proxy does not support HTTP/2, it can be challenging for the Traceable Platform Agent \(TPA\) to communicate with the Traceable platform. By default, communication between the TPA and the platform happens over gRPC, which relies on HTTP/2. To solve this, you can deploy an optional Envoy sidecar proxy. This proxy converts gRPC to HTTP/1.1 and forwards the traffic through your proxy, ensuring seamless communication even when HTTP/2 is unavailable.

The following diagram illustrates the data flow using the Envoy sidecar to convert gRPC messages sent over HTTP/2 to HTTP/1.1. This setup is useful when your proxy only supports HTTP/1.1, ensuring that communication between the Traceable Platform Agent \(TPA\) and the Traceable Platform remains functional.

The TPA cannot directly communicate with the Traceable platform over HTTP/1.1. To enable HTTP/1.1 communication, an intermediary proxy \(such as the bundled Envoy\) is required. Even if a User Proxy \(e.g., Zscaler or Squid, etc.\) is not present, TPA can use Envoy as the intermediary proxy to communicate to Traceable platform over http 1.1. This setup is often necessary when firewalls or network constraints prevent HTTP/2 communication even in the absence of a user proxy requiring http 1.1.

### Data flowDirect link to heading(data-flow)

Following is an explanation of data from the Platform agent to the Traceable Platform through Envoy Sidecar:

#### 1. Platform AgentDirect link to heading(id-1.-platform-agent)

The data flow starts with the **Platform Agent \(TPA\)**, which initiates communication with the Traceable platform using gRPC messages over HTTP/2. By default, gRPC uses HTTP/2 to send messages, which is the preferred communication protocol for TPA.

#### 2. Envoy sidecarDirect link to heading(id-2.-envoy-sidecar)

When the TPA is deployed in an environment where the user’s proxy does not support HTTP/2, an **Envoy sidecar** is deployed alongside the agent. The Envoy sidecar is responsible for:
- **Converting gRPC \(HTTP/2\) to HTTP/1.1:** Since the proxy only supports HTTP/1.1, Envoy translates the gRPC messages that TPA sends using HTTP/2 into standard HTTP/1.1 messages.
- **Managing Proxy Connections:** Envoy handles the connection to the user’s proxy, ensuring that the translated HTTP/1.1 messages can be forwarded through the proxy seamlessly.

#### 3. User proxy \(HTTP/1.1 support\)Direct link to heading(id-3.-user-proxy-http-1.1-support)

The user’s proxy only supports HTTP/1.1. Once the messages are converted by the Envoy sidecar, they are sent via HTTP/1.1 to the proxy. The proxy acts as an intermediary between the Envoy sidecar and the Traceable platform.

#### 4. Traceable Platform \(SaaS\)Direct link to heading(id-4.-traceable-platform-saas)

After passing through the proxy, the converted HTTP/1.1 messages reach the Traceable Platform.

This topic outlines the steps and configurations to set up the Platform agent to communicate with the Traceable Platform via HTTP/1.1 using the Envoy proxy.