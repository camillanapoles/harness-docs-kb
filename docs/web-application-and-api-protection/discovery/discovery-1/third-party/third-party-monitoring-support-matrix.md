---
title: "third-party-monitoring-support-matrix"
path: /web-application-and-api-protection/discovery/discovery-1/third-party/third-party-monitoring-support-matrix.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## Deployments with limited supportDirect link to heading(deployments-with-limited-support)

The following sections list the limitations for each deployment marked *Yes\** in the table.

### Mirroring AgentDirect link to heading(mirroring-agent)

The following limitations apply to the Mirroring Agent:
- **Outbound calls require host IPs**: The agent identifies outbound calls only when its host IP addresses are configured. The AWS VPC and GCP deployment scripts do not set these addresses, so outbound calls are not captured in those deployments until you configure them.
- **HTTPS requires TLS keys**: HTTPS traffic is captured only when the application exports its TLS 1.2 or 1.3 session keys to the agent.
- **TCP traffic only**: The agent captures HTTP/1.x, HTTP/2, and gRPC traffic. UDP, HTTP/3, and WebSocket traffic are not captured.
- **Monitoring only**: The agent receives a copy of your traffic rather than sitting in the request path, so it cannot block requests.

### AWS Lambda Runtime ExtensionDirect link to heading(aws-lambda-runtime-extension)

The following limitations apply to the AWS Lambda Runtime Extension:
- **Outbound HTTPS calls**: Captured only for Java and Python functions. Outbound HTTPS calls from functions in other runtimes are not captured. Outbound capture is off by default. Set `TA_EXIT_CALL_CAPTURE_ENABLED=true` to turn it on.
- **Inbound triggers**: Inbound requests are captured only when Amazon API Gateway or an Application Load Balancer \(ALB\) triggers the function.
- **Request and response bodies**: Captured only for JSON, XML, URL-encoded, and multipart content types.
- **Headers and cookies**: Multi-value headers and response cookies are not captured.
- **Container images**: Lambda functions deployed as container images are not supported.
* * *

## Next stepsDirect link to heading(next-steps)

After you confirm that your deployment supports third-party API monitoring, use the following topics to review the third-party APIs and AI assets that Harness finds:
- [Third-party API endpoints](../../../../web-application-and-api-protection/discovery/discovery-1/third-party/api-endpoints.md): The external API endpoints that your services call, with the sensitive data they carry and how often they are called.
- [Third-party AI assets](../../../../ai-security/use-ai-security/third-party-ai-assets.md): The external AI vendors, AI APIs, and MCP components in your environment, with their sensitive data exposure and usage.

| [Previous Third Party](../../../../web-application-and-api-protection/discovery/discovery-1/third-party.md) | [Next All Assets](../../../../web-application-and-api-protection/discovery/discovery-1/third-party/all-assets.md) |

Last updated 13 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Updates \(October 2026 to December 2026\)**

*November 2026*: Added limited third-party API monitoring support for the Mirroring Agent and AWS Lambda Runtime Extension. Go to to view the limitations for each deployment.

Harness supports multiple deployment setups to monitor and secure API traffic across different environments. However, support for third-party API monitoring varies by deployment method. This topic describes which deployment configurations support third-party API monitoring and explains the available capabilities for each configuration.

**Additional supported setups**
- Harness also supports F5 Load Balancer, Boomi, Gloo, Daemonset Mirroring \(non-Linux/Windows Mirroring Agent\), Avi Vantage, Ambassador, OpenResty, and 3scale through the eBPF Agent or the Mirroring Agent.
- These agents also support other gateways, load balancers, and proxies.

The following table lists supported deployment setups and indicates whether third-party API monitoring is supported or not:

| Deployment type                                                                                     | Deployment    | Third-Party API Monitoring |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- | --------------------------- |
| Out-of-band instrumentation                                                                              | eBPF       | Yes             |
|              | Yes\*       |               |
| Gateways                                                                                         | Akana       | No             |
| Apigee                                                                                          | Yes        |               |
| AWS API Gateway                                                                                     | No        |               |
| Axway                                                                                          | Yes        |               |
| Azure APIM                                                                                        | No        |               |
| CA Layer7                                                                                        | No        |               |
| IBM APIC                                                                                         | No        |               |
| IBM DataPower                                                                                      | No        |               |
| Kong                                                                                           | No        |               |
| MuleSoft Flex Gateway                                                                                  | No        |               |
| MuleSoft Mule Gateway                                                                                  | No        |               |
| Netlify                                                                                         | No        |               |
| Traefik                                                                                         | No        |               |
| Reverse proxies / Load balancers                                                                             | Envoy Proxy    | No             |
| F5-HSL                                                                                         | No        |               |
| HAProxy                                                                                         | No        |               |
| Istio                                                                                          | No        |               |
| Kgateway                                                                                         | No        |               |
| NetScaler \(Citrix\)                                                                                   | No        |               |
| NGINX                                                                                          | Yes        |               |
| Traceable Edge                                                                                      | No        |               |
| Language agents                                                                                     | .NET       | Yes             |
| Golang                                                                                          | Yes        |               |
| IIS                                                                                           | No        |               |
| Java                                                                                           | Yes        |               |
| Node.js                                                                                         | Yes        |               |
| Python                                                                                          | Yes        |               |
| Ruby                                                                                           | Yes        |               |
| CDN / Edge platforms                                                                                   | Akamai EdgeWorker | No             |
| | Yes\*       |               |
| Cloudflare Worker                                                                                    | No        |               |
| CloudFront Lambda                                                                                    | No        |               |
| Fastly Compute@Edge                                                                                   | No        |               |

**Asterisk \(\*\) implies limited support**
- The asterisk \(\*\) in the table implies limited support. Deployments marked *Yes\** support third-party API monitoring, but with limitations.
- The limitations for each of these deployments are listed in , so you can check whether they affect your setup