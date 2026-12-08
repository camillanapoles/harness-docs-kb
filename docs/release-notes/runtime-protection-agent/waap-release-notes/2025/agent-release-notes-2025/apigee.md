---
title: "apigee"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/apigee.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
## 1.37.0 — 27^th^ SeptemberDirect link to heading(id-1.37.0-27th-september)

### Resolved IssuesDirect link to heading(resolved-issues)

#### Fix Body Capture When Body Exceeds maxBodySize LimitDirect link to heading(fix-body-capture-when-body-exceeds-maxbodysize-limit)

Resolved an issue where request or response bodies were not being captured when the body size exceeded the configured `maxBodySize` limit. The agent now ensures proper capture even for oversized payloads.

#### Fix URL Query Parameters Not Being CapturedDirect link to heading(fix-url-query-parameters-not-being-captured)

Resolved an issue where query parameters in the request URL were omitted from captured data. The agent now reliably includes query parameters in all captured requests.
* * *

## 1.36.0 — 3^rd^ JulyDirect link to heading(id-1.36.0-3rd-july)

### UpdateDirect link to heading(update)

#### Add JavaScript Callout Policy Export Option for BlockingDirect link to heading(add-javascript-callout-policy-export-option-for-blocking)

Apigee Agent now supports exporting blocking policies using the JavaScript Callout policy. This allows greater flexibility for customizing blocking behavior within Apigee by leveraging JavaScript logic in policy execution. For more information, see the [Apigee Blocking Policy](../../../../../web-application-and-api-protection/data-collection/gateways-load-balancers/apigee/apigee-blocking-policy.md) topic.
* * *

## 1.35.0 — 19^th^ FebruaryDirect link to heading(id-1.35.0-19th-february)

Traceable’s Apigee agent’s 1.35.0 release provides the following:

### UpdateDirect link to heading(update-1)

#### Support for Multiple Environments in the Same TPADirect link to heading(support-for-multiple-environments-in-the-same-tpa)

The Apigee agent now supports specifying an environment as part of the Apigee configuration. This allows multiple environments to be managed within the same Traceable Platform Agent \(TPA\) deployment.
- **New Configuration Variable:** `ta_environment_name`
* * *

## 1.34.0 — 28^th^ FebruaryDirect link to heading(id-1.34.0-28th-february)

Traceable’s Apigee agent’s 1.34.0 release provides the following:

### UpdateDirect link to heading(update-2)

Added support for custom blocking messages, status codes, and response headers from the Traceable Platform Agent \(TPA\). This allows for more customizable responses when API requests are blocked.
* * *

## 1.33.0 — 17^th^ JanuaryDirect link to heading(id-1.33.0-17th-january)

Traceable’s Apigee agent’s 1.33.0 provides the following:

### UpdateDirect link to heading(update-3)
- **Dynamically Configure Traceable Policy Using Context Variables**
This release introduces the ability to configure the Traceable policy in Apigee using dynamic context variables. Users can now specify context variable names in the configuration, enabling the policy to fetch and use values dynamically at runtime.
**Example Usage:**
To dynamically set the service name, configure the `ta_service_name_var` property to reference a context variable:
In this example, the service name is dynamically set to the value of the `api.name` context variable.

| [Previous eBPF](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/ebpf.md) | [Next AWS API gateway](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/aws-api-gateway.md) |

Last updated 5 days ago

Was this helpful?
```
<Property name="ta_service_name_var">api.name</Property>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.