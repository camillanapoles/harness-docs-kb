---
title: "debugging"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/debugging.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
### Common IssuesDirect link to heading(common-issues)

#### The Relay Proxy fetched flags but doesn't receive updates made on SaaSDirect link to heading(the-relay-proxy-fetched-flags-but-doesnt-receive-updates-made-on-saas)

This is usually due to firewall issues on your internal network. With more stringent rules, the `/stream` request can receive a 200 response, but the firewall blocks any of the SSE events from being sent down the open connection. You can test this using some of the sample curl requests above.

**Short term workaround:** The quickest solution is to disable streaming connections between the Relay Proxy and Harness SaaS. You can do this by setting the `FLAG_STREAM_ENABLED` config option to `false`. This forces the Relay Proxy to poll once every minute for updated flag/target group values, instead of receiving changes through the stream.

**Long term fix:** The long term fix is to diagnose and resolve whatever firewall rules are causing the SSE events to be blocked before they can reach the Relay Proxy.

| [Previous Outbound Endpoints](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/outbound-endpoints.md) | [Next Load Balancing](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/load-balancing.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

#### Outbound requestsDirect link to heading(outbound-requests)

To learn more about what requests the Relay Proxy sends see [Endpoints](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/outbound-endpoints.md).

#### Debug modeDirect link to heading(debug-mode)

To enable debug logging, set the environment variable `DEBUG=true`. For more information on configuration, go to [Configuration reference](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/configuration.md).

#### Healthcheck endpointDirect link to heading(healthcheck-endpoint)

The Relay Proxy has a `/health` endpoint that can be queried to check the health of all the Relay Proxies dependencies. This can be hit using a request like this:

`curl https://localhost/health`

The response looks something like this:

```
{
 "environments": [
  {
   "id": "0000-0000-0000-0000-0000",
   "streamStatus": {
    "state": "CONNECTED",
    "since": 1687188451
   }
  },
  {
   "id": "0000-0000-0000-0000-0002",
   "streamStatus": {
    "state": "DISCONNECTED",
    "since": 1687188451
   }
  }

 ],
 "cacheStatus": "healthy"
}
```
- `id` is the environments ID.
- `state` represents the state of the Proxy -> SaaS feature flags stream for an environment:
 - `INITIALIZING` means the proxy is initializing a stream with SaaS feature flags for the environment.
 - `CONNECTED` means the proxy has a healthy stream connection with SaaS feature flags.
 - `DISCONNECTED` means the proxy has an healthy stream connection with SaaS feature flags and it will poll for changes.
- `since` represents the time that `state` was last updated.
- `cacheStatus` represents the state of the connection between the Proxy and the cache.

If you've configured a custom port using the PORT environment variable, your healthcheck should point at that port instead, for example, for port 10000 it would be set to:

If using a , the cache healthcheck verifies that Harness could successfully ping the Redis client.

There is a health entry for each environment you've configured the Relay Proxy with. This is displayed if your streaming connection for these environments is healthy. You can find which friendly environment identifier this UUID maps to by checking your proxy startup logs.

#### CURL RequestsDirect link to heading(curl-requests)

The Relay Proxy makes these requests to Harness SaaS on startup. Connected SDKs also make these requests to the Relay Proxy when they startup. As such, the requests can be used to help diagnose connection issues either outbound from the Relay Proxy, or inbound to it.

On startup, SDKS and the Relay Proxy make these four requests for each environment you have configured the proxy to connect to:
- /auth
- /feature-configs
- /target-segments
- /stream

You can find examples of how to send requests directly to these endpoints in our [Sample Requests](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/sample-curl-requests.md).