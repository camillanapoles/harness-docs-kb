---
title: "gate-metrics-not-available-to-the-monitoring-daemon"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/gate-metrics-not-available-to-the-monitoring-daemon.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

There are two issues related to Gate metrics not being available to the monitoring daemon.
- The first issue is that Gate requires auth for `/spectator/metrics` if auth is enabled, including from `localhost`.
- Secondly, Gate metrics are not available when Gate is on the same host as Deck but on a different path due to the generated metrics\_url being wrong \(i.e. Deck's URL is [https://myspinnaker.com](https://myspinnaker.com/) and Gate's URL is [https://myspinnaker.com/api/v1](https://myspinnaker.com/api/v1)\)

### CauseDirect link to heading(cause)

The first issue is that Gate requires auth for `/spectator/metrics` if auth is enabled, including from `localhost`. The second issue is because the generated metrics\_url for Gate does not take into context the value of the setting `server.servlet.context-path` in the file `profiles/gate-local.yml`.

| [Previous Front50 pods failing to start after upgrading Spinnaker version from 2.20.1 to 2.23.5](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/front50-pods-failing-to-start-after-upgrading-spinnaker-version.md) | [Next GCP error- code = PermissionDenied desc = Forbidden- HTTP status code 403; transport-](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/gcp-error-code-permissiondenied-desc-forbidden-http-status-code-403-transport.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.