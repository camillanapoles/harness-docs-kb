---
title: "virtual-machine"
path: /harness-platform/new-experience/harness-platform-resources/references/network-and-security/cloud-private-connectivity/virtual-machine.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Before you deploy a private connectivity appliance on an Ubuntu VM, ensure you have the following:
- A fresh Ubuntu 24.04 AMD64 VM that can reach the private services and any private DNS resolver.
- Root or passwordless `sudo` access.
- Outbound access listed in .
- A valid mode-`0600` `appliance.authkey` obtained from .
- The actual CIDRs for a subnet router and configured domains for an App Connector.

The VM needs no public inbound port. Keep its normal management path separate from the Tailscale data path.
* * *

## Install and enroll the applianceDirect link to heading(install-and-enroll-the-appliance)

1

### Install TailscaleDirect link to heading(install-tailscale)

Run on the VM:

```bash
set -euo pipefail
. /etc/os-release
test "$ID" = ubuntu
test "$VERSION_CODENAME" = noble
sudo install -d -m 0755 /usr/share/keyrings
curl -fsSL \

 https://pkgs.tailscale.com/stable/ubuntu/noble.noarmor.gpg \

 | sudo tee /usr/share/keyrings/tailscale-archive-keyring.gpg >/dev/null
curl -fsSL \

 https://pkgs.tailscale.com/stable/ubuntu/noble.tailscale-keyring.list \

 | sudo tee /etc/apt/sources.list.d/tailscale.list >/dev/null
sudo apt-get update
apt-cache madison tailscale
```
Install the exact version approved by Harness and your network owner:

```php
TAILSCALE_PACKAGE_VERSION='<approved-version>'
sudo apt-get install "tailscale=$TAILSCALE_PACKAGE_VERSION"
sudo apt-mark hold tailscale
sudo systemctl enable --now tailscaled
tailscale version
```
Keep the selected package version pinned until you are ready to upgrade it.

2

### Enable IP forwardingDirect link to heading(enable-ip-forwarding)

Subnet routing and App Connector routing require forwarding:

```bash
printf '%s\n' \

 'net.ipv4.ip_forward = 1' \

 'net.ipv6.conf.all.forwarding = 1' \

 | sudo tee /etc/sysctl.d/99-harness-private-connectivity.conf >/dev/null
sudo sysctl --system
sysctl net.ipv4.ip_forward net.ipv6.conf.all.forwarding
```
If IPv6 is intentionally disabled throughout the customer network, omit the IPv6 setting and confirm that no configured application requires an IPv6 destination.

3

### Stage the enrollment keyDirect link to heading(stage-the-enrollment-key)

Transfer `appliance.authkey` through the approved secret manager, then run:

```bash
set -euo pipefail
set +x
sudo install -m 0600 /path/from/secret-manager/appliance.authkey \

 /run/harness-pc.authkey
```
The next step reads the key from that file. Do not put the key itself in a command argument.

4

### Enroll one appliance roleDirect link to heading(enroll-one-appliance-role)

Choose exactly one tab. Replace every example CIDR and hostname.

```bash
sudo tailscale up --auth-key=file:/run/harness-pc.authkey \

 --accept-dns=false --accept-routes=false \

 --advertise-routes=10.77.0.0/24 \

 --hostname="harness-subnet-$(hostname -s)"
```
Use comma-separated CIDRs for multiple ranges. Every advertised CIDR must be fully contained in the Harness `advertiseRoutes` configuration.

--advertise-connector \

--hostname="harness-app-connector-$(hostname -s)"
```bash
The VM's own resolver must resolve every domain configured in Harness. Do not add static routes unless this VM is intended to be combined.

 --advertise-connector --advertise-routes=10.77.0.0/24 \

 --hostname="harness-combined-$(hostname -s)"
```
Use comma-separated CIDRs for multiple static ranges. Confirm that the same VM can reach both the subnets and configured application domains.

Finish the enrollment:

```bash
sudo tailscale set --auto-update=false
sudo rm -f /run/harness-pc.authkey
sudo tailscale status
sudo tailscale netcheck
```
Keep `--accept-dns=false` and `--accept-routes=false`. Do not add customer-selected tags. Exit nodes are unsupported: never add `--advertise-exit-node` or advertise `0.0.0.0/0`, `::/0`, or `*`.

5

### Verify appliance connectivityDirect link to heading(verify-appliance-connectivity)

For a subnet router, verify private reachability and the selected local route. Use the service hostname while connecting to its private IP:

```bash
ip route get 10.77.0.10
curl --fail --noproxy '*' --max-time 30 \

 --resolve service.internal.example.com:443:10.77.0.10 \

 https://service.internal.example.com/health
```
For an App Connector, verify that the VM resolves the exact configured name through its normal resolver:

```bash
getent ahosts app.internal.example.com
curl --fail --noproxy '*' --max-time 30 \

 https://app.internal.example.com/health
```
Replace the example IP and hostname with your service values. For request failures, see .

Tailscale stores the device identity under `/var/lib/tailscale`. Retain that directory across restarts and maintenance.

Next, , using a configured domain for App Connector traffic.
* * *

## Replace or retire a VMDirect link to heading(replace-or-retire-a-vm)

Bring the replacement online and verify it from a fresh Harness Cloud VM before withdrawing the old appliance. On the old VM, run:

Verify that the new appliance carries the intended route. Preserve the old state until the change is accepted. A broader route on another appliance is not equivalent failover for a more-specific route.

To upgrade Tailscale, confirm the target version with Harness Support, then unhold, install that version, and hold it again:
* * *

## Next stepsDirect link to heading(next-steps)
- : Enable private access from a Harness Cloud VM.
- [API and troubleshooting reference](../../../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/cloud-private-connectivity/reference.md): Credential renewal and diagnostics.

| [Previous Deploy appliances on Kubernetes](../../../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/cloud-private-connectivity/kubernetes.md) | [Next Cloud Private Connectivity API and troubleshooting](../../../../../../harness-platform/new-experience/harness-platform-resources/references/network-and-security/cloud-private-connectivity/reference.md) |

Last updated 7 days ago

Was this helpful?
```bash
sudo tailscale set --advertise-connector=false --advertise-routes=
sudo tailscale down
```
```html
sudo apt-mark unhold tailscale
sudo apt-get install "tailscale=<approved-version>"
sudo apt-mark hold tailscale
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Note**

Cloud Private Connectivity requires enablement by Harness.

Kubernetes is the recommended deployment. Use this procedure when a Kubernetes cluster is unavailable. Each Ubuntu 24.04 VM becomes one persistent subnet router, App Connector, or combined appliance.