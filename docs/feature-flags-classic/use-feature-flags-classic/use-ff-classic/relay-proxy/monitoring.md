---
title: "monitoring"
path: /feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/monitoring.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### Example QueriesDirect link to heading(example-queries)

To get started, here are some example promql queries that can be useful for monitoring how the proxy is performing.

Usecase

Promql query

Request Rate by Status Code

`sum by (code) (rate(ff_proxy_http_requests_total[5m]))`

Requests Rate by URL

`sum by (url) ( rate ( ff_proxy_http_requests_total[5m]))`

Cache Writes

`sum by (error) (rate(ff_proxy_redis_cache_write_count[5m]))`

Cache Reads

`sum by (error) (rate(ff_proxy_redis_cache_read_count[5m]))`

Cache Deletes

SSE Events Forwarded

`sum by (error) (rate(ff_proxy_sse_publish[5m]))`

SSE Streams Closed

`sum by (error) (rate(ff ff_proxy_sse_stream_close[5m]))`

As well as counter metrics, the proxy also exposes a number of histogram metrics that can be used to monitor request duration, payload sizes, and how long interactions with the cache take. If you are unfamiliar with histogram metrics, we recommend reading [this article](https://grafana.com/blog/2020/06/23/how-to-visualize-prometheus-histograms-in-grafana/) for help with visualising histograms.

### Example Prometheus ConfigurationDirect link to heading(example-prometheus-configuration)

Below is an example prometheus configuration that can be used to scrape metrics from the proxy.

```
global:
 scrape_interval:   10s
 evaluation_interval: 10s

scrape_configs:
 - job_name: 'prometheus'
  scrape_interval: 30s
  static_configs:
   - targets: ['localhost:7000']
```
### Metrics exposedDirect link to heading(metrics-exposed)

Below is a list of all the prometheus metrics exposed by the proxy.

Name

Type

Labels

Description

ff\_proxy\_http\_requests\_total

counter

**code**: The HTTP response code

**method**: The HTTP method used for the request

**url**: The requests URL

Records the number of requests to an endpoint

ff\_proxy\_http\_requests\_duration

histogram

Records the request duration for an endpoint

ff\_http\_requests\_content\_length\_histogram

Records the value of the Content-Length header for an HTTP request

ff\_proxy\_metrics\_forwarded

**error**: Indicates if an error occurred during forwarding

Tracks the number of metrics forwarded from the proxy to SaaS Feature Flags

ff\_proxy\_sdk\_usage

**envID**: The environment ID

**sdk\_language**: The programming language of the SDK

**sdk\_type**: The type of the SDK \(e.g., server, client, mobile\)

**sdk\_version**: The version of the SDK

Tracks what SDKs are using the FF proxy

ff\_proxy\_sse\_publish

**api\_key**: The API key used for authentication

**environment**: The environment ID

**error**: Indicates whether an error occurred during event forwarding

Records the number of Server-Sent Events \(SSE\) the proxy has received and forwarded on to clients

ff\_proxy\_sse\_stream\_close

Records the number of times the proxy closes an SSE stream

ff\_proxy\_redis\_cache\_read\_count

**error**: Indicates if an error occurred during the read operation

**key**: The cache key used for the read operation

Tracks how many reads are made to the cache

ff\_proxy\_redis\_cache\_write\_count

**error**: Indicates whether an error occurred during the write operation

**key**: The cache key

Tracks how many writes are made to the cache

ff\_proxy\_redis\_cache\_remove\_count

Tracks how many deletes are made to the cache

ff\_proxy\_redis\_cache\_delete\_duration

N/A

Tracks how long delete operations to the cache take

ff\_proxy\_redis\_cache\_write\_duration

Tracks how long write operations to the cache take

ff\_proxy\_redis\_cache\_read\_duration

| [Previous Load Balancing](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/load-balancing.md) | [Next Use Offline Mode](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/offline.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The proxy uses [Prometheus](https://prometheus.io/docs/introduction/overview/) for recording metrics that can be used to understand how the proxy is behaving and performing. You can view and scrape these metrics by hitting the proxy's `/metrics` endpoint. For example, if you're running the proxy locally on port 7000, you can view the metrics it exposes by making the following request:

`$ curl localhost:7000/metrics`