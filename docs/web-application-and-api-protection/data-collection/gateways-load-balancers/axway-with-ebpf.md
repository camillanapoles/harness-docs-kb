---
title: "axway-with-ebpf"
path: /web-application-and-api-protection/data-collection/gateways-load-balancers/axway-with-ebpf.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Ensure the following prerequisites are met:

### System requirementsDirect link to heading(system-requirements)
1. **Virtual Machines \(VMs\):**
  - **VM1:** Hosts the Traceable Platform Agent \(TPA\).
  - **VM2:** Hosts eBPF and the Axway Gateway.
2. **Network Access:** Ensure both VMs can communicate over the required ports.

### Files and configurationDirect link to heading(files-and-configuration)
1. **Certificates:** Obtain the required TLS certificates:
  - `domain.key`
  - `domain.crt`
  - `root_ca.crt`
2. **eBPF Override Config File:** Create an `override-config.yaml` file with necessary process inclusion settings.

### Software dependenciesDirect link to heading(software-dependencies)
1. Install Java and other necessary runtime dependencies on VM2.
2. Download the `install.sh` script file from Traceable’s [download](https://downloads.traceable.ai/#install/traffic-mirroring/linux/latest/) site.

### PermissionsDirect link to heading(permissions)

Ensure you have administrative access to both VMs.

### AssumptionsDirect link to heading(assumptions)

It is assumed that you already have a working Axway setup.
* * *

## Installation and configurationDirect link to heading(installation-and-configuration)

Follow the steps below to install and configure Axway with eBPF TLS:

### Step 1: Install the Traceable Platform Agent \(TPA\) on VM1Direct link to heading(step-1-install-the-traceable-platform-agent-tpa-on-vm1)
1. Refer to the TPA [installation](../../../web-application-and-api-protection/installation/installation.md) documentation.
2. Start the TPA and verify it is running correctly. Make a note of the IP address of the Traceable Platform agent.

### Step 2: Set up eBPF on VM2Direct link to heading(step-2-set-up-ebpf-on-vm2)
1. **Install eBPF:**
  - Create an override configuration file named `override-config.yaml` with the following content:
The `include_process` configuration is used to identify the Axway API Gateway process. The process name \(`exec_name`\) might vary and can be customized. The arguments in the process name are dependent on how the Axway API Gateway instance is configured at startup.
   1. Run the command:
   2. Review the output to find the name of your APIM instance and its associated arguments.
   3. Update the configuration file accordingly to match your environment, ensuring the correct gateway process is included.
  - Run the installation command:
  - After running the installation command, the eBPF configuration file at `/etc/traceable/ebpf-tracer` will be updated with the `include_processes` content.
2. **Start eBPF Service.**

### Step 3: Configure TLS between TPA and eBPFDirect link to heading(step-3-configure-tls-between-tpa-and-ebpf)
1. **On VM1 \(TPA\):**
  - Edit the TPA configuration file to include paths to the TLS certificates \(`domain.key`, `domain.crt`, `root_ca.crt`\). Example configuration:
  - Restart the TPA service.
2. **On VM2 \(eBPF\):**
  - Copy `root_ca.crt` from VM1 to VM2.
  - Update the eBPF configuration file located at `/etc/traceable/ebpf-tracer` to include the path to `root_ca.crt`. Example configuration:
  - Restart the eBPF service.

### Step 4: Verify the setupDirect link to heading(step-4-verify-the-setup)
1. Generate traffic by accessing the Axway Gateway URL:
2. Confirm that TLS traffic is captured and spans are visible in the Traceable platform.
* * *

## TroubleshootingDirect link to heading(troubleshooting)
- **Certificate Errors:** Ensure that all certificate paths are correctly configured on both VMs.
- **Service Startup Failures:** Check logs for the TPA and eBPF services to identify issues.
- **Traffic Not Captured:** Verify network connectivity between VMs and check eBPF inclusion rules.

| [Previous Deployment using CloudFormation](../../../web-application-and-api-protection/data-collection/gateways-load-balancers/aws/deployment-using-terraform-and-cloudformation/deployment-using-cloudformation.md) | [Next Boomi](../../../web-application-and-api-protection/data-collection/gateways-load-balancers/boomi.md) |

Last updated 1 month ago

Was this helpful?
```bash
ps -a | grep vshell
```
```
include_processes:
  - exec_name: vshell
    cmdline_args:
      - "regex:<Replace_with_relevant_argument>"
```
```bash
sudo ./install.sh ebpf-only -s axway-ebpfservice --tpa-endpoint xx.xxx.xxx.xx  --override-config-file "override-config.yaml"
```
```
sudo systemctl start traceable-ebpf-tracer
```
```
tls_server:
  endpoint: "0.0.0.0:5443"
  key_file: "/home/ubuntu/domain.key"
  cert_file: "/home/ubuntu/domain.crt"
  root_cert_file: "/home/ubuntu/root_ca.crt"
  idle_timeout: 60
  disable_keep_alive: false
```
```
agent_config:
  secure: true
  ca_cert_file: "/home/ubuntu/root_ca.crt"
reporting:
  endpoint: "<Replace_with_IP_address>:5443"
  trace_reporter_type: "OTLP"
```
```
https://<Axway_IP>:8075
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides step-by-step instructions for integrating Axway, a leading API management solution, with Traceable using eBPF TLS traffic mirroring. Axway enables organizations to securely manage, monitor, and scale their API integrations, while Traceable’s eBPF integration allows for secure traffic mirroring and enhanced observability into TLS-encrypted communications. This setup helps organizations monitor API traffic in real-time, identify security risks, and capture spans and metrics without impacting performance.

**Supported Versions:**
- Traceable Platform Agent \(TPA\): Version 1.48.0 and later
- eBPF: Version 16 and later