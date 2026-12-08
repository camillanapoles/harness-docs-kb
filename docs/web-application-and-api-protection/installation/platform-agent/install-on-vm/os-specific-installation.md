---
title: "os-specific-installation"
path: /web-application-and-api-protection/installation/platform-agent/install-on-vm/os-specific-installation.md
depth: 4
in_degree: 9
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Agent support matrix**: Before proceeding with the installation, view the [Agent Support Matrix](../../../../web-application-and-api-protection/agent-support-and-cli-compatibility/agent-support-matrix.md).
- You would require an **Agent token** to proceed with Platform agent installation. Complete the following steps to generate a unique Agent token:
 1. Log in to your Traceable account.
 2. Navigate to **Settings** \(\) → **Account** → **Agent Tokens**.
 3. Click on **Generate Token**.

Copy and save the generated token, as you cannot reaccess it. You can only edit or delete the name of the token. This token is used in the steps detailed below. If this token is deleted from Traceable Platform \(UI\), the communication between the Traceable Platform agent and Traceable Platform \(UI\) will break. In such a case, generate and update a new token in the Platform agent.
* * *

## RHEL/Amazon Linux 2 \(CentOS\)Direct link to heading(rhel-amazon-linux-2-centos)

The following instructions apply to RHEL \(supported major versions\) and Amazon Linux 2.
These steps will guide you through:
1. Setting up the Traceable repository
2. Selecting the version of the Traceable agent
3. Installing the Traceable agent
4. Configuring the Traceable agent
5. Starting the Traceable agent
6. Verifying the installation
* * *

### Set up the repositoryDirect link to heading(set-up-the-repository)

Enter the following command to set up the Traceable repository:

```
sudo vi /etc/yum.repos.d/traceable.repo
```
Paste the following contents \(type `i` to enter edit mode\):

```
[traceable]
name=Traceable repository
baseurl=https://packages.traceable.ai/centos[7|8]/
enabled=1
gpgcheck=0
```
Replace `[7|8]` with the version of CentOS/RHEL you are using. Run:

to determine the correct version. For example:

Hold down **Shift \+ ZZ** to exit the Vi editor.

### Install Traceable agentDirect link to heading(install-traceable-agent)

### Configure Traceable agentDirect link to heading(configure-traceable-agent)

#### Set the refresh tokenDirect link to heading(set-the-refresh-token)

Add the refresh token to the following file \(copied from the *Before You Begin* section\):

Hold down **Shift \+ ZZ** to exit Vi editor.

#### Reload systemdDirect link to heading(reload-systemd)

#### Set the environment variableDirect link to heading(set-the-environment-variable)

Enter the following, then exit the editor:

#### Platform agent connection through a proxyDirect link to heading(platform-agent-connection-through-a-proxy)

If connecting through a transparent proxy, add the following along with the `TA_ENVIRONMENT` setting:

If credentials are required:

### Start TraceableDirect link to heading(start-traceable)

### Add Traceable to system startupDirect link to heading(add-traceable-to-system-startup)

### Verify installationDirect link to heading(verify-installation)

Ensure no `ERROR` logs are present and that a *Started metric exporter* message appears:

## UbuntuDirect link to heading(ubuntu-1)

The instructions to install Traceable agent are compatible with Ubuntu 18.04, 20.04, and 22.04. Complete the following steps to install the Traceable agent:
1. Set up the repository
2. Install Traceable agent
3. Configure Traceable agent
4. Start Traceable agent
5. Verify installation

### Set up the repositoryDirect link to heading(set-up-the-repository-1)
* * *

### Install TraceableDirect link to heading(install-traceable)
* * *

### Configure TraceableDirect link to heading(configure-traceable)

Configuring Traceable involves the following two steps:
1. Editing the `config.yam` file
2. Reloading `systemd` service

#### Set the refresh tokenDirect link to heading(set-the-refresh-token-1)

Add the refresh token to the file below

#### Reload systemdDirect link to heading(reload-systemd-1)

Enter the following command to reload the `systemd` service:

#### Set the environment variableDirect link to heading(set-the-environment-variable-1)

Enter the following command to set the environment variable:

Enter the following command to start the Traceable agent:
* * *

### Platform agent connection through a proxyDirect link to heading(platform-agent-connection-through-a-proxy-1)

If the Traceable Platform agent is connecting to the Traceable Platform through a transparent proxy, you can add the following environment variable along with `TA_ENVIRONMENT` setting:

If the proxy server requires a username and password, include the credentials as shown below:
* * *

### Add Traceable to the system startupDirect link to heading(add-traceable-to-the-system-startup)

Enter the following command to add a Traceable agent to `systemd` startup:
* * *

### Verify installationDirect link to heading(verify-installation-1)

Enter the following command to verify a successful installation of the Traceable agent:

Ensure no `ERROR` logs are present,, and a `Started metric exporter` message appears in the logs

| [Previous Installation using script](../../../../web-application-and-api-protection/installation/platform-agent/install-on-vm/installation-using-script.md) | [Next Kubernetes](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes.md) |

Last updated 1 month ago

Was this helpful?

```bash
rpm -E %{rhel}
```
```
[traceable]
name=Traceable repository
baseurl=https://packages.traceable.ai/centos7/
enabled=1
gpgcheck=0
```
```
sudo yum install traceable
```
```
sudo vi /etc/traceable/agent/token
```
```
sudo systemctl daemon-reload
```
```
sudo systemctl edit traceable
```
```
[Service]
Environment="TA_ENVIRONMENT=<expected environment>"
```
```html
Environment="http_proxy=http://<address>:<port>"
Environment="https_proxy=http://<address>:<port>"
```
```html
Environment="https_proxy=http://<username>:<password>@<address>:<port>"
```
```
sudo systemctl start traceable
```
```
sudo systemctl enable traceable && sudo systemctl restart traceable
```
```
systemctl is-active traceable
```
```
cat /var/traceable/log/traceable.YYYY_mm_dd_ss_mil.log
```
```
sudo apt-get update
```
```bash
sudo apt-get install -y ca-certificates
```
```bash
sudo echo "deb [trusted=yes] https://packages.traceable.ai/ubuntu/ focal main" | sudo tee -a /etc/apt/sources.list.d/traceable.list
```
```bash
sudo apt-get install -y traceable
```
```html
Enviornment = "http_proxy=http://<address>:<port>"
Environment = "https_proxy=http://<address>:<port>"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traceable's Platform agent receives various information from different tracing agents. The Platform agent is deployed between a tracing agent and the Traceable Platform, collecting data. It also classifies and redacts data. The Platform agent ensures that no sensitive information reaches the Traceable Platform. The Platform agent receives the blocking rule information from the Traceable Platform and sends it to the instrumentation agent.