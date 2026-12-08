---
title: "database-crash"
path: /self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/database-crash.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
### TroubleshootingDirect link to heading(troubleshooting)

If the errors persist after you update the limits, check the following:
- **Changes not taking effect after reboot:**
Ensure you edited `/etc/systemd/system.conf` \(not `/etc/systemd/user.conf`\), and that there are no syntax errors.
- **Still seeing "Too many files open" errors:**
Confirm the limits by checking:

| [Previous Troubleshooting](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting.md) | [Next Check MongoDB health](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/check-mongodb-health.md) |

Last updated 1 month ago

Was this helpful?
```bash
ulimit -n
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When running databases on the Self-Managed Enterprise Edition, you may encounter errors such as **"Too many files open"**. These errors typically occur when the system file descriptor or process limits are too low.

To resolve this, follow the steps below to increase system limits \(`ulimit`\):

#### Steps to update system limitsDirect link to heading(steps-to-update-system-limits)

To update the system limits, do the following:
1. Open the system configuration file:
```
sudo nano /etc/systemd/system.conf
```
2. Modify or add the following parameters:
```
DefaultLimitNOFILE=1048576
DefaultLimitNPROC=1000000
DefaultLimitSTACK=8388608
```
These values were initially unset \(empty\) and have been updated following MongoDB's best practice recommendations.
3. Reload the system daemon to apply the configuration:
```
sudo systemctl daemon-reexec
```
4. Reboot the machine:
```
sudo reboot
```