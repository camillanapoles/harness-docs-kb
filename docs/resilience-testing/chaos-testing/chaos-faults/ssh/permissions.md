---
title: "permissions"
path: /resilience-testing/chaos-testing/chaos-faults/ssh/permissions.md
depth: 4
in_degree: 0
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure is installed. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one.
- **Target host access:** You can create or change a user on the target host.
* * *

## Chaos infrastructureDirect link to heading(chaos-infrastructure)

SSH faults run with the of the chaos runner. They read the script ConfigMaps and the SSH secret in the chaos runner namespace, which the core permissions already allow. SSH faults need no container privileges.
* * *

## Target hostDirect link to heading(target-host)

The fault logs in as `USERNAME` and runs your scripts with that user's privileges. The fault does not elevate privileges on its own.
- **Scripts that change host-level state:** Commands such as `tc`, `iptables`, and `systemctl` need root. Grant `USERNAME` `sudo` access, with `NOPASSWD` for the commands the scripts run, or use the root account.
- **Least privilege:** Limit `sudo` to the commands your chaos and abort scripts use, rather than granting full root access.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

An SSH fault script fails with "sudo: a password is required"

`USERNAME` has `sudo` access but not without a password, and the fault runs non-interactively. Add a `NOPASSWD` rule in `/etc/sudoers.d/` for the commands the scripts run.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [SSH](../../../../resilience-testing/chaos-testing/chaos-faults/ssh.md) to choose a fault.

| [Previous SSH](../../../../resilience-testing/chaos-testing/chaos-faults/ssh.md) | [Next SSH Chaos](../../../../resilience-testing/chaos-testing/chaos-faults/ssh/ssh-chaos.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

SSH faults need permissions in two places: the Kubernetes chaos infrastructure that runs the fault, and the target host the scripts run on.