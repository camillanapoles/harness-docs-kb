---
title: "autostopping-troubleshooting"
path: /troubleshooting/cloud-cost-management/autostopping-troubleshooting.md
depth: 2
in_degree: 1
out_degree: 1
images_b64: 0
---
### Access AutoStopping rule logsDirect link to heading(access-autostopping-rule-logs)

To access rule logs, complete the following steps:
1. In the Harness application, navigate to **Cloud Costs**.
2. Select **AutoStopping Rules**.
3. Select the rule that you want to troubleshoot.

You can view the logs on the **Summary** tab.

The AutoStopping rule logs include entries for the following issues:
- Permission errors
- Fixed-schedule discrepancies
- Virtual machine \(VM\) start and stop errors
- Kubernetes \(K8s\) workload scaling issues
- Traffic detection errors
- Configuration errors

Review the logs to identify and address the issue.

### AutoStopping Proxy logsDirect link to heading(autostopping-proxy-logs)

The AutoStopping proxy contains these three services:
1. Envoy
2. LW Proxy
3. TCP Proxy

The AutoStopping proxy logs show network and application programming interface \(API\) issues. They include unreachable networks, closed security groups, and invalid or expired API tokens.

Access the VM through Secure Shell \(SSH\) to get logs for each service. Run the command for the service:

#### EnvoyDirect link to heading(envoy)

#### LW ProxyDirect link to heading(lw-proxy)

#### TCP ProxyDirect link to heading(tcp-proxy)

[Previous Troubleshooting Cloud & AI Cost Management](../../troubleshooting/cloud-cost-management.md)

Last updated 2 months ago

Was this helpful?
```bash
journalctl -u envoy
```
```bash
journalctl -u lw_proxy
```
```bash
journalctl -u lw_tcp_proxy
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Access rule logs to troubleshoot AutoStopping rule and proxy issues.