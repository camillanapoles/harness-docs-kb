---
title: "permissions"
path: /resilience-testing/chaos-testing/chaos-faults/linux/permissions.md
depth: 4
in_degree: 21
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure:** You know whether the infrastructure on each host was installed with the **Root User** or **Non-Root User** option. Go to to compare them.
* * *

## Basic and advanced faultsDirect link to heading(basic-and-advanced-faults)

Every Linux fault page states whether the fault is basic or advanced under **Permissions**.
- **Basic faults** run as the infrastructure service user. They work with a root or a non-root install.
- **Advanced faults** change host-level state such as `tc` queueing disciplines, `iptables` rules, `systemd` units, or the system clock. They need the infrastructure installed with the **Root User** option, so that the service runs as the `root` user and `root` group.

Class

Faults

Why

Basic

CPU, memory, and disk IO stress, disk fill, FS fill, process kill, and every JVM fault

They run workloads or signal processes the service user can reach

Advanced

Network corruption, duplication, latency, loss, and rate limit

They manage the `tc` queueing discipline on a network interface

API block, latency, modify body, modify header, and status code

They install `iptables` redirects and bind the proxy port

DNS error and DNS spoof

They bind the DNS interceptor port and rewrite the resolver configuration

Service restart

It stops and starts `systemd` units

Time chaos

It changes the system clock
* * *

## Other host requirementsDirect link to heading(other-host-requirements)

Some Linux faults also need the following on the target host:
- **Executable**`/tmp`**:** API faults run a proxy binary and DNS faults run an interceptor binary from `/tmp`, so `/tmp` must not be mounted with `noexec`. Check with `findmnt -l | grep noexec | grep /tmp`, and remount it with `sudo mount /tmp -o remount,exec`.
- **JVM attach:** JVM faults attach to the target Java process, so the infrastructure service must be allowed to attach to it: the same user namespace, and no AppArmor profile that blocks the attach.
- **Outbound access:** The infrastructure reaches Harness over port 443. Probes that check application health also need outbound access from the host to those endpoints.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

An advanced Linux fault fails with "operation not permitted"

The infrastructure runs as a non-root user. Reinstall it with the **Root User** option on that host. Go to [Linux infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to reinstall.

A JVM fault cannot attach to the Java process

The infrastructure service is not allowed to attach to the process: it runs in a different user namespace, or an AppArmor profile blocks the attach. Check that `PID` or `STARTUP_COMMAND` resolves to the running Java process, and that `JAVA_HOME` points to a JDK that matches the major version of the target JVM.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Linux](../../../../resilience-testing/chaos-testing/chaos-faults/linux.md) to choose a fault.

| [Previous Linux](../../../../resilience-testing/chaos-testing/chaos-faults/linux.md) | [Next Linux API Block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux faults run with the privileges of the Linux chaos infrastructure service on the target host. The user the service runs as, root or non-root, decides which faults the host can run. No cloud credentials are needed.