---
title: "cache-options"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/cache-options.md
depth: 4
in_degree: 4
out_degree: 3
images_b64: 0
---
### In memory cacheDirect link to heading(in-memory-cache)

By default, the Relay Proxy will store all flag data in memory on startup.

#### FAQsDirect link to heading(faqs)
- **What happens if network connection is lost?**
If connection is lost to Harness servers, the Relay Proxy will continue to serve the cached values to connected SDKs.
It will continue to attempt to reconnect, and once connection is established, will sync down the latest data then continue as normal.
- **What happens if changes are made on SaaS while connection is lost?**
Once connection is reestablished with SaaS all flag data is pulled down again. This means even if changes were made on SaaS e.g. flag toggles during the outage they will be picked up once connection is reestablished.
- **What happens if no network connection is available on startup?**
The main potential issue with running in memory mode is that when the proxy is restarted it will lose all cached data. This means if no connection can be established at the time of startup the Relay Proxy won't be able to serve flags to connected sdks.
This issue can be avoided by connecting to a redis cache for persistent storage, see below for more details.

### Redis cacheDirect link to heading(redis-cache)

You can optionally configure the Relay Proxy to store flag data in redis. See [configuration](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/configuration.md) for details on setting this up.

The Relay Proxy does not currently support clustered Redis or Redis Sentinel.

#### FAQsDirect link to heading(faqs-1)

**Can the Relay Proxy be connected to an Elasticache redis instance?**

Yes. Relay Proxy can connect to Elasticache redis instances as long as cluster mode is disabled.

**Can I connect to Redis instances which have TLS enabled?**

Yes. To connect to a redis instance which has TLS enabled you just need to prepend the REDIS\_ADDRESS location with `rediss://` e.g. `rediss://localhost`.

**What happens if network connection is lost?**

If connection is lost to Harness servers the Relay Proxy will continue to serve the cached values to connected sdks.

It will continue to attempt to reconnect and once connection is established will sync down the latest data then continue as normal.

**What happens if changes are made on SaaS while connection is lost?**

Once connection is reestablished with SaaS all flag data is pulled down again. This means even if changes were made on SaaS e.g. flag toggles during the outage they will be picked up once connection is reestablished.

**What happens if no network connection is available on startup?**

If the Relay Proxy has previously store flag data in redis then even with no connection to Harness servers it will startup successfully using the cached data and serve connected sdks.

This will essentially launch the Relay Proxy in offline mode, as it will not regain connection once internet connection is restored.

| [Previous Enable TLS](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/tls.md) | [Next Inbound Endpoints](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/inbound-endpoints.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.