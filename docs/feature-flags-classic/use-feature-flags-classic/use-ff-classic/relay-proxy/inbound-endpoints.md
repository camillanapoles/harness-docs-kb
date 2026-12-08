---
title: "inbound-endpoints"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/inbound-endpoints.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
### ProtocolsDirect link to heading(protocols)

By default all requests to the proxy are made using HTTP on port 7000. You can configure this—see [Configuration](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/configuration.md) for details.

The `/stream` request is a long-lived SSE connection that receives messages over time, and may need special network configuration to be allowed in corporate environments. Optionally, SDKs can disable streaming and poll on an interval for updates instead. Go to the [documentation](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-sdks.md) for your SDK for details.

### DomainsDirect link to heading(domains)

This will depend on where you run your Relay Proxy.

| [Previous Caching Options](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/cache-options.md) | [Next Outbound Endpoints](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/outbound-endpoints.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

These are the endpoints requested by SDKs when they communicate with the Relay Proxy. These differ depending on whether a client or server SDK is used.

Your protocol, domain, and port may differ depending on your configuration. The URLs below are for a Relay Proxy running locally on the default port 7000 in HTTP mode.

#### Server SDKDirect link to heading(server-sdk)
- `POST http://localhost/client/auth` authenticates the API key.
- `GET http://localhost/client/client/env/${ENV_ID}/feature-configs` fetches flag data.
- `GET http://localhost/client/env/${ENV_ID}/target-segments` fetches target group data.
- `GET http://localhost/client/env/${ENV_ID}/stream` initializes long-lived stream to listen for events.
- `GET http://localhost/client/env/${ENV_ID}/feature-configs/${FLAG_NAME}` fetches updated flag data after a flag stream event comes in.
- `GET http://localhost/client/env/${ENV_ID}/target-segments/${GROUP_NAME}` fetches updated target group data after a target group stream event comes in.
- `POST http://localhost/metrics` sends SDK metrics to the Relay Proxy, which then collects and forwards these to Harness SaaS.

#### Client SDKDirect link to heading(client-sdk)
- `POST http://localhost/client/auth` authenticates API key.
- `GET http://localhost/client/client/env/${ENV_ID}/target/${TARGET_IDENTIFIER}/evaluations` fetches all evaluations for this target.
- `GET http://localhost/client/env/${ENV_ID}/stream` initializes long-lived stream to listen for events.
- `GET http://localhost/client/env/${ENV_ID}/target/${TARGET_IDENTIFIER}/evaluations/${FLAG_IDENTIFIER}` fetches updated flag evaluation after a flag stream event is received .
- `POST http://localhost/metrics` sends SDK metrics to the Relay Proxy which then collects and forwards these to Harness SaaS.

#### Other EndpointsDirect link to heading(other-endpoints)
- `GET http://localhost/health` returns details on the health of the Relay Proxy instance and its dependencies.