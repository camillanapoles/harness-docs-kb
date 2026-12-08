---
title: "linux"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux.md
depth: 4
in_degree: 3
out_degree: 15
images_b64: 0
---
## Required binariesDirect link to heading(required-binaries)

Install these binaries in each target guest before you run the fault:

Faults

Binaries in the guest

CPU hog, memory hog, and IO stress

`stress-ng`, and `pkill` to stop it on abort

Network latency, network loss, and network rate limit

`tc`, from the `iproute2` package on Ubuntu. CentOS and RHEL guests need the `tc` command installed.

DNS chaos

The `dns_interceptor` binary, and `iptables`

HTTP latency, HTTP reset peer, and HTTP response modify

`toxiproxy-server` and `toxiproxy-cli`, `iproute2`, and `iptables`

```bash
curl -LO https://app.harness.io/public/shared/tools/chaos/linux/stress-ng-amd64-v0.14.02
mv stress-ng-amd64-v0.14.02 stress-ng
chmod +x stress-ng
sudo mv stress-ng /usr/local/bin/
```
```bash
curl -LO https://app.harness.io/public/shared/tools/chaos/utils/toxiproxy/toxiproxy-server-linux-amd64.tar.gz
tar -zxvf toxiproxy-server-linux-amd64.tar.gz
chmod +x toxiproxy-server
sudo mv toxiproxy-server /usr/local/bin/

curl -LO https://app.harness.io/public/shared/tools/chaos/utils/toxiproxy/toxiproxy-cli-linux-amd64.tar.gz
tar -zxvf toxiproxy-cli-linux-amd64.tar.gz
chmod +x toxiproxy-cli
sudo mv toxiproxy-cli /usr/local/bin/
```
* * *

## FaultsDirect link to heading(faults)

Fault

What it does

Failure type

Reversible

[VMware CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-cpu-hog.md)

Consumes CPU on a Linux VM

Resource

Yes

[VMware DNS chaos](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-dns-chaos.md)

Fails DNS resolution for target hostnames on a Linux VM

Network

[VMware HTTP latency](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-latency.md)

Adds latency to HTTP responses on a port of a Linux VM

HTTP and API

[VMware HTTP reset peer](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-reset-peer.md)

Resets HTTP connections on a port of a Linux VM

[VMware HTTP response modify](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-response-modify.md)

Rewrites the status code, body, or headers of HTTP responses on a Linux VM

[VMware IO stress](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-io-stress.md)

Generates file system IO load on a Linux VM

[VMware memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-memory-hog.md)

Consumes memory on a Linux VM

[VMware network latency](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-latency.md)

Adds latency to outbound traffic on a Linux VM

[VMware network loss](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-loss.md)

Drops a percentage of outbound packets on a Linux VM

[VMware network rate limit](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-rate-limit.md)

Limits outbound bandwidth on a Linux VM

[VMware process kill](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-process-kill.md)

Kills processes by PID on a Linux VM

State

Partial

[VMware service stop](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-service-stop.md)

Stops systemd services on a Linux VM
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A Linux VM fault fails with "command not found" in the guest

The binary the fault uses is not installed, or it is not on the `PATH` of `VM_USER_NAME`. Install it from , and check with `which <binary>` as that user.

A Linux VM fault leaves a stress process or traffic rule behind after an abort

The fault could not reach the guest to clean up, for example because VMware Tools stopped. Sign in to the guest and remove it: `sudo pkill -f stress-ng` for stress faults, `sudo tc qdisc del dev <interface> root` for network faults, or, for HTTP faults, the redirect rule for `TARGET_SERVICE_PORT` that `sudo iptables -t nat -L --line-numbers` lists, with `sudo iptables -t nat -D <chain> <rule-number>`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to to give the guest user the rights each fault needs.
- Go to [VMware fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store the vCenter and guest credentials.
- Go to [VMware](../../../../resilience-testing/chaos-testing/chaos-faults/vmware.md) to browse other VMware faults.

| [Previous VMware VM Power Off \(by Name\)](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff-by-name.md) | [Next VMware CPU Hog](../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-cpu-hog.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux VM faults run inside a Linux guest on vCenter. The fault signs in to the guest through VMware Tools Guest Operations and runs its commands there, so the guest needs no chaos agent, only VMware Tools and the binaries below. Use them to test a VM workload on vSphere without installing the Linux chaos infrastructure.