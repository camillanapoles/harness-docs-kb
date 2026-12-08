---
title: "Deny build pipelines that don't push to \"us.gcr.io\""
path: /continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md
depth: 4
in_degree: 16
out_degree: 77
images_b64: 0
---
# Deny build pipelines that don't push to "us.gcr.io"
# NOTE: Try changing the expected host to see the policy fail
deny[msg] {
# Find all stages ...
stage = input.pipeline.stages[_].stage

# ... that are used for CI
stage.type == "CI"

# ... that have steps
step = stage.spec.execution.steps[_].step

# ... that build and push to GCR steps
step.type == "Run"

contains_keyword := regex.match("\\bdocker pull\\b", step.spec.command)
contains_keyword
# Generate a message indicating the forbidden keyword usage
msg := sprintf("Step '%s' in stage '%s' contains a docker pull command.", [step.name, stage.name])
}
```
```
Unable to write rspec helper file automatically cannot find rspec helper file. Please make change manually to enable TI.
```
```bash
set -e; echo "require_relative '/tmp/engine/ruby/harness/ruby-agent/test_intelligence.rb'" >> lib/vagrant/shared_helpers.rb
```
```bash
raw_file=<+fileStore.getAsBase64("someFile")>
config_file="$(echo "$raw_file" | base64 --decode)"
```
```
variables:
 - name: PLUGIN_DAEMON_OFF
type: String
description: ""
required: false
value: "true"
```
```
when:
stageStatus: Success
condition: <+strategy.iteration> == 0
```
```
<+eventPayload.pull_request.labels[0].LABEL_KEY>
```
```
exit status 1 rpc error: code = ResourceExhausted desc = grpc: received message larger than max (4950319 vs. 4194304)
```
```
contains(${pipeline_execution_summary_ci.error_message}, "Timeout")
```
```bash
build_command_options: "--no-cached --debug --parameter-overrides 'ParameterKey=KeyPairName, ParameterValue=MyKey ParameterKey=InstanceType, ParameterValue=t1.micro'
```
```bash
curl -X POST -i -H "Authorization: Bearer AUTH_TOKEN" https://<DRONE_SERVER_FQDN>/api/user/token\?rotate\=true
```
```
Deleting filesystem...
error building image: deleting file system after stage 0: unlinkat /opt/nodejs: directory not empty
```
```
variables:
     - name: PLUGIN_IGNORE_PATH
type: String
description: ""
required: false
value: /opt/nodejs
```
```bash
/kaniko/executor --dockerfile=Dockerfile --context=dir://. --destination=destination/repo:1.0 --snapshotMode=redo --digest-file=/kaniko/digest-file --ignore-path=/opt/nodejs
```
```
strategy:
matrix:
service: [svc1, svc2, svc3]
env: [env1, env2]
nodeName: stage_<+matrix.service>_<+matrix.env>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### Build infrastructureDirect link to heading(build-infrastructure)

#### What is build infrastructure and why do I need it for Harness CI?Direct link to heading(what-is-build-infrastructure-and-why-do-i-need-it-for-harness-ci)

A build stage's infrastructure definition, the *build infrastructure*, defines "where" your stage runs. It can be a Kubernetes cluster, a VM, or even your own local machine. While individual steps can run in their own containers, your stage itself requires a build infrastructure to define a common workspace for the entire stage. For more information about build infrastructure and CI pipeline components go to:
- [CI key concepts](../../../../continuous-integration/new-experience/new-to-harness-ci/key-concepts.md)
- [CI pipeline creation overview](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md)
- [Which build infrastructure is right for me](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me.md)

#### What kind of build infrastructure can I use? Which operating systems are supported?Direct link to heading(what-kind-of-build-infrastructure-can-i-use-which-operating-systems-are-supported)

For support operating systems, architectures, and cloud providers, go to [Which build infrastructure is right for me](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me.md).

#### Can I use multiple build infrastructures in one pipeline?Direct link to heading(can-i-use-multiple-build-infrastructures-in-one-pipeline)

Yes, each stage can have a different build infrastructure. Additionally, depending on your stage's build infrastructure, you can also run individual steps on containers rather than the host. This flexibility allows you to choose the most suitable infrastructure for each part of your CI pipeline.

#### I have a MacOS build, do I have to use homebrew as the installer?Direct link to heading(i-have-a-macos-build-do-i-have-to-use-homebrew-as-the-installer)

No. Your build infrastructure can be configured to use whichever tools you like. For example, Harness Cloud build infrastructure includes pre-installed versions of xcode and other tools, and you can install other tools or versions of tools that you prefer to use. For more information, go to the [CI macOS and iOS development guide](../../../../continuous-integration/new-experience/troubleshooting-and-resources/tutorials-and-code-samples/mobile/ios.md).

#### What's the difference between CI\MOUNT\VOLUMES, ADDITIONAL\CERTS\PATH, and DESTINATION\CA\PATH?Direct link to heading(whats-the-difference-between-cimountvolumes-additionalcertspath-and-destinationcapath)

`CI_MOUNT_VOLUMES` - An environment variable used for CI Build Stages. This variable should be set to a comma-separated list of `source:destination` mappings for certificates where source is the certificate path on the delegate, and destination is the path where you want to expose the certificates on the build containers. For example,

```
- name: CI_MOUNT_VOLUMES
value: "/tmp/ca.bundle:/etc/ssl/certs/ca-bundle.crt,/tmp/ca.bundle:/kaniko/ssl/certs/additional-ca-cert-bundle.crt"
```
`ADDITIONAL_CERTS_PATH` - An environment variable used for CI Build Stages. This variable should be set to the path where the certificates exist in the delegate. For example,

`DESTINATION_CA_PATH` - An environment variable used for CI Build Stages. This variable should be set to a comma-separated list of files where the certificate should be mounted. For example,

`ADDTIONAL_CERTS_PATH` and `CI_MOUNT_VOLUMES` work in tandem to ensure certificates are mounted on the Kubernetes Build Infrastructure, whereas `DESTINATION_CA_PATH` does not require other environment variables to mount certificates. Instead, `DESTINATION_CA_PATH` relies on the certificate being mounted at `/opt/harness-delegate/ca-bundle` in order to copy the certificate to the provided comma-separated list of file paths.

`DESTINATION_CA_PATH` and `ADDTIONAL_CERTS_PATH`/`CI_MOUNT_VOLUMES` both perform the same operation of mounting certificates to Kubernetes Build Infrastructure. Harness recommends `DESTINATION_CA_PATH` over `ADDTIONAL_CERTS_PATH`/`CI_MOUNT_VOLUMES` however, if both are defined, `DESTINATION_CA_PATH` will be consumed over `ADDTIONAL_CERTS_PATH`/`CI_MOUNT_VOLUMES`.

For more information and instructions on how to mount certificates, please visit the [Configure a Kubernetes build farm to use self-signed certificates](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/51a93bdb20.md) documentation.

### Local runner build infrastructureDirect link to heading(local-runner-build-infrastructure)

#### Can I run builds locally? Can I run builds directly on my computer?Direct link to heading(can-i-run-builds-locally-can-i-run-builds-directly-on-my-computer)

Yes. For instructions, go to [Set up a local runner build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md).

#### How do I check the runner status for a local runner build infrastructure?Direct link to heading(how-do-i-check-the-runner-status-for-a-local-runner-build-infrastructure)

To confirm that the runner is running, send a cURL request like `curl http://localhost/healthz`.

If the running is running, you should get a valid response, such as:

#### How do I check the delegate status for a local runner build infrastructure?Direct link to heading(how-do-i-check-the-delegate-status-for-a-local-runner-build-infrastructure)

The delegate should connect to your instance after you finish the installation workflow above. If the delegate does not connect after a few minutes, run the following commands to check the status:

The container ID should be the container with image name `harness/delegate:latest`.

Successful setup is indicated by a message such as `Finished downloading delegate jar version 1.0.77221-000 in 168 seconds`.

#### Runner can't find an available, non-overlapping IPv4 address pool.Direct link to heading(runner-cant-find-an-available-non-overlapping-ipv4-address-pool)

The following runner error can occur during stage setup \(the **Initialize** step in build logs\):

This error means the number of Docker networks has exceeded the limit. To resolve this, you need to clean up unused Docker networks. To get a list of existing networks, run [`docker network ls`](https://docs.docker.com/engine/reference/commandline/network_ls/), and then remove unused networks with [`docker network rm`](https://docs.docker.com/engine/reference/commandline/network_rm/) or [`docker network prune`](https://docs.docker.com/engine/reference/commandline/network_prune/).

#### Docker daemon fails with invalid working directory path on Windows local runner build infrastructureDirect link to heading(docker-daemon-fails-with-invalid-working-directory-path-on-windows-local-runner-build-infrastructure)

The following error can occur in Windows local runner build infrastructures:

This error indicates there may be a problem with the Docker installation on the host machine.
1. Run the following command \(or a similar command\) to check if the same error occurs:
2. If you get the `working directory is invalid` error again, uninstall Docker and follow the instructions in the Windows documentation to [Prepare Windows OS containers for Windows Server](https://learn.microsoft.com/en-us/virtualization/windowscontainers/quick-start/set-up-environment?tabs=dockerce#windows-server-1).
3. Restart the host machine.

#### How do I check if the Docker daemon is running in a local runner build infrastructure?Direct link to heading(how-do-i-check-if-the-docker-daemon-is-running-in-a-local-runner-build-infrastructure)

To check if the Docker daemon is running, use the `docker info` command. An error response indicates the daemon is not running. For more information, go to the Docker documentation on [Troubleshooting the Docker daemon](https://docs.docker.com/engine/daemon/troubleshoot/)

#### Runner process quits after terminating SSH connection for local runner build infrastructureDirect link to heading(runner-process-quits-after-terminating-ssh-connection-for-local-runner-build-infrastructure)

If you launch the Harness Docker Runner binary within an SSH session, the runner process can quit when you terminate the SSH session.

To avoid this with macOS runners, use this command when you [start the runner binary](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md):

For Linux runners, you can use a tool such as `nohup` when you start the runner, for example:

#### Where does the harness-docker-runner create the hostpath volume directories on macOS?Direct link to heading(where-does-the-harness-docker-runner-create-the-hostpath-volume-directories-on-macos)

The harness-docker-runner creates the host volumes under `/tmp/harness-*` on macOS platforms.

#### Why do I get a "failed to create directory" error when trying to run a build on local build infra?Direct link to heading(why-do-i-get-a-failed-to-create-directory-error-when-trying-to-run-a-build-on-local-build-infra)

This error could occur when there's a mismatch between the OS type of the local build infrastructure and the OS type selected in the pipeline's infrastructure settings. For example, if your local runner is on a macOS platform, but the pipeline's infrastructure is set to Linux, this error can occur.

#### Is there an auto-upgrade feature for the Harness Docker runner?Direct link to heading(is-there-an-auto-upgrade-feature-for-the-harness-docker-runner)

No. You must upgrade the Harness Docker runner manually.

### Self-managed VM build infrastructureDirect link to heading(self-managed-vm-build-infrastructure)

#### Can I use the same build VM for multiple CI stages?Direct link to heading(can-i-use-the-same-build-vm-for-multiple-ci-stages)

No. The build VM terminates at the end of the stage and a new VM is used for the next stage.

#### Why are build VMs running when there are no active builds?Direct link to heading(why-are-build-vms-running-when-there-are-no-active-builds)

With [self-managed VM build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure.md), the `pool` value in your `pool.yml` specifies the number of "warm" VMs. These VMs are kept in a ready state so they can pick up build requests immediately.

If there are no warm VMs available, the runner can launch additional VMs up to the `limit` in your `pool.yml`.

If you don't want any VMs to sit in a ready state, set your `pool` to `0`. Note that having no ready VMs can increase build time.

For AWS VMs, you can set `hibernate` in your `pool.yml` to hibernate warm VMs when there are no active builds. For more information, go to .

#### Do I need to install Docker on the VM that runs the Harness Delegate and Runner?Direct link to heading(do-i-need-to-install-docker-on-the-vm-that-runs-the-harness-delegate-and-runner)

Yes. Docker is required for [self-managed VM build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure.md).

#### AWS build VM creation fails with no default VPCDirect link to heading(aws-build-vm-creation-fails-with-no-default-vpc)

When you run the pipeline, if VM creation in the runner fails with the error `no default VPC`, then you need to set `subnet_id` in `pool.yml`.

#### AWS VM builds stuck at the initialize step on health checkDirect link to heading(aws-vm-builds-stuck-at-the-initialize-step-on-health-check)

If your CI build gets stuck at the initialize step on the health check for connectivity with lite engine, either lite engine is not running on your build VMs or there is a connectivity issue between the runner and lite engine.
1. Verify that lite-engine is running on your build VMs.
  1. SSH/RDP into a VM from your VM pool that is in a running state.
  2. Check whether the lite-engine process is running on the VM.
  3. Check the to debug issues related to startup of the lite engine process. The lite engine process starts at VM startup through a cloud init script.
2. If lite-engine is running, verify that the runner can communicate with lite-engine from the delegate VM.
  1. Run `nc -vz <build-vm-ip> 9079` from the runner.
  2. If the status is not successful, make sure the security group settings in `runner/pool.yml` are correct, and make sure your in AWS allows the runner to communicate with the build VMs.
  3. Make sure there are no firewall or anti-malware restrictions on your AMI that are interfering with the cloud init script's ability to download necessary dependencies. For details about these dependencies, go to .

#### AWS VM delegate connected but builds failDirect link to heading(aws-vm-delegate-connected-but-builds-fail)

If the delegate is connected but your AWS VM builds are failing, check the following:
1. Make sure your the AMIs, specified in `pool.yml`, are still available.
  - Amazon reprovisions their AMIs every two months.
  - For a Windows pool, search for an AMI called `Microsoft Windows Server 2022 Base with Containers` and update `ami` in `pool.yml`.
2. Confirm your and security group settings in `runner/pool.yml`.

#### Use internal or custom AMIs with self-managed AWS VM build infrastructureDirect link to heading(use-internal-or-custom-amis-with-self-managed-aws-vm-build-infrastructure)

If you are using an internal or custom AMI, make sure it has Docker installed.

Additionally, make sure there are no firewall or anti-malware restrictions interfering with initialization, as described in .

#### Where can I find logs for self-managed AWS VM lite engine and cloud init output?Direct link to heading(where-can-i-find-logs-for-self-managed-aws-vm-lite-engine-and-cloud-init-output)
- Linux
 - Lite engine logs: `/var/log/lite-engine.log`
 - Cloud init output logs: `/var/log/cloud-init-output.log`
- Windows
 - Lite engine logs: `C:\Program Files\lite-engine\log.out`
 - Cloud init output logs: `C:\ProgramData\Amazon\EC2-Windows\Launch\Log\UserdataExecution.log`

#### What does it mean if delegate.task throws a "ConnectException failed to connect" error?Direct link to heading(what-does-it-mean-if-delegatetask-throws-a-connectexception-failed-to-connect-error)

Before submitting a task to a delegate, Harness runs a capability check to confirm that the delegate is connected to the runner. If the delegate can't connect, then the capability check fails and that delegate is ignored for the task. This can cause `failed to connect` errors on delegate task assignment, such as:

To debug this issue, investigate delegate connectivity in your VM build infrastructure configuration:
#### How to establish a VPN connection within a CI pipeline?Direct link to heading(how-to-establish-a-vpn-connection-within-a-ci-pipeline)

For detailed instructions on setting up VPN connectivity \(OpenVPN or WireGuard\) in Harness Cloud builds, see [VPN for Harness Cloud](../../../../3k-docs/platform/references/network-and-security/vpn-harness-cloud.md).

### Harness CloudDirect link to heading(harness-cloud)

#### What is Harness Cloud?Direct link to heading(what-is-harness-cloud)

Harness Cloud lets you run builds on Harness-managed runners that are preconfigured with tools, packages, and settings commonly used in CI pipelines. It is one of several build infrastructure options offered by Harness. For more information, go to [Which build infrastructure is right for me](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me.md).

#### How do I use Harness Cloud build infrastructure?Direct link to heading(how-do-i-use-harness-cloud-build-infrastructure)

Configuring your pipeline to use Harness Cloud takes just a few minutes. Make sure you meet the , then follow the quick steps to .

#### Account verification error with Harness Cloud on Free planDirect link to heading(account-verification-error-with-harness-cloud-on-free-plan)

Recently Harness has been the victim of several Crypto attacks that use our Harness-managed build infrastructure \(Harness Cloud\) to mine cryptocurrencies. Harness Cloud is available to accounts on the Free tier of Harness CI. Unfortunately, to protect our infrastructure, Harness now limits the use of the Harness Cloud build infrastructure to business domains and block general-use domains, like Gmail, Hotmail, Yahoo, and other unverified domains.

To address these issues, you can do one of the following:
- Use the local runner build infrastructure option, or upgrade to a paid plan to use the self-managed VM or Kubernetes cluster build infrastructure options. There are no limitations on builds using your own infrastructure.
- Create a Harness account with your work email and not a generic email address, like a Gmail address.

#### What is the Harness Cloud build credit limit for the Free plan?Direct link to heading(what-is-the-harness-cloud-build-credit-limit-for-the-free-plan)

The Free plan allows 2,000 build credits per month. For more information, go to .

#### Can I use xcode for a MacOS build with Harness Cloud?Direct link to heading(can-i-use-xcode-for-a-macos-build-with-harness-cloud)

Yes. Harness Cloud macOS runners include several versions of xcode as well as homebrew. For details, go to . You can also [install additional tools at runtime](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md).

#### What Linux distribution does Harness Cloud use?Direct link to heading(what-linux-distribution-does-harness-cloud-use)

For Harness CI Cloud machine specs, go to .

#### Can I use my own secrets manager with Harness Cloud build infrastructure?Direct link to heading(can-i-use-my-own-secrets-manager-with-harness-cloud-build-infrastructure)

Yes, Harness supports secret managers from various cloud providers, including HashiCorp Vault.

#### Connector errors with Harness Cloud build infrastructureDirect link to heading(connector-errors-with-harness-cloud-build-infrastructure)

To use Harness Cloud build infrastructure, all connectors used in the stage must connect through the Harness Platform. This means that:
- GCP connectors can't inherit credentials from the delegate. They must be configured to connect through the Harness Platform.
- Azure connectors can't inherit credentials from the delegate. They must be configured to connect through the Harness Platform.
- AWS connectors can't use IRSA, AssumeRole, or delegate connectivity mode. They must connect through the Harness Platform with access key authentication.

For more information, go to .

To change the connector's connectivity mode:
1. Go to the **Connectors** page at the account, organization, or project scope. For example, to edit account-level connectors, go to **Account Settings**, select **Account Resources**, and then select **Connectors**.
2. Select the connector that you want to edit.
3. Select **Edit Details**.
4. Select **Continue** until you reach **Select Connectivity Mode**.
5. Select **Change** and select **Connect through Harness Platform**.
6. Select **Save and Continue** and select **Finish**.

#### Built-in Harness Docker Connector doesn't work with Harness Cloud build infrastructureDirect link to heading(built-in-harness-docker-connector-doesnt-work-with-harness-cloud-build-infrastructure)

Depending on when your account was created, the built-in **Harness Docker Connector** \(`account.harnessImage`\) might be configured to connect through a Harness Delegate instead of the Harness Platform. In this case, attempting to use this connector with Harness Cloud build infrastructure generates the following error:

To resolve this error, you can either modify the **Harness Docker Connector** or use another Docker connector that you have already configured to connect through the Harness Platform.

To change the connector's connectivity settings:
1. Go to **Account Settings** and select **Account Resources**.
2. Select **Connectors** and select the **Harness Docker Connector** \(ID: `harnessImage`\).
3. Select **Edit Details**.
4. Select **Continue** until you reach **Select Connectivity Mode**.
5. Select **Change** and select **Connect through Harness Platform**.
6. Select **Save and Continue** and select **Finish**.

#### How can I skip connector preflight checks when they fail due to network restrictions?Direct link to heading(how-can-i-skip-connector-preflight-checks-when-they-fail-due-to-network-restrictions)

If your connector preflight checks \(connection tests\) fail due to network restrictions, split DNS configurations, proxy setups, or restrictive firewall policies, but you know the connector will work at runtime, you can configure Harness to skip the connection validation.

To skip connector preflight checks, you need both:
1. **Account-level feature flag enabled**: Contact [Harness Support](mailto:support@harness.io) to enable the `CI_IGNORE_TEST_CONNECTION` feature flag for your account.
2. **Connector YAML configuration**: Add `ignoreTestConnection: true` to your connector's YAML configuration.

When both the feature flag and YAML property are enabled, connection tests will always return as "Successful" without performing actual connectivity validation.

Example connector YAML with `ignoreTestConnection` enabled:

For more information about creating connectors using YAML, go to .

Use this feature carefully. Skipping connection tests means Harness won't validate whether the connector credentials are correct or if the remote service is accessible. Only use this when you're certain the connector will work at runtime despite failing preflight checks.

#### Can I change the CPU/memory allocation for steps running on Harness cloud?Direct link to heading(can-i-change-the-cpumemory-allocation-for-steps-running-on-harness-cloud)

Unlike with other build infrastructures, you can't change the CPU/memory allocation for steps running on Harness Cloud. Step containers running on Harness Cloud build VMs automatically use as much as CPU/memory as required up to the available resource limit in the build VM.

#### Does gsutil work with Harness Cloud?Direct link to heading(does-gsutil-work-with-harness-cloud)

No, gsutil is deprecated. You should use gcloud-equivalent commands instead, such as `gcloud storage cp` instead of `gsutil cp`.

However, neither gsutil nor gcloud are recommended with Harness Cloud build infrastructure. Harness Cloud sources build VMs from a variety of cloud providers, and it is impossible to predict which specific cloud provider hosts the Harness Cloud VM that your build uses for any single execution. Therefore, avoid using tools \(such as gsutil or gcloud\) that require a specific cloud provider's environment.

#### Can't use STO steps with Harness Cloud macOS runnersDirect link to heading(cant-use-sto-steps-with-harness-cloud-macos-runners)

Currently, aren't compatible with Harness Cloud macOS runners, because Apple's M1 CPU doesn't support nested virtualization. You can use STO scan steps with Harness Cloud Linux and Windows runners.

#### How do I configure OIDC with GCP WIF for Harness Cloud builds?Direct link to heading(how-do-i-configure-oidc-with-gcp-wif-for-harness-cloud-builds)

Go to [Configure OIDC with GCP WIF for Harness Cloud builds](../../../../continuous-integration/new-experience/use-harness-ci/secure-harness-ci/configure-oidc-gcp-wif-ci-hosted.md).

#### GCP OIDC Connector keeps saying "OIDC Configuration Error: Error encountered while obtaining OIDC Access Token from STS" configuration is correctDirect link to heading(gcp-oidc-connector-keeps-saying-oidc-configuration-error-error-encountered-while-obtaining-oidc-acce)

Harness obsfucates various information from GCP OIDC connections due to security and information concerns. In order to keep customers safe even in the case of connection error, Harness obasfucates information that may help troubleshoot this kind of issue.

To start, please ensure that your Harness Environment and Google Cloud Environment are configured according to our documentation about [Configure OIDC with GCP WIF for Harness Cloud builds](../../../../continuous-integration/new-experience/use-harness-ci/secure-harness-ci/configure-oidc-gcp-wif-ci-hosted.md)

Next, please ensure that you have an [API key for an Harness account with at least **CREATE\_OIDC\_ID\_TOKEN\_PERMISSION** permissions in your Harness Environment](../../../../3k-docs/platform/automation/api/add-and-manage-api-keys.md).

**Attain Your Harness JSON Web Token \(JWT\)**

In order to perform some of the tasks, you will need to attain your JSON Web Token \(JWT\), you will need to cURL against the Harness API endpoint with the following command:

You'll need to replace the values in capital letters with your information from the OIDC Connector/WIF Account and your Harness Environment.

Once you run the command, Harness will return a successful JWT

The data portion is the JWT

**Compare the issuer in the JSON Web Token with what is being supplied by Harness**

You can now decode your JWT token and ensure its values are correct. You can decode the JWT using a tool of your choice \(such as with Python\) or visit a site like https://jwt.io/, and decode the values for the payload \(please note that Harness does not endorse https://jwt.io\). The values should look somewhat like the following:

Now perform a cURL from a local system to Harness, using the appropriate Hostname for your Harness Cluster. Note that the source IP must be part of the allow-listed for the account.

Cluster

HostName

Prod1/Prod2

app.harness.io

Prod3

app3.harness.io

Prod0/Prod4

accounts.harness.io

EU clusters

accounts.eu.harness.io

Compare the value for `iss` with the `issuer` value from the curl command. They should match.

**Test your JSON Web Token for issues using GCP's STS Method: Token test**

GCP has a method to test a token's external identity within a pool.

Customers will need to [visit the GCP site](https://cloud.google.com/iam/docs/reference/sts/rest/v1/TopLevel/token), and prepare a payload for testing.

Using the **Try this Method** section, add the following request body, that follows the example outlined in the GCP documentation. Take special note that the `audience` value for the test does **not** have the `https:` portion of the url. Including it will result in an error.

Click on the `Execute` button. If you receive a `200` response, then your token should be set up correctly, and there should not be any issues. If there is another response, this means there is an issue with how the GCP WIF was set up, and we recommend reviewing the information in the error to help troubleshoot the issue.

#### When I run a build on Harness cloud, which delegate is used? Do I need to install a delegate to use Harness Cloud?Direct link to heading(when-i-run-a-build-on-harness-cloud-which-delegate-is-used-do-i-need-to-install-a-delegate-to-use-ha)

Harness Cloud builds use a delegate hosted in the Harness Cloud runner. You don't need to install a delegate in your local infrastructure to use Harness Cloud.

#### Can I use Harness Cloud run CD steps/stages?Direct link to heading(can-i-use-harness-cloud-run-cd-stepsstages)

No. Currently, you can't use Harness Cloud build infrastructure to run CD steps or stages. Currently, Harness Cloud is specific to Harness CI.

#### Can I connect to services running in a private corporate network when using Harness Cloud?Direct link to heading(can-i-connect-to-services-running-in-a-private-corporate-network-when-using-harness-cloud)

Yes. You can connect Harness Cloud to private corporate networks using IP allowlisting or enterprise networking solutions. Go to to review the options, and to allowlist Harness Cloud IP ranges.

#### With Harness Cloud build infrastructure, do I need to run DinD in a Background step to run Docker builds in a Run step?Direct link to heading(with-harness-cloud-build-infrastructure-do-i-need-to-run-dind-in-a-background-step-to-run-docker-bui)

No. Harness CI Cloud uses Harness-managed VM images that already have Docker installed. You can access these binaries by directly running Docker commands in your Run steps.

#### With Harness Cloud, can I cache images pulled from my internal container registry?Direct link to heading(with-harness-cloud-can-i-cache-images-pulled-from-my-internal-container-registry)

Currently, caching build images with Harness CI Cloud isn't supported.

#### When running a build in Harness cloud, does a built-in step run within a container or does it run as a VM process?Direct link to heading(when-running-a-build-in-harness-cloud-does-a-built-in-step-run-within-a-container-or-does-it-run-as)

By default, a built-in step runs inside a container within the build VM.

#### How to fix the docker rate limiting errors while pulling the Harness internal images when the build is running on Harness cloud?Direct link to heading(how-to-fix-the-docker-rate-limiting-errors-while-pulling-the-harness-internal-images-when-the-build)

You could update the default docker connector `harnessImage` and point it to the Harness internal GAR/ECR as mentioned in the [doc](../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md)

#### Can I use a Plugin step on hosted macOS runners?Direct link to heading(can-i-use-a-plugin-step-on-hosted-macos-runners)

Hosted macOS runners cannot run Docker containers, which means you cannot use a containerized Plugin step. Download and run the plugin binary directly in a Run step instead. Go to for an example.

### Kubernetes clustersDirect link to heading(kubernetes-clusters)

#### What is the difference between a Kubernetes cluster build infrastructure and other build infrastructures?Direct link to heading(what-is-the-difference-between-a-kubernetes-cluster-build-infrastructure-and-other-build-infrastruct)

For a comparison of build infrastructures go to [Which build infrastructure is right for me](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me.md).

For requirements, recommendations, and settings for using a Kubernetes cluster build infrastructure, go to:
- [Set up a Kubernetes cluster build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md)
#### Can I run Docker commands on a Kubernetes cluster build infrastructure?Direct link to heading(can-i-run-docker-commands-on-a-kubernetes-cluster-build-infrastructure)

If you want to run Docker commands when using a Kubernetes cluster build infrastructure, Docker-in-Docker \(DinD\) with privileged mode is required. For instructions, go to [Run DinD in a Build stage](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md).

If your cluster doesn't support privileged mode, you must use a different build infrastructure option, such as Harness Cloud, where you can run Docker commands directly on the host without the need for Privileged mode. For more information, go to .

#### Can I use Istio MTLS STRICT mode with Harness CI?Direct link to heading(can-i-use-istio-mtls-strict-mode-with-harness-ci)

Yes, but you must .

#### How can you execute Docker commands in a CI pipeline that runs on a Kubernetes cluster that lacks a Docker runtime?Direct link to heading(how-can-you-execute-docker-commands-in-a-ci-pipeline-that-runs-on-a-kubernetes-cluster-that-lacks-a)

You can run Docker-in-Docker \(DinD\) as a service with the `sharedPaths` set to `/var/run`. Following that, the steps can be executed as Docker commands. This works regardless of the Kubernetes container runtime.

The DinD service does not connect to the Kubernetes node daemon. It launches a new Docker daemon on the pod, and then other containers use that Docker daemon to run their commands.

For details, go to [Run Docker-in-Docker in a Build stage](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md).

#### Resource allocation for Kubernetes cluster build infrastructureDirect link to heading(resource-allocation-for-kubernetes-cluster-build-infrastructure)

You can adjust CPU and memory allocation for individual steps running on a Kubernetes cluster build infrastructure or container. For information about how resource allocation is calculated, go to [Resource allocation](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/resource-limits.md).

#### What is the default CPU and memory limit for a step container?Direct link to heading(what-is-the-default-cpu-and-memory-limit-for-a-step-container)

For default resource request and limit values, go to .

#### Why do steps request less memory and CPU than the maximum limit? Why do step containers request fewer resources than the limit I set in the step settings?Direct link to heading(why-do-steps-request-less-memory-and-cpu-than-the-maximum-limit-why-do-step-containers-request-fewer)

By default, resource requests are always set to the minimum, and additional resources \(up to the specified maximum limit\) are requested only as needed during build execution. For more information, go to .

#### How do I configure the build pod to communicate with the Kubernetes API server?Direct link to heading(how-do-i-configure-the-build-pod-to-communicate-with-the-kubernetes-api-server)

By default, the namespace's default service account is auto-mounted on the build pod, through which it can communicate with API server. To use a non-default service account, specify the in the Kubernetes cluster build infrastructure settings.

#### Do I have to mount a service account on the build pod?Direct link to heading(do-i-have-to-mount-a-service-account-on-the-build-pod)

No. Mounting a service account isn't required if the pod doesn't need to communicate with the Kubernetes API server during pipeline execution. To disable service account mounting, deselect in the Kubernetes cluster build infrastructure settings.

#### What types of volumes can be mounted on a CI build pod?Direct link to heading(what-types-of-volumes-can-be-mounted-on-a-ci-build-pod)

You can mount many types of volumes, such as empty directories, host paths, and persistent volumes, onto the build pod. Use the in the Kubernetes cluster build infrastructure settings to do this.

#### How can I run the build pod on a specific node?Direct link to heading(how-can-i-run-the-build-pod-on-a-specific-node)

Use the setting to do this.

#### It is possible to make a toleration configuration at the project, org, or account level?Direct link to heading(it-is-possible-to-make-a-toleration-configuration-at-the-project-org-or-account-level)

 can only be set at the stage level.

#### I want to use an EKS build infrastructure with an AWS connector that uses IRSADirect link to heading(i-want-to-use-an-eks-build-infrastructure-with-an-aws-connector-that-uses-irsa)

You need to set the in the Kubernetes cluster build infrastructure settings.

If you get `error checking push permissions` or similar, go to the [Build and Push to ECR error article](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/delegate-eks-cluster.md).

#### Why are build pods being evicted?Direct link to heading(why-are-build-pods-being-evicted)

Harness CI pods shouldn't be evicted due to autoscaling of Kubernetes nodes because [Kubernetes doesn't evict pods that aren't backed by a controller object](https://github.com/kubernetes/autoscaler/blob/master/cluster-autoscaler/FAQ.md#what-types-of-pods-can-prevent-ca-from-removing-a-node). However, build pods can be evicted due to:
- **Resource pressure**: CPU or memory constraints in the pod or on the node
- **Spot instances**: Using spot/preemptible instances as worker nodes
- **Node conditions**: DiskPressure, MemoryPressure, or other node-level issues

If you notice either sporadic pod evictions or failures in the Initialize step in your [Build logs](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md), add the following to your :

**Monitor and debug pod evictions**

If you don't use monitoring products like CloudWatch, you can set up a DaemonSet-based monitoring solution to capture and persist CI pod events, logs, and descriptions. This helps with:
- Debugging OOM kills and resource issues
- Understanding why pods are being evicted
- Maintaining logs for older executions

For detailed instructions on implementing this monitoring solution, see [Monitor CI pod events without CloudWatch](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/monitor-ci-pod-events-without-cloudwatch.md).

#### I can't use Kubernetes autoscaling to distribute the pipeline workload.Direct link to heading(i-cant-use-kubernetes-autoscaling-to-distribute-the-pipeline-workload)

In a Build stage, Harness creates a pod and launches each step in a container within the pod.

[Harness reserves node resources based on the pipeline configuration.](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/resource-limits.md)

Even if you enable autoscaling on your cluster, the pipeline uses resources from one node only.

#### AKS builds timeoutDirect link to heading(aks-builds-timeout)

Azure Kubernetes Service \(AKS\) security group restrictions can cause builds running on an AKS build infrastructure to timeout.

If you have a custom network security group, it must allow inbound traffic on port 8080, which the delegate service uses.

For more information, refer to the following Microsoft Azure troubleshooting documentation: [A custom network security group blocks traffic](https://learn.microsoft.com/en-us/troubleshoot/azure/azure-kubernetes/custom-nsg-blocks-traffic).

#### How do I set the priority class level? Can I prioritize my build pod if there are resource shortages on the host node?Direct link to heading(how-do-i-set-the-priority-class-level-can-i-prioritize-my-build-pod-if-there-are-resource-shortages)

Use the setting to ensure that the build pod is prioritized in cases of resource shortages on the host node.

#### What's the default priority class level?Direct link to heading(whats-the-default-priority-class-level)

If you leave the **Priority Class** field blank, the `PriorityClass` is set to the `globalDefault`, if your infrastructure has one defined, or `0`, which is the lowest priority.

#### Can I transfer files into my build pod?Direct link to heading(can-i-transfer-files-into-my-build-pod)

To do this, [use a script in a Run step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

#### Can I mount an existing Kubernetes secret into the build pod?Direct link to heading(can-i-mount-an-existing-kubernetes-secret-into-the-build-pod)

Currently, Harness doesn't offer built-in support for mounting existing Kubernetes secrets into the build pod.

#### How are step containers named within the build pod?Direct link to heading(how-are-step-containers-named-within-the-build-pod)

Step containers are named sequentially starting with `step-1`.

#### When I run a build, Harness creates a new pod and doesn't run the build on the delegateDirect link to heading(when-i-run-a-build-harness-creates-a-new-pod-and-doesnt-run-the-build-on-the-delegate)

This is the expected behavior. When you run a Build \(CI\) stage, each step runs on a new build farm pod that isn't connected to the delegate.

#### What permissions are required to run CI builds in an OpenShift cluster?Direct link to heading(what-permissions-are-required-to-run-ci-builds-in-an-openshift-cluster)

For information about building on OpenShift clusters, go to **Permissions Required** and **OpenShift Support** in the [Kubernetes Cluster Connector Settings Reference](../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/kubernetes-cluster-connector-settings-reference.md).

#### What are the minimum permissions required for the service account role for a Kubernetes Cluster connector?Direct link to heading(what-are-the-minimum-permissions-required-for-the-service-account-role-for-a-kubernetes-cluster-conn)

For information about permissions required to build on Kubernetes clusters, go to **Permissions Required** in the [Kubernetes Cluster Connector Settings Reference](../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/kubernetes-cluster-connector-settings-reference.md).

#### How does the build pod communicate with the delegate? What port does the lite-engine listen on?Direct link to heading(how-does-the-build-pod-communicate-with-the-delegate-what-port-does-the-lite-engine-listen-on)

The delegate communicates to the temp pod created by the container step through the build pod IP. Build pods have a lite engine running on port 20001.

#### Experiencing OOM on java heap for the delegateDirect link to heading(experiencing-oom-on-java-heap-for-the-delegate)

Check CPU utilization and try increasing the CPU request and limit amounts.

Your Java options must use [UseContainerSupport](https://eclipse.dev/openj9/docs/xxusecontainersupport/) instead of `UseCGroupMemoryLimitForHeap`, which was removed in JDK 11.

#### I have multiple delegates in multiple instances. How can I ensure the same instance is used for each step?Direct link to heading(i-have-multiple-delegates-in-multiple-instances-how-can-i-ensure-the-same-instance-is-used-for-each)

Use single replica delegates for tasks that require the same instance, and use a delegate selector by delegate name. The tradeoff is that you might have to compromise on your delegates' high availability.

#### Delegate is unable to connect to the created build farmDirect link to heading(delegate-is-unable-to-connect-to-the-created-build-farm)

If you get this error when using a Kubernetes cluster build infrastructure, and you have confirmed that the delegate is installed in the same cluster where the build is running, you may need to allow port 20001 in your network policy to allow pod-to-pod communication.

If the delegate is unable to connect to the created build farm with , and you are seeing that the pod is removed after a few seconds, you might need to add [Istio ProxyConfig](https://istio.io/latest/docs/reference/config/istio.mesh.v1alpha1/#ProxyConfig) with `"holdApplicationUntilProxyStarts": true`. This setting delays application start until the pod is ready to accept traffic so that the delegate doesn't attempt to connect before the pod is ready.

For more delegate and Kubernetes troubleshooting guidance, go to [Troubleshooting Harness](../../../../troubleshooting/troubleshooting-nextgen.md).

#### Why aren't Harness CI Steps like Git clone inheriting my proxy settings from the Delegate, and how can I configure a proxy for these steps?Direct link to heading(why-arent-harness-ci-steps-like-git-clone-inheriting-my-proxy-settings-from-the-delegate-and-how-can)

CI steps such as Git Clone don't automatically inherit the proxy settings configured on the Harness Delegate. This is because these steps run inside separate build pods, and proxy-related environment variables need to be explicitly passed down to those pods.

To ensure your CI steps work with your proxy setup, you must configure the following environment variables on the Delegate:

`PROXY_HOST`

`PROXY_PORT`

`PROXY_SCHEME`

These variables allow Harness to propagate the proxy configuration to build pods so that operations like cloning a Git repository can route through the correct proxy.

For a complete list of variables and instructions on setting up proxy configurations for your Delegate, refer to the [Configure delegate proxy settings documentation](../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/proxy/configure-delegate-proxy-settings.md)

#### If my pipeline consists of multiple CI stages, are all the steps across different stages executed within the same build pod?Direct link to heading(if-my-pipeline-consists-of-multiple-ci-stages-are-all-the-steps-across-different-stages-executed-wit)

No. Each CI stage execution triggers the creation of a new build pod. The steps within a stage are then carried out within the stage's dedicated pod. If your pipeline has multiple CI stages, distinct build pods are generated for each individual stage.

#### When does the cleanup of build pods occur? Does it happen after the entire pipeline execution is finished?Direct link to heading(when-does-the-cleanup-of-build-pods-occur-does-it-happen-after-the-entire-pipeline-execution-is-fini)

Build pod cleanup takes place immediately after the completion of a stage's execution. This is true even if there are multiple CI stages in the same pipeline; as each build stage ends, the pod for that stage is cleaned up.

#### Is the build pod cleaned up in the event of a failed stage execution?Direct link to heading(is-the-build-pod-cleaned-up-in-the-event-of-a-failed-stage-execution)

Yes, the build pod is cleaned up after stage execution, regardless of whether the stage succeeds or fails.

#### How do I know if the pod cleanup task fails?Direct link to heading(how-do-i-know-if-the-pod-cleanup-task-fails)

To help identify pods that aren't cleaned up after a build, pod deletion logs include details such as the cluster endpoint targeted for deletion. If a pod can't be located for cleanup, then the logs include the pod identifier, namespace, and API endpoint response from the pod deletion API. You can find logs in the .

#### Can I clean up container images already present on the nodes where build pods are scheduled?Direct link to heading(can-i-clean-up-container-images-already-present-on-the-nodes-where-build-pods-are-scheduled)

To clean up cached images, you can execute commands like `docker image prune` or `docker system prune -a`, depending on the container runtime used on the Kubernetes nodes.

Perform this cleanup task outside of Harness, following the usual processes for clearing cached or unused container images from worker nodes.

#### Can I use an ECS cluster for my Kubernetes cluster build infrastructure?Direct link to heading(can-i-use-an-ecs-cluster-for-my-kubernetes-cluster-build-infrastructure)

Currently, Harness CI doesn't support running CI builds on ECS clusters.

#### Can I use a Docker delegate with a Kubernetes cluster build infrastructure?Direct link to heading(can-i-use-a-docker-delegate-with-a-kubernetes-cluster-build-infrastructure)

Yes, if the Kubernetes connector is configured correctly. For more information, go to .

#### How can I configure the kaniko flag --skip-unused-stages in the built-in Build and Push step?Direct link to heading(how-can-i-configure-the-kaniko-flag-skip-unused-stages-in-the-built-in-build-and-push-step)

You can set the kaniko flags as an environment variable in the build and push step. For more information, go to

#### Does the built in Build and Push step now support all the kainko flags?Direct link to heading(does-the-built-in-build-and-push-step-now-support-all-the-kainko-flags)

Yes, all the kaniko flags are supported and they can be added as the environment variables to the build and push step

#### Can I add additional docker options with the container being started via background step in k8s build, such as the option to mount a volume or attach the container to a specific docker network?Direct link to heading(can-i-add-additional-docker-options-with-the-container-being-started-via-background-step-in-k8s-buil)

Adding additional Docker options when starting the container via a background step is not supported

#### Why Harness internal container lite-engine is requesting a huge cpu/memory within the build pod?Direct link to heading(why-harness-internal-container-lite-engine-is-requesting-a-huge-cpumemory-within-the-build-pod)

Lite-engine consumes very minimal compute resource however it reserves the resource for the other step containers. More details about how the resources are allocated within the build pod can be referred in the [doc](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/resource-limits.md)

#### Why the build pod status is showing "not ready" in k8s cluster while the build is running?Direct link to heading(why-the-build-pod-status-is-showing-not-ready-in-k8s-cluster-while-the-build-is-running)

Each step container will be terminated as soon the step execution has been completed. Since there could be containers in terminated state while the build is running, k8s would show the pod state as "not ready" which can be ignored.

#### We have a run step configured with an image that has few scripts in the container filesystem. Why don’t we see these files when Harness is starting this container during the execution?Direct link to heading(we-have-a-run-step-configured-with-an-image-that-has-few-scripts-in-the-container-filesystem-why-don)

This could happen if you are configuring the shared path in the CI stage with the same path or mount any other type of volumes in the build pod at the same path.

#### Can we add barriers in CI stage?Direct link to heading(can-we-add-barriers-in-ci-stage)

No, barrier is not currently supported in CI stage

#### How to set the kaniko flag "--reproducible" in the build and push step?Direct link to heading(how-to-set-the-kaniko-flag-reproducible-in-the-build-and-push-step)

Kaniko flags can be configured as environment variables in build and push step. More details about the same can be referred in the

#### How can we configure the build and push to ECR step to pull the base image configured in dockerfile from a private container registry?Direct link to heading(how-can-we-configure-the-build-and-push-to-ecr-step-to-pull-the-base-image-configured-in-dockerfile)

You can configure the base connector in the build and push step and Harness will use the creds configured in this connector to pull the private image during runtime

#### Does the output variable configured in the run step get exported even if the step execution fails?Direct link to heading(does-the-output-variable-configured-in-the-run-step-get-exported-even-if-the-step-execution-fails)

No, the output variable configured in the run step does not get exported if the step execution fails

#### Why is the Exporting of output variable from a run step is failing with the error "\ stat /tmp/engine/xxxxxxx-output.env: no such file or directory" even after the step executed successfully ?Direct link to heading(why-is-the-exporting-of-output-variable-from-a-run-step-is-failing-with-the-error-stat-tmpenginexxxx)

When an output variable is configured in a run step, Harness adds a command at the end of the script to write the variable's value to a temp file, from which the output variable is processed. The error occurs if you manually exit the script with 'exit 0' before all commands are executed. Avoid calling 'exit 0' in the script if you are exporting an output variable.

#### Can we use docker compose to start multiple containers when we run the build in k8s cluster?Direct link to heading(can-we-use-docker-compose-to-start-multiple-containers-when-we-run-the-build-in-k8s-cluster)

You can use docker compose while running the build in k8s cluster however you need to run the dind as a background step as detailed in the [doc](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md)

#### When we start a container by running docker run command from a run step, does the new container get the environment variables configured in the run step?Direct link to heading(when-we-start-a-container-by-running-docker-run-command-from-a-run-step-does-the-new-container-get-t)

No, ENV variables configured in the run step will not be available within the new container, you need to manually pass the required ENV variable while starting the container

#### How can we trigger a CI pipeline from a specific commit?Direct link to heading(how-can-we-trigger-a-ci-pipeline-from-a-specific-commit)

We can not execute the CI pipeline from a specific commit however you could create a branch or tag based on the required commit and then run the pipeline from the new branch or tag

#### How can we use the jfrog docker registry in the build and push step to docker step?Direct link to heading(how-can-we-use-the-jfrog-docker-registry-in-the-build-and-push-step-to-docker-step)

You can configure the docker connector using the jfrog docker registry URL and then use this connector in the build and push to docker step.

#### Why is the Build and Push to Docker step configured with the JFrog Docker connector not using the JFrog endpoint while pushing the image, instead defaulting to the Docker endpoint?Direct link to heading(why-is-the-build-and-push-to-docker-step-configured-with-the-jfrog-docker-connector-not-using-the-jf)

This could happen when the docker repository in the build and push step is not configured with the FQN. The repository should be configured with the FQN including the jfrog endpoint.

#### Why the execution is getting aborted without any reason and the "applied by" field is showing trigger?Direct link to heading(why-the-execution-is-getting-aborted-without-any-reason-and-the-applied-by-field-is-showing-trigger)

This could happen when the PR/push trigger is configured with the 'Auto-abort Previous Execution' option, which will automatically cancel active builds started by the same trigger when a branch or PR is updated

#### Can we add the config "topologySpreadConstraints" in the build pod which will help CI pod to spread across different AZs?Direct link to heading(can-we-add-the-config-topologyspreadconstraints-in-the-build-pod-which-will-help-ci-pod-to-spread-ac)

Harness CI now includes a new property, `podSpecOverlay`, in the Kubernetes infrastructure properties of the CI stage. This allows users to apply additional settings to the build pod. Currently, we support specifying `topologySpreadConstraint` in this field. Please see [doc](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md)

#### Why the docker commands in the run step is failing with the error "Cannot connect to the Docker daemon at unix:///var/run/docker.sock?" even after the dind background step logs shows that the docker daemon has been initialized?Direct link to heading(why-the-docker-commands-in-the-run-step-is-failing-with-the-error-cannot-connect-to-the-docker-daemo)

This could happen if the folders `/var/lib/docker` and `/var/run` are not added under the shared path in the CI stage. More details about the dind config can be referred in the [doc](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md)

#### Why the build using dind is failing with out of memory error even after enough memory is configured in the run step where the docker commands are running?Direct link to heading(why-the-build-using-dind-is-failing-with-out-of-memory-error-even-after-enough-memory-is-configured)

When dind is used, the build will run on the dind container instead of the step container where Docker commands are executed. Therefore, if an out-of-memory error occurs during the build on dind, the resources on the dind container need to be updated

#### Why the docker commands are failing on the run step with the error "command not found: docker" even if we have the dind running as background step?Direct link to heading(why-the-docker-commands-are-failing-on-the-run-step-with-the-error-command-not-found-docker-even-if)

This happens when the step container configured in the run step does not have docker cli installed

#### How can we use buildx while running the build in k8s build infra?Direct link to heading(how-can-we-use-buildx-while-running-the-build-in-k8s-build-infra)

The built-in build and push step use kaniko to perform the build in k8s build infra. We can configure dind build to use buildx while running the build in k8s infra More details about the dind config can be referred in the [doc](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md)

#### Do we need to have both ARM and AMD build infrastructure to build multiarch images using built-in build and push step in k8s infra?Direct link to heading(do-we-need-to-have-both-arm-and-amd-build-infrastructure-to-build-multiarch-images-using-built-in-bu)

Yes, we need to have one stage running on ARM and another stage running on AMD to build both ARM and AMD images using the built-in build and push step in k8s infra. More details including a sample pipeline can be referred in the [doc](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md)

#### Does Harness CI support AKS 1.28.3 version?Direct link to heading(does-harness-ci-support-aks-1283-version)

### Self-signed certificatesDirect link to heading(self-signed-certificates)

#### Can I mount internal CA certs on the CI build pod?Direct link to heading(can-i-mount-internal-ca-certs-on-the-ci-build-pod)

Yes. To do this with a Kubernetes cluster build infrastructure, go to [Configure a Kubernetes build farm to use self-signed certificates](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/51a93bdb20.md).

#### Can I use self-signed certs with local runner build infrastructure?Direct link to heading(can-i-use-self-signed-certs-with-local-runner-build-infrastructure)

With a local runner build infrastructure, you can use `CI_MOUNT_VOLUMES` to use self-signed certificates. For more information, go to [Set up a local runner build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md).

#### How do I make internal CA certs available to the delegate pod?Direct link to heading(how-do-i-make-internal-ca-certs-available-to-the-delegate-pod)

There are multiple ways you can do this:
- Build the delegate image with the certs baked into it, if you are custom building the delegate image.
- Create a secret/configmap with the certs data, and then mount it on the delegate pod.
- Run commands in the `INIT_SCRIPT` to download the certs while the delegate launches and make them available to the delegate pod file system.

#### Where should I mount internal CA certs on the build pod?Direct link to heading(where-should-i-mount-internal-ca-certs-on-the-build-pod)

The usage of the mounted CA certificates depends on the specific container image used for the step. The default certificate location depends on the base image you use. The location where the certs need to be mounted depends on the container image being used for the steps that you intend to run on the build pod.

#### Git connector SCM connection errors when using self-signed certificatesDirect link to heading(git-connector-scm-connection-errors-when-using-self-signed-certificates)

If you have configured your build infrastructure to use self-signed certificates, your builds may fail when the [code repo connector](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md) attempts to connect to the SCM service. Build logs may contain the following error messages:

To resolve this issue, add `SCM_SKIP_SSL=true` to the `environment` section of the delegate YAML. For example, here is the `environment` section of a `docker-compose.yml` file with the `SCM_SKIP_SSL` variable:

For more information about self-signed certificates, delegates, and delegate environment variables, go to:
- [Delegate environment variables](../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-reference/delegate-environment-variables.md)
- [Docker delegate environment variables](../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-reference/docker-delegate-environment-variables.md)
- [Set up a local runner build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md)
- [Configure a Kubernetes build farm to use self-signed certificates](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/51a93bdb20.md)

#### Certificate volumes aren't mounted to the build podDirect link to heading(certificate-volumes-arent-mounted-to-the-build-pod)

If the volumes are not getting mounted to the build containers, or you see other certificate errors in your pipeline, try the following:
1. Add a [Run step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) that prints the contents of the destination path. For example, you can include a command such as:
2. Double-check that the base image used in the step reads certificates from the same path given in the destination path on the Delegate.

#### pnpm enters infinite loop without logsDirect link to heading(pnpm-enters-infinite-loop-without-logs)

If your pipeline runs `pnpm` or `npm` commands that cause it to enter an infinite loop or wait indefinitely without producing logs, try adding the following command to your script to see if this allows the build to proceed:

If your `pnpm` commands are waiting for user input. Try using the [append-only flag](https://pnpm.io/cli/install#--reportername).

#### How do I use a self-signed certificate for a private Docker registry in the Build and Push to Docker Registry step?Direct link to heading(how-do-i-use-a-self-signed-certificate-for-a-private-docker-registry-in-the-build-and-push-to-docker)

To use a self-signed certificate for a private Docker registry in the **Build and Push to Docker Registry** step, you need to ensure that the runner \(or build infrastructure\) trusts the certificate. Since the Build and Push to Docker Registry step does not provide a direct way to configure self-signed certificates, you can use a [Run step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) before it to manually add the certificate.

Example: Using a **Run step** to configure the self-signed certificate

Before running the Build and Push to Docker Registry step, add a **Run step** in your pipeline and use the following example to set up the self-signed certificate:

Use another **Run step** to test the connection:

### Windows buildsDirect link to heading(windows-builds)

#### Error when running Docker commands on Windows build serversDirect link to heading(error-when-running-docker-commands-on-windows-build-servers)

Make sure that the build server has the [Windows Subsystem for Linux](https://learn.microsoft.com/en-us/windows/wsl/about) installed. This error can occur if the container can't start on the build system.

Docker commands aren't supported for [Windows builds on Kubernetes cluster build infrastructures](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/run-windows-builds-in-a-kubernetes-build-infrastructure.md).

#### Is rootless configuration supported for builds on Windows-based build infrastructures?Direct link to heading(is-rootless-configuration-supported-for-builds-on-windows-based-build-infrastructures)

No, currently this is not supported for Windows builds.

#### What is the default user set on the Windows Lite-Engine and Addon image? Can I change it?Direct link to heading(what-is-the-default-user-set-on-the-windows-lite-engine-and-addon-image-can-i-change-it)

The default user for these images is `ContainerAdministrator`. For more information, go to .

#### Can I use custom cache paths on a Windows platform with Cache Intelligence?Direct link to heading(can-i-use-custom-cache-paths-on-a-windows-platform-with-cache-intelligence)

Yes, you can use with Cache Intelligence on Windows platforms.

#### How do I specify the disk size for a Windows instance in pool.yml?Direct link to heading(how-do-i-specify-the-disk-size-for-a-windows-instance-in-poolyml)

With [self-managed VM build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure.md), the `disk` configuration in your `pool.yml` specifies the disk size \(in GB\) and type.

For example, here is a Windows pool configuration for an [AWS VM build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/set-up-an-aws-vm-build-infrastructure.md):

#### Step continues running for a long time after the command is completeDirect link to heading(step-continues-running-for-a-long-time-after-the-command-is-complete)

In Windows builds, if the primary command in a Powershell script starts a long-running subprocess, the step continues to run as long as the subprocess exits \(or until it reaches the step timeout limit\). To resolve this:
1. Check if your command launches a subprocess.
2. If it does, check whether the process is exiting, and how long it runs before exiting.
3. If the run time is unacceptable, you might need to add commands to sleep or force exit the subprocess.

Example: Subprocess with two-minute life

Here's a sample pipeline that includes a Powershell script that starts a subprocess. The subprocess runs for no more than two minutes.

#### Concatenated variable values in PowerShell scripts print to multiple linesDirect link to heading(concatenated-variable-values-in-powershell-scripts-print-to-multiple-lines)

If your PowerShell script \(in a [Run step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md)\) echoes a stage variable that has a concatenated value that includes a [`ToString`](https://learn.microsoft.com/en-us/dotnet/api/system.management.automation.psobject.tostring) representation of a PowerShell object \(such as the result of `Get-Date`\), this output might unexpectedly print to multiple lines in the build logs.

To resolve this, exclude the `ToString` portion from the stage variable's concatenated value, and then, in your PowerShell script, call `ToString` separately and "manually concatenate" the values. Expand the sections below to learn more about the cause and solution for this issue.

What causes unexpected multiline output from PowerShell scripts?

For example, the following two stage variables include one variable that has a `ToString` value and another variable that concatenates three into a single expression, including the `ToString` value.

When a PowerShell script calls the concatenated variable, such as `echo <+pipeline.stages.test.variables.BUILD_VAR>`, the `ToString` portion of the output prints on a separate line from the rest of the value, despite being part of one concatenated expression.

How do I fix unexpected multiline output from PowerShell scripts?

To resolve this, exclude the `ToString` portion from the stage variable's concatenated value, and then, in your PowerShell script, call `ToString` separately and "manually concatenate" the values.

For example, here are the two stage variables from the previous example without the `ToString` value in the concatenated expression.

In the `Run` step's PowerShell script, call the `ToString` value separately and then "manually concatenate" it onto the concatenated expression. For example:

#### User data isn't running on AWS Windows Server 2022 VM PoolDirect link to heading(user-data-isnt-running-on-aws-windows-server-2022-vm-pool)

Windows only runs User Data during initialization. To fix this, go to `C:\ProgramData\Amazon\EC2Launch\state` and delete the `.run-once` file. This file is generated after the Windows VM initializes. On startup Windows will check for this file and decide whether or not to run the User Data script. If this file is not present, Windows will run the User Data script.

#### How do I install Docker on Windows?Direct link to heading(how-do-i-install-docker-on-windows)

To install Docker on Windows, run:

More information on this can be found in the [Microsoft Documentation](https://learn.microsoft.com/en-us/virtualization/windowscontainers/quick-start/set-up-environment?tabs=dockerce#windows-server-1).

#### Do I need to enable Hyper V for AWS Windows VM Pool?Direct link to heading(do-i-need-to-enable-hyper-v-for-aws-windows-vm-pool)

Hyper V is not required to run Harness Builds in a Windows VM Pool. Hyper V is a requirement for Docker Desktop and Docker Desktop is not required for self-managed Windows VM build infrastructure.

#### Do I need to install WSL for AWS Windows VM Pool?Direct link to heading(do-i-need-to-install-wsl-for-aws-windows-vm-pool)

WSL is not required to run Harness Builds in a Windows VM Pool. WSL is a requirement for Docker Desktop and Docker Desktop is not required for Windows Self-Managed Build Infrastructure.

#### How do I check the logs for Windows Server 2022 when using EC2Launchv2Direct link to heading(how-do-i-check-the-logs-for-windows-server-2022-when-using-ec2launchv2)

Logs are generated in the `C:\ProgramData\Amazon\EC2Launch\log` directory for EC2Launchv2. To view startup logs, check the `C:\ProgramData\Amazon\EC2Launch\log\agent` file. For any errors check the `C:\ProgramData\Amazon\EC2Launch\log\err` file.

### Default user, root access, and run as non-rootDirect link to heading(default-user-root-access-and-run-as-non-root)

#### Which user does Harness use to run steps like Git Clone, Run, and so on? What is the default user ID for step containers?Direct link to heading(which-user-does-harness-use-to-run-steps-like-git-clone-run-and-so-on-what-is-the-default-user-id-fo)

Harness uses user `1000` by default. You can use a step's **Run as User** setting to use a different user for a specific step.

#### Can I enable root access for a single step?Direct link to heading(can-i-enable-root-access-for-a-single-step)

If your build runs as non-root \(meaning you have set `runAsNonRoot: true` in your build infrastructure settings\), you can run a specific step as root by setting **Run as User** to `0` in the step's settings. This setting uses the root user for this specific step while preserving the non-root user configuration for the rest of the build. This setting is not available for all build infrastructures, as it is not applicable to all build infrastructures.

#### When I try to run as non-root, the build fails with "container has runAsNonRoot and image has non-numeric user \(harness\), cannot verify user is non-root"Direct link to heading(when-i-try-to-run-as-non-root-the-build-fails-with-container-has-runasnonroot-and-image-has-non-nume)

This error occurs if you enable **Run as Non-Root** without configuring the default user ID in **Run as User**. For more information, go to .

### CodebasesDirect link to heading(codebases)

#### What is a codebase in a Harness pipeline?Direct link to heading(what-is-a-codebase-in-a-harness-pipeline)

The codebase is the Git repository where your code is stored. Pipelines usually have one . If you need files from multiple repos, you can [clone additional repos](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md).

#### How do I connect my code repo to my Harness pipeline?Direct link to heading(how-do-i-connect-my-code-repo-to-my-harness-pipeline)

For instructions on configuring your pipeline's codebase, go to [Configure codebase](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).

#### What permissions are required for GitHub Personal Access Tokens in Harness GitHub connectors?Direct link to heading(what-permissions-are-required-for-github-personal-access-tokens-in-harness-github-connectors)

For information about configuring GitHub connectors, including required permissions for personal access tokens, go to the [GitHub connector settings reference](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/git-hub-connector-settings-reference.md).

#### Can I skip the built-in clone codebase step in my CI pipeline?Direct link to heading(can-i-skip-the-built-in-clone-codebase-step-in-my-ci-pipeline)

Yes, you can disable the built-in clone codebase step for any Build stage. For instructions, go to .

#### Can I configure a failure strategy for a built-in clone codebase step?Direct link to heading(can-i-configure-a-failure-strategy-for-a-built-in-clone-codebase-step)

No, you can't configure a [failure strategy](../../../../3k-docs/platform/overview/strategy/on-failure.md) for the built-in clone codebase step. If you have concerns about clone failures, you can , and then add a [Git Clone step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md) with a [step failure strategy](../../../../3k-docs/platform/overview/strategy/on-failure.md) at the beginning of each stage where you need to clone your codebase.

#### Can I recursively clone a repo?Direct link to heading(can-i-recursively-clone-a-repo)

Yes. You can use **Include Submodules** option under [Configure Codebase](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) or [Git Clone step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md) to clone submodules recursively.

#### Can I clone a specific subdirectory rather than an entire repo?Direct link to heading(can-i-clone-a-specific-subdirectory-rather-than-an-entire-repo)

Yes. For instructions, go to [Clone a subdirectory](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-subdirectory.md).

#### Does the built-in clone codebase step fetch all branches? How can I fetch all branches?Direct link to heading(does-the-built-in-clone-codebase-step-fetch-all-branches-how-can-i-fetch-all-branches)

You can use **Fetch Tags** option under [Configure Codebase](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) or [Git Clone step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md) to fetch all the new commits, branches, and tags from the remote repository. Setting this to `true` by checking the box is equivalent to adding the `--tags` flag.

#### Can I clone a different branch in different Build stages throughout the pipeline?Direct link to heading(can-i-clone-a-different-branch-in-different-build-stages-throughout-the-pipeline)

Yes. Refer to the configuration options for the [Git Clone step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md) to specify a **Branch Name** or **Tag Name** in the stage's settings.

#### Can I clone the default codebase to a different folder than the root?Direct link to heading(can-i-clone-the-default-codebase-to-a-different-folder-than-the-root)

Yes. Refer to the **Clone Directory options** under the [Configure Codebase](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) or [Git Clone step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md) documentation to enter an optional target path in the stage workspace where you want to clone the repo.

#### What is the default clone depth setting for CI builds?Direct link to heading(what-is-the-default-clone-depth-setting-for-ci-builds)

For information about the default clone depth setting, go to .

#### Can I change the depth of the built-in clone codebase step?Direct link to heading(can-i-change-the-depth-of-the-built-in-clone-codebase-step)

Yes. Use the setting to do this.

#### How can I reduce clone codebase time?Direct link to heading(how-can-i-reduce-clone-codebase-time)

There are several strategies you can use to improve codebase clone time:
- Depending on your build infrastructure, you can set to `1Gi` in your codebase configuration.
- For builds triggered by PRs, set the to **Source Branch** and set to `1`.
- If you don't need the entire repo contents for your build, you can disable the built-in clone codebase step and use a Run step to execute specific `git clone` arguments, such as to [clone a subdirectory](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-subdirectory.md).

#### What codebase environment or payload variables/expressions are available to use in triggers, commands, output variables, or otherwise?Direct link to heading(what-codebase-environment-or-payload-variablesexpressions-are-available-to-use-in-triggers-commands)

For a list of `<+codebase.*>` and similar expressions you can use in your build triggers and otherwise, go to the [CI codebase variables reference](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md).

#### What expression can I use to get the repository name and the project/organization name for a trigger?Direct link to heading(what-expression-can-i-use-to-get-the-repository-name-and-the-projectorganization-name-for-a-trigger)

You can use the expressions `<+eventPayload.repository.name>` or `<+trigger.payload.repository.name>` to reference the repository name from the incoming trigger payload.

If you want both the repo and project name, and your Git provider's webhook payload doesn't include a single payload value with both names, you can concatenate two expressions together, such as `<+trigger.payload.repository.project.key>/<+trigger.payload.repository.name>`.

For more information about available codebase expressions, go to the [CI codebase variables reference](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md).

#### The expression eventPayload.repository.name causes the clone step to fail when used with a Bitbucket account connector.Direct link to heading(the-expression-eventpayloadrepositoryname-causes-the-clone-step-to-fail-when-used-with-a-bitbucket-a)

Try using the expression `<+trigger.payload.repository.name>` instead.

#### Codebase expressions aren't resolved or resolve to null.Direct link to heading(codebase-expressions-arent-resolved-or-resolve-to-null)

Empty or `null` values primarily occur due to the build type \(tag, branch, or PR\) and start conditions \(manual or automated trigger\). For example, `<+codebase.branch>` is always `null` for tag builds, and `<+trigger.*>` expressions are always `null` for .

Other possible causes for `null` values are that the connector doesn't have API access enabled in the connector's settings or that your pipeline doesn't use the built-in clone codebase step.

For more information about when codebase expressions are resolved, go to [CI codebase variables reference](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md).

#### How can I share the codebase configuration between stages in a CI pipeline?Direct link to heading(how-can-i-share-the-codebase-configuration-between-stages-in-a-ci-pipeline)

The pipeline's [default codebase](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) is automatically available to each subsequent Build stage in the pipeline. When you add additional Build stages to a pipeline, **Clone Codebase** is enabled by default, which means the stage clones the default codebase declared in the first Build stage.

If you don't want a stage to clone the default codebase, you can .

#### The same Git commit is not used in all stagesDirect link to heading(the-same-git-commit-is-not-used-in-all-stages)

If your pipeline has multiple stages, each stage that has **Clone Codebase** enabled clones the codebase during stage initialization. If your pipeline uses the generic [Git connector](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/git-connector-settings-reference.md) and a commit is made to the codebase after a pipeline run has started, it is possible for later stages to clone the newer commit, rather than the same commit that the pipeline started with.

If you want to force all stages to use the same commit ID, even if there are changes in the repository while the pipeline is running, you must use a for a specific SCM provider, rather than the generic Git connector.

#### Git fetch fails with invalid index-pack output when cloning large reposDirect link to heading(git-fetch-fails-with-invalid-index-pack-output-when-cloning-large-repos)
- Error: During the **Initialize** step, when cloning the default codebase, `git fetch` throws `fetch-pack: invalid index-pack output`.
- Cause: This can occur with large code repos and indicates that the build machine might have insufficient resources to clone the repo.
- Solution: To resolve this, edit the pipeline's YAML and allocate `memory` and `cpu` resources in the `codebase` configuration. For example:

#### Clone codebase fails due to missing pluginDirect link to heading(clone-codebase-fails-due-to-missing-plugin)
- Error: Git clone fails during stage initialization, and the runner's logs contain `Error response from daemon: plugin \"<plugin>\" not found`
- Platform: This error can occur in build infrastructures that use a Harness Docker Runner, such as the [local runner build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md) or the [VM build infrastructures](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure.md).
- Cause: A required plugin is missing from your build infrastructure container's Docker installation. The plugin is required to configure Docker networks.
- Solution:
 1. On the machine where the runner is running, stop the runner.
 2. Set the `NETWORK_DRIVER` environment variable to your preferred network driver plugin \(such as `export NETWORK_DRIVER="nat"` or `export NETWORK_DRIVER="bridge"`\). For Windows, use [PowerShell variable syntax](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-5.1#using-the-variable-syntax), such as `$Env:NETWORK_DRIVER="nat"` or `$Env:NETWORK_DRIVER="bridge"`.
 3. Restart the runner.

#### How do I configure the Git Clone step? What is the Clone Directory setting?Direct link to heading(how-do-i-configure-the-git-clone-step-what-is-the-clone-directory-setting)

For details about Git Clone step settings, go to:
- [All Git Clone step settings](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md)

#### Does Harness CI support Git Large File Storage \(git-lfs\)?Direct link to heading(does-harness-ci-support-git-large-file-storage-git-lfs)

Yes. Under **Configure Codebase** or **Git Clone** step, Set **Download LFS Files** to `true` to download Git-LFS files.

#### Can I run git commands in a CI Run step?Direct link to heading(can-i-run-git-commands-in-a-ci-run-step)

Yes. You can run any commands in a Run step. With respect to Git, for example, you can use a Run step to [clone multiple code repos in one pipeline](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md), or [clone a subdirectory](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-subdirectory.md).

#### How do I handle authentication for git commands in a Run step?Direct link to heading(how-do-i-handle-authentication-for-git-commands-in-a-run-step)

You can store authentication credentials as [secrets](../../../../3k-docs/platform/secrets/secrets-management/harness-secret-manager-overview.md) and use , such as `<+secrets.getValue("YOUR_TOKEN_SECRET")>`, to call them in your git commands.

You could also [pull credentials from a git connector used elsewhere in the pipeline](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/use-git-credentials-from-codebase-connector-in-ci-pipelines-run-step.md).

#### Can I use codebase variables when cloning a codebase in a Run step?Direct link to heading(can-i-use-codebase-variables-when-cloning-a-codebase-in-a-run-step)

No. [Codebase variables](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md) are resolved only for the built-in Clone Codebase functionality. These variables are not resolved for git commands in Run steps or Git Clone steps.

#### Git connector fails to connect to the SCM service. SCM request fails with UNKNOWNDirect link to heading(git-connector-fails-to-connect-to-the-scm-service-scm-request-fails-with-unknown)

This error may occur if your [code repo connector](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md) uses **SSH** authentication. To resolve this error, make sure HTTPS is enabled on port 443. This is the protocol and port used by the Harness connection test for Git connectors.

Also, .

#### How can I see which files I have cloned in the codebase?Direct link to heading(how-can-i-see-which-files-i-have-cloned-in-the-codebase)

You can add a Run step to the beginning of your Build stage that runs `ls -ltr`. This returns all content cloned by the Clone Codebase step.

#### Why is the codebase connector config not saved?Direct link to heading(why-is-the-codebase-connector-config-not-saved)

Changes to a pipeline's codebase configuration won't save if all CI stages in the pipeline have **Clone Codebase** disabled in the Build stage's settings.

#### Can I get a list of all branches available for a manual branch build?Direct link to heading(can-i-get-a-list-of-all-branches-available-for-a-manual-branch-build)

This is not available in Harness.

#### Can I configure a trigger or manual tag build that pulls the second-to-last Git tag?Direct link to heading(can-i-configure-a-trigger-or-manual-tag-build-that-pulls-the-second-to-last-git-tag)

There is no built-in functionality for this.

Depending on your tag naming convention, if it is possible to write a regex that could resolve correctly for your repo, then you could configure a trigger to do this.

For manual tag builds, you need to enter the tag manually at runtime.

#### How can we set ENV variable for the git clone step as there is no option available in the UI to set the ENV variable for this step?Direct link to heading(how-can-we-set-env-variable-for-the-git-clone-step-as-there-is-no-option-available-in-the-ui-to-set)

Yes. Refer to the **Pre Fetch Command** under the or documentation to specify any additional Git commands to run before fetching the code.

### SCM status updates and PR checksDirect link to heading(scm-status-updates-and-pr-checks)

#### Does Harness supports Pull Request status updates?Direct link to heading(does-harness-supports-pull-request-status-updates)

Yes. Your PRs can use the build status as a PR status check. For more information, go to [SCM status checks](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/scm-status-checks.md).

#### How do I configure my pipelines to send PR build validations?Direct link to heading(how-do-i-configure-my-pipelines-to-send-pr-build-validations)

For instructions, go to .

#### What connector does Harness uses to send build status updates to PRs?Direct link to heading(what-connector-does-harness-uses-to-send-build-status-updates-to-prs)

Harness uses the pipeline's codebase connector, specified in the [pipeline's default codebase configuration](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) to send status updates to PRs in your Git provider.

#### Can I use the Git Clone step, instead of the built-in clone codebase step, to get build statues on my PRs?Direct link to heading(can-i-use-the-git-clone-step-instead-of-the-built-in-clone-codebase-step-to-get-build-statues-on-my)

No. You must use the built-in clone codebase step \(meaning, you must \) to get .

#### Pipeline status updates aren't sent to PRsDirect link to heading(pipeline-status-updates-arent-sent-to-prs)

Harness uses the pipeline's codebase connector to send status updates to PRs in your Git provider. If status updates aren't being sent, make sure that you have and that it is using the correct code repo connector. Also make sure the build that ran was a PR build and not a branch or tag build.

#### Build statuses don't show on my PRs, even though the code base connector's token has all repo permissions.Direct link to heading(build-statuses-dont-show-on-my-prs-even-though-the-code-base-connectors-token-has-all-repo-permissio)

If the user account used to generate the token does not have repository write permissions, the resulting token will not have sufficient permissions to post the build status update to the PR. Specific permissions vary by connector. For example, [GitHub connector credentials](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/git-hub-connector-settings-reference.md) require that personal access tokens have all `repo`, `user`, and `admin:repo_hook` scopes, and the user account used to generate the token must have admin permissions on the repo.

For repos under organizations or projects, check the role/permissions assigned to the user in the target repository. For example, a user in a GitHub organization can have some permissions at the organization level, but they might not have those permissions at the individual repository level.

#### Why does the status check for my PR redirect to a different PR's build Harness?Direct link to heading(why-does-the-status-check-for-my-pr-redirect-to-a-different-prs-build-harness)

This issue occurs when two PRs are created for the same commit ID. Harness CI associates builds with commits rather than specific PRs. If multiple PRs share the same commit, the latest build will replace the previous one, causing the build check on the earlier PR to redirect to the newer PR’s build. To resolve this, push a new commit to the affected PR and rebuild it. This creates a unique commit, ensuring the build check redirects to the correct PR.

#### Can I export a failed step's output to a pull request comment?Direct link to heading(can-i-export-a-failed-steps-output-to-a-pull-request-comment)

To do this, you could:
1. Modify the failed step's command to save output to a file, such as `your_command 2>&1 | tee output_file.log`.
2. After the failed step, add a Run step that reads the file's content and uses your Git provider's API to export the file's contents to a pull request comment.
3. Configure the subsequent step's [conditional execution settings](../../../../3k-docs/platform/overview/strategy/conditional-execution.md) to **Always execute this step**.

#### Does my pipeline have to have a Build stage to get the build status on the PR?Direct link to heading(does-my-pipeline-have-to-have-a-build-stage-to-get-the-build-status-on-the-pr)

Yes, the build status is updated on a PR only if a Build \(CI\) stage runs.

#### My pipeline has multiple Build stages. Is the build status updated for each stage or for the entire pipeline?Direct link to heading(my-pipeline-has-multiple-build-stages-is-the-build-status-updated-for-each-stage-or-for-the-entire-p)

The build status on the PR is updated for each individual Build stage.

#### How is the build status updated for parallel chained pipelines?Direct link to heading(how-is-the-build-status-updated-for-parallel-chained-pipelines)

For [chained pipelines](../../../../3k-docs/platform/overview/overview/blank-canvas/chained-pipeline.md), if you use a [looping strategy](../../../../3k-docs/platform/overview/strategy.md) to execute the same chained pipeline in parallel, the build status is overwritten due to the parallel chained pipelines having identical pipeline and stage IDs.

To prevent parallel chained pipelines from overwriting one another, you can try these strategies:
- Create a pipeline template for your chained pipeline, create multiple pipelines from this template that have unique pipeline identifiers, and then add those separate pipelines in parallel within the parent pipeline.
- Add a at the end of the chained pipeline's Build stage that manually updates the PR with the build status. Make sure this step alway runs, regardless of the outcome of previous steps or stages.

#### My pipeline has multiple Build stages, and I disabled Clone Codebase for some of them. Why is the PR status being updated for the stages that don't clone my codebase?Direct link to heading(my-pipeline-has-multiple-build-stages-and-i-disabled-clone-codebase-for-some-of-them-why-is-the-pr-s)

Currently, Harness CI updates the build status on a PR even if you for some build stages. We are investigating enhancements that could change this behavior.

#### Is there any character limit for the PR build status message?Direct link to heading(is-there-any-character-limit-for-the-pr-build-status-message)

Yes. For GitHub, the limit is 140 characters. If the message is too long, the request fails with `description is too long (maximum is 140 characters)`.

#### What identifiers are included in the PR build status message?Direct link to heading(what-identifiers-are-included-in-the-pr-build-status-message)

The pipeline identifier and stage identifier are included in the build status message.

#### What is the format and content of the PR build status message?Direct link to heading(what-is-the-format-and-content-of-the-pr-build-status-message)

The PR build status message format is `PIPELINE_ID-STAGE_ID — Execution status of Pipeline - PIPELINE_ID (EXECUTION_ID) Stage - STAGE_ID was STATUS`

#### I don't want to send build statuses to my PRs. I want to disable PR status updates.Direct link to heading(i-dont-want-to-send-build-statuses-to-my-prs-i-want-to-disable-pr-status-updates)

Because the build status updates operate through the default codebase connector, the easiest way to prevent sending PR status updates would be to for all Build stages in your pipeline, and then use a [Git Clone or Run step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md) to clone your codebase.

You could try modifying the permissions of the code repo connector's token so that it can't write to the repo, but this could interfere with other connector functionality.

Removing API access from the connector is not recommended because API access is required for other connector functions, such as cloning codebases from PRs, auto-populating branch names when you manually run builds, and so on.

#### Why wasn't PR build status updated for an Approval stage? Can I mark the build failed if any non-Build stage fails?Direct link to heading(why-wasnt-pr-build-status-updated-for-an-approval-stage-can-i-mark-the-build-failed-if-any-non-build)

Build status updates occur for Build stages only.

#### Failed pipelines don't block PR mergesDirect link to heading(failed-pipelines-dont-block-pr-merges)

Harness only sends pipeline statuses to your PRs. You must configure branch protection rules \(such as status check requirements\) and other checks in your SCM provider's configuration.

#### Can we configure the CI pipeline to send the status check for the entire pipeline instead of sending it for individual stage?Direct link to heading(can-we-configure-the-ci-pipeline-to-send-the-status-check-for-the-entire-pipeline-instead-of-sending)

Currently, the status check is sent for each CI stage execution and it can not be configured to send one status check for the entire pipeline when you have multiple CI stages within the pipeline.

#### How to create a pull request in github using a CI pipeline?Direct link to heading(how-to-create-a-pull-request-in-github-using-a-ci-pipeline)

There isn't a built-in step available to create a PR in Git Hub from a Harness pipeline. We could run a custom script in a shell script step to invoke the GitHub API to create PR. A sample command is given below

### Pipeline initialization and Harness CI imagesDirect link to heading(pipeline-initialization-and-harness-ci-images)

#### Initialize step fails with a "Null value" error or timeoutDirect link to heading(initialize-step-fails-with-a-null-value-error-or-timeout)

This can occur if an expression or variable is called before it's value is resolved, if a variable/expression references a secret that doesn't exist, or if an expression incorrectly references a secret \(such as the incorrect scope path or secret ID\).

In Build \(CI\) stages, steps run in separate containers/build pods, and the pipeline can only successfully .

For example, assume you have a step \(named, for example, `my-cool-step`\) that uses an expression to reference the output variable of a step in a [repeat looping strategy](../../../../3k-docs/platform/overview/strategy.md). If `my-cool-step` runs before the repeat loop completes, then the expression's value isn't resolved and therefore it isn't available when `my-cool-step` calls that value.

Depending on how your expression/variable's value is generated, you need to either rearrange the flow of steps in your stage/pipeline or determine how you can provide the value earlier \(such as by declaring it in a pipeline variable or stage variable\).

**With a Kubernetes cluster build infrastructure, all step-level variables must be resolved upfront during pod creation.** Therefore, steps referencing output variable from prior steps in the same stage resolve as null, regardless of how the steps are arranged in your stage. To avoid this, generate the output variables in a prior *stage* and then use an expression referencing the value from the prior stage, for example:

Similarly, **when using step groups or step group templates with a Kubernetes cluster build infrastructure, Harness can resolve only*****stage*****variables and*****pipeline*****variables during initialization.** Step/group variables resolve as null. This is because stage and pipeline variables are available to be resolved when creating the Kubernetes pod, and step/step group variables are not. In this case, if you encounter the `null value` error and you are using step-level variables, try configuring these as stage or pipeline variables instead.

Make sure to update the if you change them from step variables to stage/pipeline variables.

#### Initialize step occasionally times out at 8 minutesDirect link to heading(initialize-step-occasionally-times-out-at-8-minutes)

Eight minutes is the default time out limit for the Initialize step. If your build is hitting the timeout limit due to resource constraints, such as pulling large images, you can increase the in the stage Infrastructure settings.

#### Can we run multiple steps in a single container in containerised step group?Direct link to heading(can-we-run-multiple-steps-in-a-single-container-in-containerised-step-group)

No, You can't run all the steps in a single container, but you can run it in a single pod and share the data using `shared-path` config in the step group.

#### Problems cloning code repo during initialization.Direct link to heading(problems-cloning-code-repo-during-initialization)

For codebase issues, go to .

#### When a pipeline pulls artifacts or images, are they stored on the delegate?Direct link to heading(when-a-pipeline-pulls-artifacts-or-images-are-they-stored-on-the-delegate)

Artifacts and images are pulled into the , which is a temporary volume that exists during stage execution. Images are not stored on the delegate during pipeline execution. In a Kubernetes cluster build infrastructure, build stages run on build pods that are cleaned automatically after the execution.

#### Can I get a list of internal Harness-specific images that CI uses?Direct link to heading(can-i-get-a-list-of-internal-harness-specific-images-that-ci-uses)

For information about the backend/Harness-specific images that Harness CI uses to execute builds, including how to get a list of images and tags that your builds use, go to [Harness CI images](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/harness-ci.md).

#### How often are Harness CI images updated?Direct link to heading(how-often-are-harness-ci-images-updated)

Harness publishes updates for all CI images on the second and fourth Monday of each month. For more information, go to .

#### How do I get a list of tags available for an image in the Harness image registry?Direct link to heading(how-do-i-get-a-list-of-tags-available-for-an-image-in-the-harness-image-registry)

To list all available tags for an image in `app.harness.io/registry`, call the following endpoint and replace `IMAGE_NAME` with the name of the image you want to query.

#### What access does Harness use to pull the Harness internal images from the public image repo?Direct link to heading(what-access-does-harness-use-to-pull-the-harness-internal-images-from-the-public-image-repo)

By default, Harness uses anonymous access to pull Harness images.

If you have security concerns about using anonymous access or pulling Harness-specific images from a public repo, you can [change how your builds connect to the Harness container image registry](../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md).

#### Can I use my own private registry to store Harness CI images?Direct link to heading(can-i-use-my-own-private-registry-to-store-harness-ci-images)

Yes, you can [pull Harness CI images from a private registry](../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md).

If you take this approach, you might not need all the Harness images. For example, you only need the SSCA images if you use the SSCA module.

#### Build failed with "failed to pull image" or "ErrImagePull"Direct link to heading(build-failed-with-failed-to-pull-image-or-errimagepull)
- **Error messages:** `ErrImagePull` or some variation of the following, which may have a different image name, tag, or registry: `Failed to pull image "artifactory.domain.com/harness/ci-addon:1.16.22": rpc error: code = Unknown desc = Error response from daemon: unknown: Not Found.`
- **Causes:**
 - Harness couldn't pull an image that is needed to run the pipeline.
 - `ErrImagePull` can be caused by networking issues or if the specified image doesn't exist in the specified repository.
 - `Failed to pull image - Not Found` means that a Harness-specific image or tag, in this case `ci-addon:1.16.22`, isn't present in the specified artifact repository, and you are using the `account.harnessImage` connector to pull Harness images. You can use this connector to pull from your own registry or to pull images from any Docker registry, but it is also used to pull Harness-required CI images. Modifying this connector can cause it to fail to pull the necessary Harness CI images.
- **Solutions:**
 - If you modified the built-in Harness Docker connector, check the connector's configuration to make sure it uses one of the compatible methods for pull Harness-required images, as described in [Connect to the Harness container image registry](../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md).
 - If you are trying to pull images from your own registry, check your configuration for [pulling Harness images from a private registry](../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md). You might need to use a different connecter than the built-in Harness Docker connector.
 - If you , check that your configuration uses valid tags that are present in the repository from which Harness is attempting to pull the tags.
 - If you believe the issue is due to networking issues, try again later if you think the issue is transient, or check your connector or network configuration to make sure Harness is able to connect to the given registry.

#### What pipeline environment variables are there for CI pipelines?Direct link to heading(what-pipeline-environment-variables-are-there-for-ci-pipelines)

Go to the [CI environment variables reference](../../../../continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/ci-env-var.md).

#### Docker Hub rate limitingDirect link to heading(docker-hub-rate-limiting)

By default, Harness uses anonymous Docker access to pull Harness-required images. If you experience rate limiting issues when pulling images, try the solutions described in .

#### Does the Initialize step count towards Harness Cloud build credit usage?Direct link to heading(does-the-initialize-step-count-towards-harness-cloud-build-credit-usage)

No. Pipeline initialization isn't included in your build minutes.

#### How can I fix the issue where the Git clone is being treated as a submodule?Direct link to heading(how-can-i-fix-the-issue-where-the-git-clone-is-being-treated-as-a-submodule)

You can resolve this by setting the Submodules Strategy to False. This will prevent the repository from being initialized as a submodule.

You can either:
- Through the UI: Go to the GitClone step in the Harness UI and set Submodules Strategy to False.
- Through the YAML: Update the pipeline YAML file by setting submoduleStrategy: "false" in the GitClone step configuration.

### Build and push imagesDirect link to heading(build-and-push-images)

#### Where does a pipeline get code for a build?Direct link to heading(where-does-a-pipeline-get-code-for-a-build)

The codebase declared in the first stage of a pipeline becomes the pipeline's . If your build requires files from multiple repos, you can [clone additional repos](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md).

#### How do I use a Harness CI pipeline to build and push artifacts and images?Direct link to heading(how-do-i-use-a-harness-ci-pipeline-to-build-and-push-artifacts-and-images)

You can use Build and Push steps or Run steps. For information about this go to [Build and push artifacts and images](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-upload-an-artifact.md).

#### I need to get the Maven project version from pom.xml and pass it as a Docker build argumentDirect link to heading(i-need-to-get-the-maven-project-version-from-pomxml-and-pass-it-as-a-docker-build-argument)

To do this, you can:
1. Use a Run step to get the version and assign it to a variable. For example, you could use a command like:
2. Specify this variable as an from the Run step.
3. Use an expression to in your build arguments, such as in the Build and Push to Docker step's or `docker build` commands executed in a Run step.

#### Where do I store Maven project settings.xml in Harness CI?Direct link to heading(where-do-i-store-maven-project-settingsxml-in-harness-ci)

For information about this, go to [Maven settings.xml](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/maven-settings-xml.md).

#### How do I publish maven artifacts to AWS CodeArtifact?Direct link to heading(how-do-i-publish-maven-artifacts-to-aws-codeartifact)

Typically, this is configured within your Maven settings.xml file to publish artifacts upon build, as explained in the AWS documentation on [Use CodeArtifact with mvn](https://docs.aws.amazon.com/codeartifact/latest/ug/maven-mvn.md#publishing-artifacts).

However, if you're not publishing directly via Maven, you can push directly using the AWS CLI or cURL, as explained in the AWS documentation on [Publishing with curl](https://docs.aws.amazon.com/codeartifact/latest/ug/maven-curl.md).

#### Gradle build, daemon, OOM, and other Gradle issuesDirect link to heading(gradle-build-daemon-oom-and-other-gradle-issues)

For Gradle build or daemon issues, go to the Knowledge Base article on [Gradle build and daemon issues](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/gradle-daemon.md).

#### Can I push without building?Direct link to heading(can-i-push-without-building)

Harness CI provides several options to . The **Upload Artifact** steps don't include a "build" component.

#### Can I build without pushing?Direct link to heading(can-i-build-without-pushing)

You can [build without pushing](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md).

#### What drives the Build and Push steps? What is kaniko?Direct link to heading(what-drives-the-build-and-push-steps-what-is-kaniko)

With Kubernetes cluster build infrastructures, Build and Push steps use [Chainguard's maintained Kaniko fork](https://github.com/chainguard-forks/kaniko/blob/main/README.md). Other build infrastructures use [drone-docker](https://github.com/drone-plugins/drone-docker/blob/master/README.md). Kaniko can run as non-root in many cases. Root access is only required when your Dockerfile performs privileged operations.

For more information, go to:
#### Can I set kaniko and drone-docker runtime flags, such as skip-tls-verify or custom-dns?Direct link to heading(can-i-set-kaniko-and-drone-docker-runtime-flags-such-as-skip-tls-verify-or-custom-dns)

Yes, you can on any Build and Push step.

#### Can I run Build and Push steps as non-root? Does kaniko support non-root users?Direct link to heading(can-i-run-build-and-push-steps-as-non-root-does-kaniko-support-non-root-users)

With a Kubernetes cluster build infrastructure, **Build and Push** steps use the Kaniko plugin. Kaniko can run as non-root in many cases. Root access is only required when your Dockerfile performs privileged operations \(e.g., installing system packages, modifying root-owned directories\). If your Dockerfile requires privileged operations and your policy prohibits root, you can use the Buildah plugin to [build and push with non-root users](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md).

#### Can I run Build and Push steps as root if my build infrastructure runs as non-root?Direct link to heading(can-i-run-build-and-push-steps-as-root-if-my-build-infrastructure-runs-as-non-root)

If your build infrastructure is configured to run as a non-root user \(meaning you have set `runAsNonRoot: true`\), you can run a specific step as root by setting **Run as User** to `0` in the step's settings. This setting uses the root user for this specific step while preserving the non-root user configuration for the rest of the build. This setting is not available for all build infrastructures, as it is not applicable to all build infrastructures.

#### What if my security policy doesn't allow running as root?Direct link to heading(what-if-my-security-policy-doesnt-allow-running-as-root)

If your security policy strictly forbids running any step as root, you can use the buildah plugin to [build and push with non-root users](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md).

The buildah plugin requires that you use a Kubernetes cluster build infrastructure that is configured to run as non-root with `anyuid SCC` \(Security Context Constraints\) enabled. For information about the buildah plugin, go to [Build and push with non-root users](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md).

#### Can I enable BuildKit support with Build and Push steps? How do I run Docker build commands with buildkit enabled?Direct link to heading(can-i-enable-buildkit-support-with-build-and-push-steps-how-do-i-run-docker-build-commands-with-buil)

The to build images. If you need to use BuildKit, you can't use the built-in Build and Push steps.

Instead, you need to:
1. [Run Docker-in-Docker in a Background step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md).
2. Run `docker build` and `docker push` commands in a Run step. To run `docker build` with builtkit enabled, use something like:

#### Is there a way to use a newer or older version of kaniko?Direct link to heading(is-there-a-way-to-use-a-newer-or-older-version-of-kaniko)

Yes, you can update the tag for the kaniko image that Harness uses, as explained in .

#### Does a kaniko build use images cached locally on the node? Can I enable caching for kaniko?Direct link to heading(does-a-kaniko-build-use-images-cached-locally-on-the-node-can-i-enable-caching-for-kaniko)

By default, kaniko does not use the node cache. It performs a full container image build from scratch, so it always pulls the base image. If you want kaniko to cache images and use previously-built layers that haven't changed, specify the **Remote Cache Repository** setting in the Build and Push step. If not specified, caching isn't used. Layer caching can significantly speed up the image building process.

#### How can I improve build time when a Build and Push step isn't able to apply remote caching or doesn't cache effectively?Direct link to heading(how-can-i-improve-build-time-when-a-build-and-push-step-isnt-able-to-apply-remote-caching-or-doesnt)

Make sure your Docker file is configured in least- to most-often changed. Make sure it installs dependencies before moving other files. Docker Layer Caching depends on the order that layers are loaded in your Dockerfile. As soon as it detects a changed layer, it reloads all subsequent layers. Therefore, may sure your Dockerfile is structured for optimum caching efficiency.

#### Where does the Build and Push to ECR step pull the base images specified in the Dockerfile?Direct link to heading(where-does-the-build-and-push-to-ecr-step-pull-the-base-images-specified-in-the-dockerfile)

By default, the [Build and Push to ECR step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ecr-step-settings.md) downloads base images from the public container registry. You can use the setting to specify an authenticated connector to use. This can prevent rate limiting issues.

#### How can I configure the Build and Push to ECR step to pull base images from a different container registry or my internal container registry?Direct link to heading(how-can-i-configure-the-build-and-push-to-ecr-step-to-pull-base-images-from-a-different-container-re)

Create a Docker connector for your desired container registry and use it in the setting.

#### Build and Push to ECR step fails with error building image, failed to execute command, exec format errorDirect link to heading(build-and-push-to-ecr-step-fails-with-error-building-image-failed-to-execute-command-exec-format-err)
- Error: `Error building image: error building stage: failed to execute command: starting command: ...: exec format error`
- Cause: This error can occur if you're running an ARM node pool instead of AMD.
- Solution: Change your node pool to AMD and retry the build.

#### Build and Push to ECR step fails with error checking push permissionsDirect link to heading(build-and-push-to-ecr-step-fails-with-error-checking-push-permissions)

Go to the [Build and Push to ECR error article](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/delegate-eks-cluster.md).

#### Where does the Build and Push step expect the Dockerfile to be?Direct link to heading(where-does-the-build-and-push-step-expect-the-dockerfile-to-be)

The Dockerfile is assumed to be in the root folder of the codebase. You can use the **Dockerfile** setting in a Build and Push step to specify a different path to your Dockerfile.

#### Can I use Harness expressions in my Dockerfile?Direct link to heading(can-i-use-harness-expressions-in-my-dockerfile)

No. [Harness expressions](../../../../3k-docs/platform/variables-and-expressions/harness-variables.md) aren't supported in Dockerfiles.

#### Why isn't the Build and Push step parsing the syntax in my Dockerfile?Direct link to heading(why-isnt-the-build-and-push-step-parsing-the-syntax-in-my-dockerfile)

In a Kubernetes cluster build infrastructure, Build and Push steps use kaniko, which doesn't support `# syntax` in the Dockerfile.

If you need to parse `syntax` in your builds, you can't use the Build and Push steps. Instead, you can or [run Docker-in-Docker in a Background step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md) with buildkit enabled.

#### Why doesn't the Build and Push step include the content of VOLUMES from my Dockerfile in the final image?Direct link to heading(why-doesnt-the-build-and-push-step-include-the-content-of-volumes-from-my-dockerfile-in-the-final-im)

In a Kubernetes cluster build infrastructure, the Build and Push steps use kaniko. Kaniko optimizes the build process by creating directories for volumes, but it skips copying the contents into image layers. This behavior is expected and enhances the efficiency of the build.

If you want to include the volume content in the image layers, consider using `COPY` instructions in your Dockerfile to directly copy the data into the image during the build.

#### Can I use images from multiple Azure Container Registries \(ACRs\)?Direct link to heading(can-i-use-images-from-multiple-azure-container-registries-acrs)

Yes. Go to [Use images from multiple ACRs](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/using-images-from-multiple-acr.md).

#### Is remote caching supported in Build and Push steps?Direct link to heading(is-remote-caching-supported-in-build-and-push-steps)

Harness supports multiple Docker layer caching methods depending on what infrastructure is used. Go to [Docker layer caching](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) to learn more.

#### Build and Push to Docker fails with kaniko container runtime errorDirect link to heading(build-and-push-to-docker-fails-with-kaniko-container-runtime-error)

Go to the [Kaniko container runtime error article](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/kaniko-container-runtime-error.md).

#### When using 'Build and Push' steps with Base Image Connector, can I pull and push from two different docker registries that have same prefix for registry URL ?Direct link to heading(when-using-build-and-push-steps-with-base-image-connector-can-i-pull-and-push-from-two-different-doc)

No, when using Base Image Connector, ensure the prefix of the url used for pulling is different than the prefix of the url in the connector used for pushing.

Docker uses a configuration file to store authentication details. If two registry URLs share the same prefix, Docker will only create a single authentication entry for that prefix, which will cause a conflict when accessing the second registry.

As an example, both `https://index.docker.io/v1/abc/test1` and `https://index.docker.io/v1/xyz/test2` have the same prefix `https://index.docker.io/v1/`, so Docker cannot differentiate between them for authentication, causing the second set of credentials to overwrite the first.

#### What is the default build context when using Build and Push steps?Direct link to heading(what-is-the-default-build-context-when-using-build-and-push-steps)

The default build context is the stage workspace directory, which is `/harness`.

#### Why is the Build and Push step trying to push to a public Docker Hub repository even though the connector used in the step points to an internal container registry?Direct link to heading(why-is-the-build-and-push-step-trying-to-push-to-a-public-docker-hub-repository-even-though-the-conn)

This can occur if the Build and Push step doesn't have the repo's Fully Qualified Name \(FQN\), even if your Docker connector points to an internal private container registry.

Make sure to use the FQN for the repo when pushing to an internal private container registry.

#### Why do I get an out of memory error when pushing images to Docker Hub?Direct link to heading(why-do-i-get-an-out-of-memory-error-when-pushing-images-to-docker-hub)

The Build and Push to Docker step can return out of memory errors, such as:

To address this error, enable the in the Build and Push step.

You can also try , if these settings are applicable to your build infrastructure.

#### Can I configure build secrets on Build and Push steps?Direct link to heading(can-i-configure-build-secrets-on-build-and-push-steps)

No. Currently, **Build and Push** steps don't support build secrets.

#### Which step can I use to build and push to a JFrog Docker registry?Direct link to heading(which-step-can-i-use-to-build-and-push-to-a-jfrog-docker-registry)

[You can use the Build and Push to Docker step to build and push to JFrog Docker registries.](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-jfrog.md)

#### Why build and push to ECR step is failing with the error failed to create docker config: Username must be specified for registry?Direct link to heading(why-build-and-push-to-ecr-step-is-failing-with-the-error-failed-to-create-docker-config-username-mus)

This could happen when you have the build and push to ECR step with a base connecter which is configured with anonymous auth type. Base connector configured in the build and push to ECR step should be an authenticated connector

#### Why is the kaniko flags with the built-in build and push step is not working when we run the build on Harness cloud?Direct link to heading(why-is-the-kaniko-flags-with-the-built-in-build-and-push-step-is-not-working-when-we-run-the-build-o)

The build and push step doesn’t use kaniko while running the build on Harness cloud instead it uses drone-docker plugin hence the kaniko flags wont work

#### Does Harness have an artifact repository where the artifacts generated in the CI stage can be pushed and then use them in the subsequent CD stages?Direct link to heading(does-harness-have-an-artifact-repository-where-the-artifacts-generated-in-the-ci-stage-can-be-pushed)

Harness currently doesn't provide a hosted artifact repository however you can push the artifact to the other popular artifact repos. More details about the same can be referred in the [doc](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts.md)

#### Why Build and Push Steps Don't Support V2 API URLs?Direct link to heading(why-build-and-push-steps-dont-support-v2-api-urls)

If you encounter authentication errors when using `https://registry.hub.docker.com/v2/` or `https://index.docker.io/v2/` during build and push steps, consider either using V1 API URLs or authenticating with a Personal Access Token \(PAT\) for V2 API URLs.

When using the V2 Docker registry API, authentication issues can arise due to how authorization tokens are generated. Specifically, the JWT \(JSON Web Token\) used for authentication in the V2 API may lack the proper scope required for push/pull actions.

Here’s the key difference:
- **Username/Password Authentication**: When using a username and password, the generated token often lacks the necessary scope details \(e.g., actions like `push` and `pull`\). This can cause issues when trying to authenticate with the registry during build and push steps.
- **Personal Access Token \(PAT\) Authentication**: A PAT provides more detailed scope information in the authentication headers, ensuring the correct access levels for pushing and pulling images. With a PAT, the JWT scope is properly set, allowing seamless authentication for build and push operations.

Here’s an example of a properly scoped token when using a PAT:

In this example, the `actions` \(pull, push\) and the repository name are correctly defined, ensuring the token provides the appropriate access permissions.

To avoid authentication issues, it's recommended to either use a PAT when configuring build and push steps for Docker registries with the V2 API or, if using a username and password, switch to the V1 API.

#### Authentication issues \(toomanyrequests: You have reached your unauthenticated pull rate limit.\)Direct link to heading(authentication-issues-toomanyrequests-you-have-reached-your-unauthenticated-pull-rate-limit)

**Harness Cloud Setup with Build and Push Steps**

If you are using Harness Cloud, please note that anonymous pulls will be tied to the IP pool assigned to the region for all Harness customers. This means that all Harness customers would utilize the [same pool of "rate limit" as defined by Docker](https://docs.docker.com/docker-hub/usage/).

In order to resolve these issues, select a `Base Image Connector` to be used for pulling the image. Please keep in mind the rules regarding Docker API versions for the Docker Registry URL \(Please see the above \)

In **most cases** customer should set up a Docker Connector utilizing the `https://index.docker.io/v1` registry URL for Harness Cloud builds.

Please also note that if you receive a "You have reached your **unauthenticated** pull rate limit." message even after setting up a `Base Image Connector`, this indicates a failure in resolving the JWT token, which causes the pull to default back to attempting an unauthenticated request.

**Docker Connector with Valid Credentials but using a Private Registry/Improper configuration**

Customers may encounter the `toomanyrequests: You have reached your unauthenticated pull rate limit.` error for their Build and Push steps \(ECR, Docker, etc\) despite having a valid Docker Connector set and credentials.

This is due to utilizing the v2 registry API for a private repository pull. The fallback will be that Docker will attempt an unauthorized request, which results in the above response. Please see the above .

Please note that the key is located in the **unauthenticated** part of the message. If you are hitting a rate limit with your credentials, the message will not include a reference to an unauthenticated pull request.

#### How can user access the secrets as files in a Docker build without writing them to layers?Direct link to heading(how-can-user-access-the-secrets-as-files-in-a-docker-build-without-writing-them-to-layers)

The **build and push** steps used to build Docker images have a context field. Users can use the context field in the build and push steps to mount the current directory at `/harness`. By copying your files to a specific directory and then mounting them, you can avoid writing secrets into the Docker image layers.

#### Why do Build and Push steps fail with "Error while loading buildkit image: exit status 1" when /var/lib/docker is included in shared paths during DIND execution?Direct link to heading(why-do-build-and-push-steps-fail-with-error-while-loading-buildkit-image-exit-status-1-when-varlibdo)

**Build and Push** steps fail with the error "Error while loading buildkit image: exit status 1" when `/var/lib/docker` is included in the shared paths during Docker-in-Docker \(DIND\) execution because DIND creates a Docker daemon using this path, and sharing it across steps causes conflicts when multiple build steps try to create and access their own Docker daemons. To resolve this, remove `/var/lib/docker` from the shared paths configuration, which prevents conflicts and allows **Build and Push** steps to execute successfully.

#### How can I block or restrict image pulls in my Harness CI pipelines?Direct link to heading(how-can-i-block-or-restrict-image-pulls-in-my-harness-ci-pipelines)

To enforce stricter network control or restrict use of external registries during CI builds, here are two common approaches:

Option 1: Use a Run Step to Dynamically Block a Website \(e.g., a registry\)

You can block network access to specific domains like `example.com` by using a Run step in your pipeline that applies iptables rules before any potentially unsafe step runs.

Here’s a sample Harness CI pipeline that blocks access to `example.com`:

Use this when:
- You want to restrict access to specific URLs during pipeline execution.
- You need fine-grained, dynamic blocking based on domains or IPs.
- You're running builds in Harness Cloud with Linux runners.

Option 2: Use OPA Policy to Deny docker pull Commands

For governance at scale, you can apply OPA policies to deny pipelines that contain docker pull or other blacklisted commands.

Here’s a sample OPA policy:
- You want to enforce compliance across many teams or orgs
- You don’t want to manually edit pipelines
- You prefer policy-as-code to manage CI guardrails

### Upload artifactsDirect link to heading(upload-artifacts)

#### Can I send emails from CI pipelines?Direct link to heading(can-i-send-emails-from-ci-pipelines)

You can [use the Drone Email plugin to send emails and attachments from CI pipelines](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/drone-email-plugin.md).

#### How do I show content on the Artifacts tab?Direct link to heading(how-do-i-show-content-on-the-artifacts-tab)

You can use the [Artifact Metadata Publisher plugin](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md) to store artifact URLs and display them on the Artifacts tab.

#### Is it possible to publish custom data, such as outputs from variables or custom messages, to the Artifacts tab?Direct link to heading(is-it-possible-to-publish-custom-data-such-as-outputs-from-variables-or-custom-messages-to-the-artif)

Currently, the Artifacts tab contains only links. Therefore, any content you want to make available on the Artifacts tab must be uploaded to cloud storage and then queried. You can [use the Artifacts Metadata Publisher plugin](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md) for this.

You can provide one or more URLs to artifacts. For example, to reference artifacts stored in S3 buckets, you can provide the URL to the target artifact, such as `https://BUCKET.s3.REGION.amazonaws.com/TARGET/ARTIFACT_NAME_WITH_EXTENSION`. If you uploaded multiple artifacts, you can provide a list of URLs. If your S3 bucket is private, use the console view URL, such as `https://s3.console.aws.amazon.com/s3/object/BUCKET?region=REGION&prefix=TARGET/ARTIFACT_NAME_WITH_EXTENSION`.

In addition to the console view URL, you can reference privately-stored artifact by generating pre-signed URLs or temporary URLs, such as Google Cloud Storage signed URLs or AWS S3 pre-signed URLs.

#### Does the Upload Artifacts to S3 step compress files before uploading them?Direct link to heading(does-the-upload-artifacts-to-s3-step-compress-files-before-uploading-them)

No. If you want to upload a compressed file, you must use a [Run step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to compress the artifact before uploading it.

#### Can I trim the parent folder name before uploading to S3?Direct link to heading(can-i-trim-the-parent-folder-name-before-uploading-to-s3)

Yes. Go to [Trim parent folder name when uploading to S3](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/trimming-parent-folder-name-while-uploading-files-to-s3.md).

#### Connector errors with Upload Artifacts to S3 step.Direct link to heading(connector-errors-with-upload-artifacts-to-s3-step)

There are a variety of potential causes for AWS connector errors due to specific requirements for the .

#### Can I use non-default ACLs, IAM roles, or ARNs with the Upload Artifacts to S3 step?Direct link to heading(can-i-use-non-default-acls-iam-roles-or-arns-with-the-upload-artifacts-to-s3-step)

Yes, but there are specific requirements for the .

#### Does the Upload Artifacts to GCS step support GCP connectors that inherit delegate credentials?Direct link to heading(does-the-upload-artifacts-to-gcs-step-support-gcp-connectors-that-inherit-delegate-credentials)

No. Currently, the [Upload Artifacts to GCS step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-gcs-step-settings.md) doesn't support GCP connectors that inherit delegate credentials.

#### Upload Artifacts to JFrog step throws certificate signed by unknown authorityDirect link to heading(upload-artifacts-to-jfrog-step-throws-certificate-signed-by-unknown-authority)

If you get a `certificate signed by unknown authority` error with the [Upload Artifacts to JFrog step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md), make sure the correct server certificates are uploaded to the correct container path. For example, the container path for Windows is `C:/Users/ContainerAdministrator/.jfrog/security/certs`.

#### Can I run the Upload Artifacts to JFrog Artifactory step with a non-root user?Direct link to heading(can-i-run-the-upload-artifacts-to-jfrog-artifactory-step-with-a-non-root-user)

Yes. By default, the jfrog commands in the [Upload Artifacts to JFrog Artifactory](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md) step create a `.jfrog` folder at the root level of the stage workspace, which fails if you use a non-root user.

Set JFROG\_CLI\_HOME\_DIR as Stage variable to change the folder in which .jfrog will be created, to a path you have write access.

#### mkdir permission denied when running Upload Artifacts to JFrog as non-rootDirect link to heading(mkdir-permission-denied-when-running-upload-artifacts-to-jfrog-as-non-root)

With a Kubernetes cluster build infrastructure, the [Upload Artifacts to JFrog step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md) must run as root. If you set **Run as User** to anything other than `0`, the step fails with `mkdir /.jfrog: permission denied`.

#### What is PLUGIN\USERNAME and PLUGIN\PASSWORD used in the Upload Artifacts to JFrog Artifactory step?Direct link to heading(what-is-pluginusername-and-pluginpassword-used-in-the-upload-artifacts-to-jfrog-artifactory-step)

These are derived from your .

#### Can I upload files at the root of an S3 bucket?Direct link to heading(can-i-upload-files-at-the-root-of-an-s3-bucket)

Currently, you can't upload files to the root of an S3 bucket due to the glob pattern that Harness uses.

If there are too many nested directories in your uploaded files, you can use a **Run** step to [flatten nested directories](https://www.baeldung.com/linux/flattening-nested-directory) to cache before running the Save Cache or Upload Artifact step. users can have a run step to flatten the directory before uploading.

#### How can user resolve S3 bucket permission issue in save cache in S3 step?Direct link to heading(how-can-user-resolve-s3-bucket-permission-issue-in-save-cache-in-s3-step)

If the AWS connector is configured with the cross-account role ARN, the user needs to configure the `PLUGIN_USER_ROLE_ARN` stage variable as suggested in

### Test reportsDirect link to heading(test-reports)

#### Test reports missing or test suites incorrectly parsedDirect link to heading(test-reports-missing-or-test-suites-incorrectly-parsed)

The parsed test report in the **Tests** tab comes strictly from the provided test reports \(declared in the step's **Report Paths**\). Test reports must be in JUnit XML format to appear on the **Tests** tab, because Harness parses test reports that are in JUnit XML format only. It is important to adhere to the standard [JUnit format](https://llg.cubic.org/docs/junit/) to improve test suite parsing. For more information, go to [Format test reports](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md).

#### What if my test tool's default report format isn't JUnit?Direct link to heading(what-if-my-test-tools-default-report-format-isnt-junit)

There are converters available for many test tools that don't produce results in JUnit format by default.

For example, the default report format for Jest is JSON, and you can use the Jest JUnit Reporter to convert the JSON results to JUnit XML format.

For more information, go to [Format test reports](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md).

#### Can I specify multiple paths for test reports in a Run step?Direct link to heading(can-i-specify-multiple-paths-for-test-reports-in-a-run-step)

Yes, you can specify multiple paths for test reports. Ensure that the reports do not contain duplicate tests when specifying multiple paths.

#### Why is the test report truncated in Tests tab?Direct link to heading(why-is-the-test-report-truncated-in-tests-tab)

The Tests tab truncates content if a field in your test report XML file surpasses 8,000 characters.

#### Run step in a containerized step group can't publish test reports, and it throws "Unable to collect test reports" though the report path is correctlyDirect link to heading(run-step-in-a-containerized-step-group-cant-publish-test-reports-and-it-throws-unable-to-collect-tes)

Currently, publishing test reports from a Run step in a CD containerized step group is not supported. Try running your tests in a Build \(CI\) stage.

#### Is the Tests tab only for Test Intelligence?Direct link to heading(is-the-tests-tab-only-for-test-intelligence)

No. Test reports from tests run in Run steps also appear there if they are [correctly formatted](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md).

### Test splittingDirect link to heading(test-splitting)

#### Does Harness support test splitting \(parallelism\)?Direct link to heading(does-harness-support-test-splitting-parallelism)

Yes, you can [split tests in Harness CI](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md).

#### Does Test Intelligence split tests? Why would I use test splitting with Test Intelligence?Direct link to heading(does-test-intelligence-split-tests-why-would-i-use-test-splitting-with-test-intelligence)

Test Intelligence doesn't split tests. Instead, Test Intelligence selects specific tests to run based on the changes made to your code. It can reduce the overall number of tests that run each time you make changes to your code.

For additional time savings, you can [apply test splitting in addition to Test Intelligence](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v2.md). This can further reduce your test time by splitting the selected tests into parallel workloads.

#### How can I receive an execution report via email for our Test suite in Harness?Direct link to heading(how-can-i-receive-an-execution-report-via-email-for-our-test-suite-in-harness)

In Harness, you can use the Email plugin in your CI pipeline to export reports and other artifacts via email. This allows you to send the execution report directly to your desired recipients without needing to push it to a Git repository.

For more details on how to set up the email notifications, you can refer to these documents: [Using the Email Plugin in CI](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/drone-email-plugin.md) [Exploring CI Plugins in Harness](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/explore-ci-plugins.md)

### Build IntelligenceDirect link to heading(build-intelligence)

#### What affects hash key calculation in Build Intelligence?Direct link to heading(what-affects-hash-key-calculation-in-build-intelligence)

Build Intelligence uses a hash key to manage cache artifacts. This hash is derived from a combination of:
- Source code contents
- Build tool arguments
- Build dependencies
- Build configuration files \(e.g., pom.xml\)
- The build environment

Any change in these elements — even small ones — will result in a new hash key, and therefore a different cache entry.

This behavior is driven by the build tool itself, not Harness. For more details, refer to the [official Apache Maven Build Cache Extension documentation](https://maven.apache.org/extensions/maven-build-cache-extension/remote-cache.md).

### Test IntelligenceDirect link to heading(test-intelligence)

#### How do I use Test Intelligence?Direct link to heading(how-do-i-use-test-intelligence)

For instructions, go to [Test Intelligence overview](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md).

#### Can Test Intelligence speed up my build times? What are the benefits of Test Intelligence?Direct link to heading(can-test-intelligence-speed-up-my-build-times-what-are-the-benefits-of-test-intelligence)

Test Intelligence improves test time by running only the unit tests required to confirm the quality of the code changes that triggered a build. It can identify negative trends and help you gain insight into unit test quality. For more information, go to [Test Intelligence overview](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md).

#### What criteria does Test Intelligence use to select tests?Direct link to heading(what-criteria-does-test-intelligence-use-to-select-tests)

For information about how Test Selection selects tests, go to [Test Intelligence overview](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md).

#### If the Run Tests step fails, does the Post-Command script run?Direct link to heading(if-the-run-tests-step-fails-does-the-post-command-script-run)

No. The Post-Command script runs only if the Run Tests step succeeds.

#### Can I limit memory and CPU for Run Tests steps running on Harness Cloud?Direct link to heading(can-i-limit-memory-and-cpu-for-run-tests-steps-running-on-harness-cloud)

No. Resource limits are not customizable when using Harness Cloud or self-managed VM build infrastructures. In these cases, the step can consume the entire memory allocation of the VM.

#### Does TI work if I disable Clone Codebase?Direct link to heading(does-ti-work-if-i-disable-clone-codebase)

Test Intelligence requires that you use enable the built-in Clone Codebase functionality.

Test Intelligence won't work if you clone your repo *only* through a **Git Clone** step or a **Run** step.

#### How can I understand the relationship between code changes and the selected tests?Direct link to heading(how-can-i-understand-the-relationship-between-code-changes-and-the-selected-tests)

On the Tests tab, the visualization call graph provides insights into why each test was selected. It visually represents the relationship between the selected tests and the specific code changes in the PR. For more information, go to .

#### On the Tests tab, the Test Intelligence call graph is empty and says "No call graph is created when all tests are run"Direct link to heading(on-the-tests-tab-the-test-intelligence-call-graph-is-empty-and-says-no-call-graph-is-created-when-al)

No call graph is generated if Test Intelligence selects to run all tests because the call graph would be huge and not useful \(no test selection logic to demonstrate\).

Additionally, the first run with TI *doesn't* include test selection, because Harness must establish a baseline for comparison in future runs. On subsequent runs, Harness can use the baseline to select relevant tests based on the content of the code changes.

For information about how and when TI selects tests, go to

#### Ruby Test Intelligence can't find rspec helper fileDirect link to heading(ruby-test-intelligence-cant-find-rspec-helper-file)

The following log line indicates that Test Intelligence can't locate an rspec helper file in your code repo:

This usually occurs if the helper file has a name other than `spec_helper.rb`.

To resolve this, add the following line to your rspec helper file:

#### Can I use Test Intelligence for Ruby on Rails?Direct link to heading(can-i-use-test-intelligence-for-ruby-on-rails)

You can. However, Harness doesn't recommend using Test Intelligence with Rails apps using [Spring](https://github.com/rails/spring).

#### Test Intelligence fails with error 'Unable to get changed files list'Direct link to heading(test-intelligence-fails-with-error-unable-to-get-changed-files-list)

This error means that Test Intelligence was not able to retrieve the list of changed files because the depth of the clone is too low and the history of the reference commit is not found. To fix this, increase the depth in the clone codebase section to a higher number and try again.

#### Test Intelligence fails due to Bazel not installed, but the container image has BazelDirect link to heading(test-intelligence-fails-due-to-bazel-not-installed-but-the-container-image-has-bazel)

If your is Bazel, and you use a to provide the Bazel binary to the **Run Tests** step, your build will fail if Bazel isn't already installed in your build infrastructure. This is because the **Run Tests** step calls `bazel query` before pulling the container image.

Bazel is already installed on Harness Cloud runners. For other build infrastructures, you must manually confirm that Bazel is already installed. If Bazel isn't already installed on your build infrastructure, you need to install Bazel in a [**Run** step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) prior to the **Run Tests** step.

#### Python Test Intelligence errorsDirect link to heading(python-test-intelligence-errors)

If you encounter errors with Python TI, make sure that:
- Your project is written in Python 3, and your repo is a pure Python 3 repo.
- You don't use resource file relationships. TI for Python doesn't support resource file relationships.
- You don't use dynamic loading and metaclasses. TI for Python might miss tests or changes in repos that use dynamic loading or metaclasses.
- Your build tool is pytest or unittest.
- The Python 3 binary is present. This means it is preinstalled on the build machine or available in the step's .
- If you use another command to invoke Python 3, such as `python`, you have added an alias, such as `python3 = "python"`.
- If you get code coverage errors, your doesn't need coverage flags \(`--cov` or `coverage`\).

#### Why some of my C\ classes are not being discovered by Test Intelligence?Direct link to heading(why-some-of-my-c-classes-are-not-being-discovered-by-test-intelligence)

Currently, the C\# support still has some limitations where classes that reside in a file that doesn't match their name are not being discovered by the agent. For now, we recommend that all the classes that are part of the application would reside in a file of their own name. This limitation is tracked and expected to be lifted in the future.

#### Does Test Intelligence support dynamic code?Direct link to heading(does-test-intelligence-support-dynamic-code)

Harness doesn't recommend using TI with Ruby projects that use dynamically generated code or Python projects that use dynamic loading or metaclasses.

#### Why did Test Intelligence Skip AnalysisDirect link to heading(why-did-test-intelligence-skip-analysis)

Sometimes, teams may see that tests appear to have been a part of an execution and build, but for some reason, the selected tests are 0, and there is no data on the test having been completed In the logs, customers may notice a blank array of tests selected by Test Intelligence `level=info msg="Running tests selected by Test Intelligence: []"` to be run. There are several reasons why this may happen, and they are often related to how Test Intelligence behaves, .

**Tests were skipped because Code Changes and Test have no overlap**

Test Intelligence may choose to ignore or pass on tests if the code changes that were executed, are irrelevant to the tests. This is because it is choosing to skip tests to save time. For example, changes to a readme file would not invoke Java tests outlined and defined. Likewise, changes to files within the the tests.

**Git Branch execution builds**

Customers choosing to define a build type for the CI Codebase as a Git Branch may also find odd behavior on re-runs on the same branch This is because the tests associated with the branch are tied to a specific Commit ID. If the Commit ID does not change in subsequent steps or executions, Test Intelligence will see that a test result is already associated. This causes Test Intelligence to consider the testing complete, and on subsequent executions, it does not see a need to rerun a completed test. This would be expected behavior for Test Intelligence, as TI would consider a re-run unnecessary if nothing has changed.

Customers are recommended to either change their Build Type to a **Git Pull Request** to ensure the test is run on each PR \(and new Commit ID\), or they can clone the Git Branch to cause a re-execution on the test.

#### Why is the cache intelligence is not saving the cache from the default yarn location?Direct link to heading(why-is-the-cache-intelligence-is-not-saving-the-cache-from-the-default-yarn-location)

This could happen if you have a custom path added in the cache intelligence config. If you want the YARN cache to be picked from the default location, make sure you don’t configure cache intelligence with a custom path

#### Can user import test results from a generic 'mvn clean deploy' Run step into the test Dashboard? Or must use the Unit Test step to display them on that tab?Direct link to heading(can-user-import-test-results-from-a-generic-mvn-clean-deploy-run-step-into-the-test-dashboard-or-mus)

Yes, you can use the Run step to run your maven command and upload the test results. There is a field for this in the run step \(like in the run tests step\). Please check for more information.

The RunTests allow you to not only run your tests, but also to use Test Intelligence to run only unit tests that are relevant to the code changes made, thus cutting down the test cycle time.

#### how can user add the exclusion for jacoco code coverage report?Direct link to heading(how-can-user-add-the-exclusion-for-jacoco-code-coverage-report)

pom.xml allows using environment variable references with syntax like below:

`${env.VARIABLE_NAME}`

You can not directly use harness expression in pom.xml but you can use harness expression to pass the values to environment variables which then in turn can be used in pom.xml.

#### Tests with Test Intelligence enabled are not showing any data results, despite having worked previouslyDirect link to heading(tests-with-test-intelligence-enabled-are-not-showing-any-data-results-despite-having-worked-previous)

When Test Intelligence is first run, a call graph is generated based on the published branch and commit ID. This is associated specifically with the branch and commit ID, even across pipelines, to allow Test Intelligence to be as efficient as possible.

If the same code is used in multiple pipelines, it would leverage the existing callgraph, if one already exists, allowing TI to help developers reduce the number of necessary tests they have to go through.

With this in mind, unless there are changes to , Test Intelligence will end up skipping the tests

This can be observed with the following log

### Script executionDirect link to heading(script-execution)

#### Does Harness CI support script execution?Direct link to heading(does-harness-ci-support-script-execution)

Yes. Go to [Run scripts](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

#### Running a Python shell in a Run step, the expression <\+codebase.gitUser> resolves to "None"Direct link to heading(running-a-python-shell-in-a-run-step-the-expression-lesscodebasegitusergreater-resolves-to-none)

This means the codebase variable wasn't resolved or resolved to `None`. [Codebase expression](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md) values depend on the build trigger type, among other factors.

#### Can I use an image that doesn't have a shell in a Run step?Direct link to heading(can-i-use-an-image-that-doesnt-have-a-shell-in-a-run-step)

The Run step requires the **Command** and **Shell** fields. Some shell must be available on the specified image to be able to run commands.

#### Is a Docker image required to use the Run step on local runner build infrastructure?Direct link to heading(is-a-docker-image-required-to-use-the-run-step-on-local-runner-build-infrastructure)

Yes. Container Registry and Image are always required for Run steps on a local runner build infrastructure. For more information about when Container Registry and Image are required, go to .

#### Is it required for a Run step's image to have Docker and Docker CLI installed?Direct link to heading(is-it-required-for-a-run-steps-image-to-have-docker-and-docker-cli-installed)

If your step needs to execute Docker commands, then the image needs to have Docker and the Docker CLI.

#### When attempting to export an output variable from a Run step using a Python shell, the step fails with "no such file or directory"Direct link to heading(when-attempting-to-export-an-output-variable-from-a-run-step-using-a-python-shell-the-step-fails-wit)

This can happen if you manually exit the Python script by calling `exit(0)`. When you declare an , Harness runs some additional code at the end of your script to export the variable. If you exit the script manually in your Run step's command, then Harness can't run those additional lines of code.

#### Secrets with line breaks and shell-interpreted special charactersDirect link to heading(secrets-with-line-breaks-and-shell-interpreted-special-characters)

For information about handling secrets with new line characters or other shell-interpreted special characters, go to and [Use GCP secrets in scripts](../../../../continuous-integration/new-experience/use-harness-ci/secure-harness-ci/authenticate-gcp-key-in-run-step.md).

#### When does Harness decrypt secrets referenced in Run steps?Direct link to heading(when-does-harness-decrypt-secrets-referenced-in-run-steps)

Harness decrypts all secrets referenced in a Build stage during the Initialize step that automatically runs at the beginning of any stage.

#### Output variable length limitDirect link to heading(output-variable-length-limit)

If an output variable's length is greater than 64KB, steps can fail or truncate the output. If you need to export large amounts of data, consider or [exporting artifacts by email](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/drone-email-plugin.md).

#### Multi-line output variables truncatedDirect link to heading(multi-line-output-variables-truncated)

Output variables don't support multi-line output. Content after the first line is truncated. If you need to export multi-line data, consider or [exporting artifacts by email](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/drone-email-plugin.md).

#### How do I get a file from file store in a Run step?Direct link to heading(how-do-i-get-a-file-from-file-store-in-a-run-step)

You can use a file store reference expression to get a file from file store, such as `<+fileStore.getAsBase64("someFile")>`.

Here's an example in a script:

File store expressions don't work for all secrets, and some secrets require additional handling.
- [Use GCP secrets in scripts](../../../../continuous-integration/new-experience/use-harness-ci/secure-harness-ci/authenticate-gcp-key-in-run-step.md)
#### Can I start containers during pipeline execution? For example, I need to start some containers while executing tests.Direct link to heading(can-i-start-containers-during-pipeline-execution-for-example-i-need-to-start-some-containers-while-e)

You could do this by [running DinD in a Background step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md) so that those services are available when you need to reference them during pipeline execution.

#### Why doesn't Harness use the GCP connector in my Run step to pull the image?Direct link to heading(why-doesnt-harness-use-the-gcp-connector-in-my-run-step-to-pull-the-image)

If your GCP connector inherits credentials from the delegate, Harness uses the node pool's authentication configuration while pulling the image. Harness can't extract the secret and mount it under `imagePullSecrets` in this case.

#### Can I tag code committed from a Harness pipeline?Direct link to heading(can-i-tag-code-committed-from-a-harness-pipeline)

When Harness performs an automated commit in your codebase, you can't tag the code. However, if your pipeline includes commits to your codebase, you can include the tag commands in your script.

### Entry pointDirect link to heading(entry-point)

#### What does the "Failed to get image entrypoint" error indicate in a Kubernetes cluster build?Direct link to heading(what-does-the-failed-to-get-image-entrypoint-error-indicate-in-a-kubernetes-cluster-build)

This error suggests that there is an issue accessing the entrypoint of the Docker image. It can occur in a Kubernetes cluster build infrastructure when running PostgreSQL services in Background steps.

To resolve this error, you might need to mount volumes for the PostgreSQL data in the build infrastructure's setting, and then reference those volumes in the Background step running your PostgreSQL instance. For instructions, go to .

#### Does the Harness Run step overwrite the base image container entry point?Direct link to heading(does-the-harness-run-step-overwrite-the-base-image-container-entry-point)

Yes, this is the expected behavior. The entry point in the base image is overwritten so Harness can run the commands specified in the Run step.

#### Why is the default entry point not running for the container image used in the Run step?Direct link to heading(why-is-the-default-entry-point-not-running-for-the-container-image-used-in-the-run-step)

The default entry point is overwritten by the commands you specified in the Run step's commands.

#### Since the default entry point isn't executed for the container image used in the Run step, how do I start a service started in a container that would usually be started by the default entry point?Direct link to heading(since-the-default-entry-point-isnt-executed-for-the-container-image-used-in-the-run-step-how-do-i-st)

You can run the service in a [Background step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md), which can execute the default entry point.

#### How do I run the default entry point of the image used in the Run step?Direct link to heading(how-do-i-run-the-default-entry-point-of-the-image-used-in-the-run-step)

The commands specified in the Run step's commands override the default entry point. If you want to run those commands in the Run step, you need to include them in the Run step's commands.

### Docker in DockerDirect link to heading(docker-in-docker)

#### Does CI support running Docker-in-Docker images?Direct link to heading(does-ci-support-running-docker-in-docker-images)

Yes. For details, go to [Run Docker-in-Docker in a Build stage](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md).

#### Can I run docker-compose from Docker-in-Docker in a Background step?Direct link to heading(can-i-run-docker-compose-from-docker-in-docker-in-a-background-step)

Yes.

#### Is privileged mode necessary for running DinD in Harness CI?Direct link to heading(is-privileged-mode-necessary-for-running-dind-in-harness-ci)

Yes, Docker-in-Docker \(DinD\) must run in privileged mode to function correctly.

Generally, you can use DinD on platforms that don't support privileged mode, such as platforms that run containers on Windows or fargate nodes that don't support privileged mode.

#### Why is my DinD Background step failing with "Pod not supported on Fargate: invalid SecurityContext fields: Privileged"?Direct link to heading(why-is-my-dind-background-step-failing-with-pod-not-supported-on-fargate-invalid-securitycontext-fie)

This error occurs because AWS Fargate doesn't support the use of privileged containers. Privileged mode is required for DinD.

#### Can't connect to Docker daemonDirect link to heading(cant-connect-to-docker-daemon)

Go to .

#### DinD Background step fails when Docker daemon disconnects or hit quota limit after some timeDirect link to heading(dind-background-step-fails-when-docker-daemon-disconnects-or-hit-quota-limit-after-some-time)

This typically indicates that the DinD Background step doesn't have sufficient resources. Try modifying the .

You can also [add a parallel Run step to monitor and help debug the Background step](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/parallel-step-for-logging.md). For example, in this case it would help to use the Run step to monitor resource consumption by the Background step.

#### My DinD build fails with an Out Of Memory error, but I increased the memory and CPU limit on the Run step that runs my docker build commandDirect link to heading(my-dind-build-fails-with-an-out-of-memory-error-but-i-increased-the-memory-and-cpu-limit-on-the-run)

If you run [Docker-in-Docker in a Background step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md), and your `docker build` commands fail due to OOM errors, you need to increase the memory and CPU limit for the Background step. While the `docker build` command can be in a Run step or a Build and Push step, the build executes on the DinD container, which is the Background step running DinD. Therefore, you need to increase the .

#### My pipeline runs DinD in a Background step, and I need to start another container in a subsequent run step. How can I connect to the application running in the Background step from the Run step?Direct link to heading(my-pipeline-runs-dind-in-a-background-step-and-i-need-to-start-another-container-in-a-subsequent-run)

When you start the container in the Run step, attach the container to host network by passing the flag `--net host`. Then, you can hit the endpoint `localhost:PORT` from the run step to connect to the application running inside the container.

For more information go to .

### Plugins and integrationsDirect link to heading(plugins-and-integrations)

#### Which Drone plugins are supported in Harness CI?Direct link to heading(which-drone-plugins-are-supported-in-harness-ci)

You can build your own plugins or use one of the many preexisting plugins from the Drone Plugins Marketplace. For more information, go to [Explore plugins](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/explore-ci-plugins.md).

#### How do I convert Drone plugin settings to Harness CI?Direct link to heading(how-do-i-convert-drone-plugin-settings-to-harness-ci)

For information about using Drone plugins in Harness CI, including converting Drone YAML to Harness YAML, go to [Use Drone plugins](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/run-a-drone-plugin-in-ci.md).

#### How do I add a custom plugin to my Harness CI pipeline?Direct link to heading(how-do-i-add-a-custom-plugin-to-my-harness-ci-pipeline)

For instructions on writing and using custom plugins, go to [Write custom plugins](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/custom-plugins.md).

#### Can I test my custom plugin before using it in a pipeline?Direct link to heading(can-i-test-my-custom-plugin-before-using-it-in-a-pipeline)

Yes, you can .

#### Why is the PATH variable overwritten in parallel GitHub Actions steps?Direct link to heading(why-is-the-path-variable-overwritten-in-parallel-github-actions-steps)

When steps run in parallel and modify the same variables, the resulting value of that common variable depends on the step that modified it last. This can be different with each build, depending on how fast each parallel step executes. This is true for any parallel steps.

When running multiple instances of the same GitHub Action, you must set `XDG_CACHE_HOME`, as explained in .

If you need a variable's value to remain distinct, either run the steps sequentially \(rather than in parallel\), or find a way to differentiate the variable that each step is modifying, such as by exporting each value as an output variable where you use [looping strategy expressions](../../../../3k-docs/platform/overview/strategy.md) to assign unique identifiers to each variable name.

#### GitHub Action step can't connect to Docker daemonDirect link to heading(github-action-step-cant-connect-to-docker-daemon)

Error messages like `cannot connect to the Docker daemon` indicate that you might have multiple steps attempting to run Docker at the same time. This can occur when running GitHub Actions in stages that have [Docker-in-Docker \(DinD\) Background steps](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md).

**Actions that launch DinD:** You can't use GitHub Actions that launch DinD in the same stage where DinD is already running in a Background step. If possible, run the GitHub Action in a separate stage or try to find a GitHub Action that doesn't use DinD.

**Actions that launch the Docker daemon:** If your Action attempts to launch the Docker daemon, and you have a DinD Background step in the same stage, you must add `PLUGIN_DAEMON_OFF: true` as a [stage variable](../../../../3k-docs/platform/overview/overview.md). For example:

**Harness Cloud:** You don't need DinD Background steps with Harness Cloud build infrastructure, and you can run GitHub Actions in [Action steps](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/ci-github-action-step.md) instead of Plugin steps.

#### GitHub Action step fails with "not a git repository or any of the parent directories"Direct link to heading(github-action-step-fails-with-not-a-git-repository-or-any-of-the-parent-directories)

This error occurs if the GitHub Action you're using requires a codebase to be present, such as the [GraphQL Inspector](https://github.com/marketplace/actions/graphql-inspector) or [DevCycle Feature Flag Code Usages](https://github.com/marketplace/actions/devcycle-feature-flag-code-usages) Actions. The Action step isn't compatible with such Actions at this time.

If the Action allows you to override the `working-directory`, such as with the [CodeCov Action](https://github.com/codecov/codecov-action/blob/e1dd05cde2ed37d100f658b34ea423728ba1812e/action.yml#L107), you can use this setting to specify the correct working directory. If no such setting is available, then the Action is not compatible with Harness CI at this time.

#### Can I integrate my CI builds with the Datadog Pipeline Visibility feature?Direct link to heading(can-i-integrate-my-ci-builds-with-the-datadog-pipeline-visibility-feature)

Harness doesn't have OOTB support for Datadog Pipeline Visibility, but you can use the [Datadog Drone plugin](https://plugins.drone.io/plugins/datadog) in a [Plugin step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/run-a-drone-plugin-in-ci.md).

#### How is the Plugin step's entrypoint retrieved during a build?Direct link to heading(how-is-the-plugin-steps-entrypoint-retrieved-during-a-build)

Harness connects to the container registry endpoint, based on the container registry specified in the step settings, to retrieve the entrypoint.

If you want to avoid this additional call to the container registry, you can configure the entry point directly in the Plugin \(if possible, such as with a custom plugin\).

#### Why is the Plugin step trying to fetch the entrypoint from the public Docker Hub endpoint even though the connector used in the step points to an internal container registry?Direct link to heading(why-is-the-plugin-step-trying-to-fetch-the-entrypoint-from-the-public-docker-hub-endpoint-even-thoug)

This can occur if a Plugin step doesn't have the image's Fully Qualified Name \(FQN\), even if your Docker connector points to an internal private container registry.

Make sure to use the FQN for the image when pulling from an internal private container registry.

#### What tool does a Harness GitHub Action plugin use in the background to run an action?Direct link to heading(what-tool-does-a-harness-github-action-plugin-use-in-the-background-to-run-an-action)

The Github Action Drone plugin uses `nektos/act` in the background to run GitHub Actions.

#### Does the Harness Github Action plugin support exporting output variables?Direct link to heading(does-the-harness-github-action-plugin-support-exporting-output-variables)

Currently the Github action plugin doesn’t support exporting the output variable, however the built-in Github Action step that can be added in Harness Cloud build pipeline supports exporting output variables.

#### Which container image is being by the Harness Github Action plugin to run the github action?Direct link to heading(which-container-image-is-being-by-the-harness-github-action-plugin-to-run-the-github-action)

The current version of nektos/act used in the github action plugin uses the image `node:12-buster-slim` to run the action.

#### Do we need a Docker-in-Docker \(dind\) container running in the background step to be able to run Harness GHA plugin?Direct link to heading(do-we-need-a-docker-in-docker-dind-container-running-in-the-background-step-to-be-able-to-run-harnes)

Docker-in-Docker is not required to be run as a background step because the GHA plugin image is built with the dind base image making it readily available within the GHA plugin.

#### How do we configure the stage variable PLUGINSTRIPPREFIX if we have 2 upload to s3 steps that needs to trim different keywords from the file path?Direct link to heading(how-do-we-configure-the-stage-variable-pluginstripprefix-if-we-have-2-upload-to-s3-steps-that-needs)

Since this stage variable accessible to all the steps, currently it is not supported to trim the different keywords from the file path if both the Upload to s3 steps are part of the same CI stage.

#### How can we upload all the files including the directory when using the upload artifacts to jfrog antifactory step?Direct link to heading(how-can-we-upload-all-the-files-including-the-directory-when-using-the-upload-artifacts-to-jfrog-ant)

You could append the directory name in the target path which should create a folder with the same name in the artifactory and the files will be uploaded inside this directory

### Workspaces, shared volumes, and shared pathsDirect link to heading(workspaces-shared-volumes-and-shared-paths)

#### What is a workspace in a CI pipeline?Direct link to heading(what-is-a-workspace-in-a-ci-pipeline)

Workspace is a temporary volume that is created when a pipeline runs. It serves as the current working directory for all the steps within a stage. You can use **Shared Paths** to share additional volumes to the workspace. For more information about the workspace and shared paths go to [CI pipeline creation overview - Shared Paths](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).

#### Does the workspace persist after a stage ends?Direct link to heading(does-the-workspace-persist-after-a-stage-ends)

No, the workspace is destroyed when the stage ends. If you need to shared data across stages, use .

#### How do I share data and volumes between steps in a CI stage?Direct link to heading(how-do-i-share-data-and-volumes-between-steps-in-a-ci-stage)

The workspace is the current working directory for all steps in a stage. Any data stored to the workspace is available to other steps in the stage. If you need to share additional volumes, decare them as **Shared Paths**. For more information, go to [CI pipeline creation overview - Shared Paths](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) and [Share data across steps and stages](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md).

#### How do I share files between CD/Custom stages and CI stages?Direct link to heading(how-do-i-share-files-between-cdcustom-stages-and-ci-stages)

You can use caching to [share data across stages](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md); save the cache at the end of one stage, and restore the cache at the beginning of the next stage. You can also use a Git clone step to clone a repo where you have stored the files you want to share. Git clones steps are available in CI and Custom stages.

#### What volume is created when I add a shared path?Direct link to heading(what-volume-is-created-when-i-add-a-shared-path)

When you add a [shared path](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md), Harness creates an empty directory type volume and mounts it on each step container.

#### Does a shared path determine where a file is downloaded?Direct link to heading(does-a-shared-path-determine-where-a-file-is-downloaded)

No, declaring a shared path doesn't dictate where a download happens. Your stage must include steps or commands that load files to volumes declared in your shared paths, otherwise the volumes remain empty. For example, depending on your pipeline configuration, cache steps might automatically interact with a shared path volume, or you might have a Git Clone step that clones a repo to a shared path volume.

#### Why are changes made to a container image filesystem in a CI step is not available in the subsequent step that uses the same container image?Direct link to heading(why-are-changes-made-to-a-container-image-filesystem-in-a-ci-step-is-not-available-in-the-subsequent)

Changes to a container image are isolated to the current step. While a subsequent step might use the same base container image, it is not the literal same container as the previous step. To permanently modify workspace data, you need to interact with the `/harness` directory \(which is the base workspace directory for all steps in the stage\), use shared paths, or use caching to [share data between steps and stages](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md).

### CachingDirect link to heading(caching)

#### What does caching do in Harness CI?Direct link to heading(what-does-caching-do-in-harness-ci)

[Caching](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md) improves build times and lets you share data across stages.

#### What caching options does Harness CI offer?Direct link to heading(what-caching-options-does-harness-ci-offer)

Harness CI offers a variety of [caching](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md) options, including S3, GCS, and Harness-managed Cache Intelligence.

#### How can I download files from an S3 bucket in Harness CI?Direct link to heading(how-can-i-download-files-from-an-s3-bucket-in-harness-ci)

There are two options to download files from an S3 bucket in Harness:
- Use the [Save and Restore Cache from S3 steps](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md). This step is specifically designed for downloading files from S3 and simplifies the process.
- Use a custom shell script in a [Run step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

#### Can I use GCS for caching with Harness CI?Direct link to heading(can-i-use-gcs-for-caching-with-harness-ci)

Yes. Go to [Save and Restore Cache from GCS](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md).

#### Does Harness CI support multilayer caching?Direct link to heading(does-harness-ci-support-multilayer-caching)

Yes. Go to [Multilayer caching](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/multilayer-caching.md).

#### How can I use an artifact in a different stage from where it was created?Direct link to heading(how-can-i-use-an-artifact-in-a-different-stage-from-where-it-was-created)

Use caching to .

#### What does the Fail if Key Doesn't Exist setting do?Direct link to heading(what-does-the-fail-if-key-doesnt-exist-setting-do)

The Fail if Key Doesn't Exist setting causes the or step to fail if the defined cache key isn't found.

#### Does Harness override the cache when using the Save Cache to S3 step?Direct link to heading(does-harness-override-the-cache-when-using-the-save-cache-to-s3-step)

By default, the Save Cache to S3 step doesn't override the cache. You can use the setting if you want to override the cache if a cache with a matching key already exists.

#### How can I check if the cache was restored?Direct link to heading(how-can-i-check-if-the-cache-was-restored)

You can use conditional executions and failure strategies to [check if a cache was downloaded and, if it wasn't, install the dependencies that would be provided by the cache](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/run-if-no-cache.md).

#### How do I handle a corrupted file when using the Restore Cache from S3 step?Direct link to heading(how-do-i-handle-a-corrupted-file-when-using-the-restore-cache-from-s3-step)

If a file becomes corrupted in the bucket during the restoration process, the best practice is to remove the corrupted file from the bucket.

To ensure robustness in your pipeline, consider adding a Failure Strategy to the restore step to mitigate pipeline failures. For example, you can [check if a cache was downloaded and, if it wasn't, install the dependencies that would be provided by the cache](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/run-if-no-cache.md).

#### The Restore Cache from S3 step logs reference multiple S3 cache keys from different pipelines and pull a huge amount of cached data. Why is this happening?Direct link to heading(the-restore-cache-from-s3-step-logs-reference-multiple-s3-cache-keys-from-different-pipelines-and-pu)

This can happen when you create pipelines by cloning existing pipelines. For more information and resolution instructions, go to

#### Can I cache files at the root of an S3 bucket?Direct link to heading(can-i-cache-files-at-the-root-of-an-s3-bucket)

If there are too many nested directories in your cached files, you can use a **Run** step to [flatten nested directories](https://www.baeldung.com/linux/flattening-nested-directory) to cache before running the Save Cache or Upload Artifact step. users can have a run step to flatten the directory before uploading.

#### How can I share cache between different OS types \(Linux/macOS\)?Direct link to heading(how-can-i-share-cache-between-different-os-types-linuxmacos)

Cache sharing between Linux and macOS might not work because the home/workspace directories differ between operating systems. On macOS, `/harness` is a protected directory, and the workspace is at `/tmp/harness`, which is a symlink to `/private/tmp/harness`.

To ensure compatibility, use a relative path like `./FOLDER` instead of an absolute path such as `/harness/FOLDER`. This resolves the issue and allows cache sharing between Linux and macOS.

### Cache IntelligenceDirect link to heading(cache-intelligence)

#### How do I enable Cache Intelligence?Direct link to heading(how-do-i-enable-cache-intelligence)

Go to [Cache Intelligence](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

#### What is the Cache Intelligence cache storage limit?Direct link to heading(what-is-the-cache-intelligence-cache-storage-limit)

When using Harness Cloud, cache storage limits apply based on your CI plan. For more details on storage limits, visit the .

#### What is the cache retention window for Cache Intelligence? Can the cache expire?Direct link to heading(what-is-the-cache-retention-window-for-cache-intelligence-can-the-cache-expire)

 is retained for 15 days. This limit resets whenever the cache is updated.

#### Can different pipelines within the same account access and use the same cache storage for Cache Intelligence?Direct link to heading(can-different-pipelines-within-the-same-account-access-and-use-the-same-cache-storage-for-cache-inte)

All pipelines in the account use the same , and each build tool has a unique cache key that is used to restore the appropriate cache data at runtime.

#### What is the cache storage location for Cache Intelligence?Direct link to heading(what-is-the-cache-storage-location-for-cache-intelligence)

By default, Cache Intelligence stores data to be cached in the `/harness` directory. You can .

#### How does Harness generate cache keys for caching build artifacts?Direct link to heading(how-does-harness-generate-cache-keys-for-caching-build-artifacts)

Harness generates a cache key from a hash of the build lock file \(such as `pom.xml`, `build.gradle`, or `package.json`\) that Harness detects. If Harness detects multiple tools or multiple lock files, Harness combines the hashes to create the cache key. You can also .

#### Is there any API available for Cache Intelligence?Direct link to heading(is-there-any-api-available-for-cache-intelligence)

Yes. Go to .

#### Does the execution save the cache in Harness side when the cache intelligence option is configured in the build running in self hosted infra?Direct link to heading(does-the-execution-save-the-cache-in-harness-side-when-the-cache-intelligence-option-is-configured-i)

No, You need to configure the S3 compatible object store in your infra to be used as the cache storage. More details about the same can be referred in the

#### How can user prevent conflicts with Save Cache steps in parallel stages?Direct link to heading(how-can-user-prevent-conflicts-with-save-cache-steps-in-parallel-stages)

Skip the **Save Cache** step in all parallel stages except one. Use conditional execution in the **Save Cache** step to ensure it runs only in one instance of the parallel stages.

#### What conditional execution user add to the Save Cache step to handle parallel stages?Direct link to heading(what-conditional-execution-user-add-to-the-save-cache-step-to-handle-parallel-stages)

This ensures the **Save Cache** step runs only if it's the first instance \(iteration 0\) of the parallel stages and if the current stage execution is successful.

#### How does caching work when cloning pipelines with Save/Restore Cache steps?Direct link to heading(how-does-caching-work-when-cloning-pipelines-with-saverestore-cache-steps)

When the user clones a pipeline with caching steps, the cache keys generated by the cloned pipeline use the original pipeline's cache key as a prefix. For instance, if the original cache key is `some-cache-key`, the cloned pipeline might use `some-cache-key2`. This prevents accidental interference between cache keys of the original and cloned pipelines.

#### How can user ensure correct cache handling when cloning pipelines with Save Cache to GCS?Direct link to heading(how-can-user-ensure-correct-cache-handling-when-cloning-pipelines-with-save-cache-to-gcs)

Enable separators \(/\) for GCS cache keys by setting `PLUGIN_ENABLE_SEPARATOR: true` in your pipeline's stage variables.

#### Why didn’t my cache restore in a subsequent pipeline run?Direct link to heading(why-didnt-my-cache-restore-in-a-subsequent-pipeline-run)

Cache restore depends on a hash key, and a mismatch in the hash key across runs will cause the cache to miss. Here’s what can cause differences in hash key calculation for cache intelligence:
- **Build File Changes**: Any modification to files like pom.xml \(for Maven\) will change the hash.
- **Multiple Matching Files**: If multiple pom.xml files are found, the one with the shortest path is selected.
- **File Access Issues**: Permissions or file-read errors can disrupt hash calculation.
- **Project Structure Changes**: Moving or renaming the build config file, or checking out the repo to a different location, can result in a new hash.
- **Different Commits**: Even small code changes across builds can impact the hash key.

As a result, a cache may not be restored if the system determines it is outdated or invalid for the current build context.

#### Why am I seeing 404 errors for certain cache blobs?Direct link to heading(why-am-i-seeing-404-errors-for-certain-cache-blobs)

A 404 response for cache blobs usually means the requested blob was not found in the cache store — often because it hasn’t been generated yet.

This does not necessarily indicate a problem with the cache store or your setup.

### Background steps and service dependenciesDirect link to heading(background-steps-and-service-dependencies)

#### What is the purpose of Background steps in a CI stage?Direct link to heading(what-is-the-purpose-of-background-steps-in-a-ci-stage)

[Background steps](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) are used to [manage dependent services](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/dependency-mgmt-strategies.md) that need to run for the entire lifetime of a Build stage.

#### How do I configure the Background step settings?Direct link to heading(how-do-i-configure-the-background-step-settings)

For instructions on configuring Background steps, go to [Background step settings](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md).

#### Can Background steps run multiple services simultaneously?Direct link to heading(can-background-steps-run-multiple-services-simultaneously)

Yes, you can use multiple background steps to run multiple background services, creating a local, multi-service application.

#### Do Background steps have limitations?Direct link to heading(do-background-steps-have-limitations)

Yes. Background steps have these limitations:
- Background steps don't support failure strategies or output variables.
- Steps running in containers can communicate with Background steps running on [Harness Cloud build infrastructure](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) by their Background step ID. For example, if a Background step has ID `myloginservice`, later steps running in Docker can communicate with the Background step via `myloginservice:<port_number>`.
- If your build stage uses Harness Cloud build infrastructure and you are running a Docker image for your Background step, followed by steps that do not use Docker \(steps that run directly on the host\), you must specify in your Background step. Later steps that run on the host can communicate with the Background step via `localhost:<port_number>`.

#### How can a step call a service started by a Background step?Direct link to heading(how-can-a-step-call-a-service-started-by-a-background-step)

For information about calling services started by Background steps, go to **Name and ID** and **Port Bindings** in [Background step settings](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md).

#### I can't connect to the hostname using the step ID from my Background step, and I get an "Unknown server host" errorDirect link to heading(i-cant-connect-to-the-hostname-using-the-step-id-from-my-background-step-and-i-get-an-unknown-server)

Not all build infrastructures use the step ID when referencing services running in Background steps. For more information, go to and .

#### How is the Background step's entrypoint retrieved during a build?Direct link to heading(how-is-the-background-steps-entrypoint-retrieved-during-a-build)

If you want to avoid this additional call to the container registry, you can configure the entry point directly in the Background step.

#### Why is Background step always marked as successful even if there are failures executing the entry point?Direct link to heading(why-is-background-step-always-marked-as-successful-even-if-there-are-failures-executing-the-entry-po)

This is the expected behavior. Once a Background step initializes, Harness proceeds to the next step in the stage and marks the Background step successful. If your services in Background steps aren't starting, or your subsequent steps are running too soon, [add a Run step after the Background step as a health check](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md).

#### How can I make sure my background service is healthy before running the rest of my pipeline? How can I test that my background service is running?Direct link to heading(how-can-i-make-sure-my-background-service-is-healthy-before-running-the-rest-of-my-pipeline-how-can)

[Add a Run step after the Background step as a health check.](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md)

#### What are the prerequisites for running Background steps?Direct link to heading(what-are-the-prerequisites-for-running-background-steps)

The build infrastructure or environment must have the necessary binaries to run your service. Depending on the build infrastructure, Background steps can use existing binaries in the environment \(such as those that are preinstalled on Harness Cloud runners\) or pull an image, such as a Docker image, containing the required binaries. For more information, go to .

#### Can Background steps use an external image for PostgreSQL services?Direct link to heading(can-background-steps-use-an-external-image-for-postgresql-services)

Yes. Depending on the build infrastructure, Background steps can either use existing binaries in the build environment or pull an image containing the required PostgreSQL binaries. For more information, go to .

#### How do I add volumes for PostgreSQL data in the build workspace?Direct link to heading(how-do-i-add-volumes-for-postgresql-data-in-the-build-workspace)

With a Kubernetes cluster build infrastructure, use the setting to add one empty directory volume for each PostgreSQL service you plan to run. For moe information, go to .

#### Can I run a LocalStack service in a Background step?Direct link to heading(can-i-run-a-localstack-service-in-a-background-step)

Yes. Go to [Tutorial: Run LocalStack as a Background step](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/ci-localstack-background-step.md).

#### Can I configure service dependencies in Gradle builds?Direct link to heading(can-i-configure-service-dependencies-in-gradle-builds)

Yes. For details, go to the Knowledge Base article on [Gradle build and daemon issues](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/gradle-daemon.md).

#### What happens if I don't provide the Fully Qualified Name \(FQN\) for an image in a private repo?Direct link to heading(what-happens-if-i-dont-provide-the-fully-qualified-name-fqn-for-an-image-in-a-private-repo)

FQN is required for images in private repos.

### Conditional executions, looping, parallelism, and failure strategiesDirect link to heading(conditional-executions-looping-parallelism-and-failure-strategies)

#### Run a step only run if a certain file, like a .toml configuration file, changes in my repoDirect link to heading(run-a-step-only-run-if-a-certain-file-like-a-toml-configuration-file-changes-in-my-repo)

To run a step only when a certain file changes, you can [define conditional executions](../../../../3k-docs/platform/overview/strategy/conditional-execution.md) based on a JEXL condition that evaluates to true for the specific file. For example, you might use a to get details from a Git event payload, such as a PR event that triggers a build.

Alternately, you could isolate the step in a stage by itself, configure a Git webhook trigger with a Changed File trigger condition that listens for changes to the target file, and then configure the trigger to run selective stage execution and run all stages that you want to run when that file changes, including the stage with your isolated step.

#### Can I use stage variables in my CI stage Parallelism Strategy?Direct link to heading(can-i-use-stage-variables-in-my-ci-stage-parallelism-strategy)

When using variables in your Parallelism Strategy, these variables must be resolved before the stage begins execution. Therefore, you can only use pipeline variables or stage variables from previously executed stages.

#### Can I assert an environment variable within a JEXL conditions?Direct link to heading(can-i-assert-an-environment-variable-within-a-jexl-conditions)

While we support output variables that can point to an environment variable, we do not support the direct referencing of environment variables in JEXL conditions, even when using the feature flag `CI_OUTPUT_VARIABLES_AS_ENV` \(which automatically makes environment variables available for other steps in the same build stage\).

The conditions in JEXL only allow the use of variable expressions that can be resolved before the stage is executed. Since environment variables are resolved during runtime, it is not possible to utilize variable expressions that cannot be resolved until the stage is run.

#### What does a failure strategy consist of?Direct link to heading(what-does-a-failure-strategy-consist-of)

[Failure strategies](../../../../3k-docs/platform/overview/strategy/on-failure.md) include error conditions that trigger the failure and actions to take when the specified failure occurs.

#### Can I make a step, stage, or pipeline fail based on the percentage of test cases that fail or succeed?Direct link to heading(can-i-make-a-step-stage-or-pipeline-fail-based-on-the-percentage-of-test-cases-that-fail-or-succeed)

Currently, Harness can't fail a step/stage/pipeline based on a percentage of test results. To achieve this, you would need to manually parse the test results \(which are created after the test step execution\) and export some variables containing the percentages you want to track. You could then have a step throw an error code based on the variable values to trigger a [failure strategy](../../../../3k-docs/platform/overview/strategy/on-failure.md), or you could manually review the outputs and manually [mark the stage as failed](../../../../3k-docs/platform/overview/strategy/on-failure.md).

Due to potential subjectivity of test results, it would probably be better to handle this case with an [Approval stage or step](../../../../3k-docs/platform/approvals/approvals-tutorial.md) where the approver [reviews the test results](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md).

#### Can I abort a pipeline if the referenced branch is deleted?Direct link to heading(can-i-abort-a-pipeline-if-the-referenced-branch-is-deleted)

This is not natively supported; however you could create a Git webhook trigger that listens for a specific delete event with auto-abort previous execution. This trigger would only go off on the specified delete event and, therefore, it would only cancel the ongoing executions if the delete event occurred.

#### Is there a way to abort a running pipeline from a step in that pipeline?Direct link to heading(is-there-a-way-to-abort-a-running-pipeline-from-a-step-in-that-pipeline)

You can use the [putHandleInterrupt API](https://apidocs.harness.io/tag/Pipeline-Execute/#operation/putHandleInterrupt) to abort a running pipeline from a step in the pipeline.

#### Can I add notifications, such as failure notifications, to stage templates?Direct link to heading(can-i-add-notifications-such-as-failure-notifications-to-stage-templates)

While notifications are a pipeline-level setting that is not explicitly available at the stage level, you can use Plugin steps to add notifications in your stage templates. Configure the Plugin step to use a [use a Drone plugin](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/run-a-drone-plugin-in-ci.md) or a [custom plugin](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/custom-plugins.md) to send an [email notification](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/drone-email-plugin.md), [Slack notification](https://plugins.drone.io/plugins/slack), or otherwise.

#### Can I use a GitHub PR label as a condition for a trigger or conditional execution?Direct link to heading(can-i-use-a-github-pr-label-as-a-condition-for-a-trigger-or-conditional-execution)

Yes. You can use the following expression in a JEXL condition or trigger configuration.

Replace `LABEL_KEY` with your label's actual key.

### Why does Initialize fail with a security context conflict even though privileged and allowPrivilegeEscalation are set consistently in the infrastructure?Direct link to heading(why-does-initialize-fail-with-a-security-context-conflict-even-though-privileged-and-allowprivilegee)

If your stage infrastructure has `privileged: false` and `allowPrivilegeEscalation: false`, that is a valid, consistent configuration. You can still see the security context error if the feature flag `CI_USE_BUILDX_ON_K8` is enabled on your account, or if Docker Layer Caching \(DLC\) is enabled on the Build and Push step.

In either case, Buildx is used as the build engine. Buildx requires privileged mode, so Harness automatically sets `privileged: true` on the Build and Push step at runtime. This does not appear in your pipeline YAML or the step settings UI. The step-level `privileged: true` then conflicts with `allowPrivilegeEscalation: false` from your infrastructure settings or from at the account, organization, or project level, and Harness fails the pipeline during Initialize.

The conflict is introduced by the step, not your infrastructure.

If you set a security context field in the stage infrastructure, Harness uses that value. If you do not, Harness uses the CI default setting. A project-level value overrides an organization-level value, and an organization-level value overrides an account-level value.

To resolve the conflict:
- **Keep Buildx:** Remove `allowPrivilegeEscalation: false` from your stage infrastructure settings or from default settings at the account, organization, or project level. Alternatively, set `allowPrivilegeEscalation: true` explicitly in your stage infrastructure security context to override the inherited defaults, if your organization's security policies allow it.
- **Revert to Kaniko:** Disable Docker Layer Caching on the step, and contact [Harness Support](mailto:support@harness.io) to disable `CI_USE_BUILDX_ON_K8` if the flag is enabled. Kaniko does not require privileged mode.

Go to [How to Build and push with non-root users](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md) to review Buildx privilege requirements.

#### Why does the parallel execution of build and push steps fail when using Buildx on Kubernetes?Direct link to heading(why-does-the-parallel-execution-of-build-and-push-steps-fail-when-using-buildx-on-kubernetes)

When using Buildx on Kubernetes, either enabled by feature flags or in the build and push steps when the Docker Layer Caching option is checked, running multiple build-and-push steps in parallel may result in failures due to race conditions. This issue arises from how Docker-in-Docker works within Kubernetes pods.

The failure occurs when either of the following feature flags are enabled:
- `CI_USE_BUILDX_ON_K8` – Enables the use of Buildx instead of Kaniko for build-and-push steps.
- `CI_ENABLE_DLC_SELF_HOSTED` – Enables DLC \(Docker Layer Caching\), which also forces the use of Buildx instead of Kaniko.

When these flags are active, and parallel build-and-push steps are attempted, they often fail due to Kubernetes’ shared network space. Since all containers in the same Kubernetes pod share the same network, running multiple Docker daemons simultaneously \(via Docker-in-Docker\) leads to network race conditions, preventing multiple Docker builds from completing in parallel.

Common failure causes:
- **Privileged mode settings**: Buildx requires privileged access, which is not always enabled in self-hosted infrastructures.
- **Race conditions**: Multiple Docker daemons may attempt to modify network rules \(e.g., iptables\) at the same time, causing conflicts.

There is an open issue with Drone regarding parallel builds:
[Drone Issue: Docker Parallel Build Failing](https://drone.discourse.group/t/docker-parallel-build-failing-anyone/8439)

To avoid this, run build-and-push steps sequentially in Kubernetes pipelines instead of in parallel. Additionally, there is an open PR to address iptables settings in the Drone Docker plugin, which could help mitigate these issues in the future:
[Drone Docker Plugin PR](https://github.com/drone-plugins/drone-docker/pull/309)

### Logs and execution historyDirect link to heading(logs-and-execution-history)

#### How do I access build logs?Direct link to heading(how-do-i-access-build-logs)

For information about viewing build and build logs, go to:
- [View builds](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md)
#### Does Harness limit log line length?Direct link to heading(does-harness-limit-log-line-length)

Yes, there is a single-line limit of 25KB. If an individual line exceeds this limit, it is truncated and ends with `(log line truncated)`. If you need to extract long log lines, you can .

#### Truncated execution logsDirect link to heading(truncated-execution-logs)

Each CI step supports a maximum log size of 5MB. Harness truncates logs larger than 5MB. If necessary, you can .

Furthermore, there is a single-line limit of 25KB. If an individual line exceeds this limit, it is truncated and ends with `(log line truncated)`.

Note that the CI log limit is different from the [Harness CD log limit](../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-logs-and-limitations.md).

**Export full logs**

If your log files are larger than 5MB, you can export execution logs to an external cache and examine the full logs there.
1. Add a step to your pipeline that records each step's complete logs into one or more files.
2. If you have a lot of log files or your logs are large, add a step to compress the log files into an archive.
3. Use an to upload the log files to cloud storage.
4. Repeat the above process for each stage in your pipeline for which you want to export the full logs.
5. Examine the log files in your cloud storage. If you used the **S3 Upload and Publish** or **Artifact Metadata Publisher** plugins, you can find direct links to your uploaded files on the **Artifacts** tab on the [Build detail page](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md).

**LOG FORWARDING**

You can also use a service, such as [env0](https://docs.env0.com/docs/logs-forwarding), to forward logs to platforms suited for ingesting large logs.

#### Step logs disappearDirect link to heading(step-logs-disappear)

If step logs disappear from pipelines that are using a Kubernetes cluster build infrastructure, you must either allow outbound communication with `storage.googleapis.com` or contact [Harness Support](mailto:support@harness.io) to enable the `CI_INDIRECT_LOG_UPLOAD` feature flag.

You must restart your delegate after you enable the `CI_INDIRECT_LOG_UPLOAD` feature flag.

For more information about configuring connectivity, go to:
- [Allowlist Harness Domains and IPs](../../../../3k-docs/platform/references/allowlist-harness-domains-and-ips.md)

#### Step logs don't load in real timeDirect link to heading(step-logs-dont-load-in-real-time)

Go to [CI step logs don't load in real time](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/ci-step-logs-real-time-load.md).

#### Step succeeds even when explicitly executing exit 1 in a Bash script that runs in script's backgroundDirect link to heading(step-succeeds-even-when-explicitly-executing-exit-1-in-a-bash-script-that-runs-in-scripts-background)

Harness determines the execution status for a step based on the exit status received from the primary script execution.

When you call a function in the background of a script, it doesn't directly impact the exit status of the main script. Therefore, if you manually call `exit 1` within a background function, it won't cause the step to fail if the primary script succeeds.

This behavior is consistent with how scripts operate both inside and outside of Harness.

#### Build step fails due to ResourceExhaustedDirect link to heading(build-step-fails-due-to-resourceexhausted)

Build and Push steps can return a `ResourceExhausted` error, such as:

This can be related to log streaming during the Build and Push step or a Run step executing a build script. It indicates that the logs are too large for the log streaming service to handle.

If your build uses tee commands to print logs to the console, consider removing these commands or output these logs to a file that you can then [upload as an artifact](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md) or [send by email](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/drone-email-plugin.md).

If your builds time out with this error during stage initialization, and you're using a Kubernetes cluster build infrastructure, you can contact [Harness Support](mailto:support@harness.io) to enable a beta feature that shortens long environment variables, such as commit messages and PR titles.

#### Can I get logs for a service running on Harness Cloud when a specific Run step is executing?Direct link to heading(can-i-get-logs-for-a-service-running-on-harness-cloud-when-a-specific-run-step-is-executing)

Yes. To do this, you can add a step that runs in parallel to the Run step, and have that parallel step get the service's logs while the build runs. For an example, go to [Use a parallel step to monitor failures](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/parallel-step-for-logging.md).

#### How to get the build ID of a pipeline execution?Direct link to heading(how-to-get-the-build-id-of-a-pipeline-execution)

You can use the expression `<+execution.steps.stepId.build.buildNumber>` in a Run step to echo the build ID for that execution.

#### Builds older than 30 days aren't on the Project Overview page.Direct link to heading(builds-older-than-30-days-arent-on-the-project-overview-page)

The default timescale setting for the overview page is 30 days. You can change this setting.

#### A previous execution is missing from my Builds dashboard.Direct link to heading(a-previous-execution-is-missing-from-my-builds-dashboard)

First, check the timescale setting on the dashboard. The default is 30 days, which hides builds older than 30 days.

Then, make sure you are in the correct project and that you have permission to view that particular pipeline.

Finally, if your build is older than six months, it is outside the data retention window. For more information, go to [data retention](../../../../3k-docs/platform/references/data-retention.md).

#### Can I compare pipeline changes between builds?Direct link to heading(can-i-compare-pipeline-changes-between-builds)

Yes. Go to [view and compare pipeline executions](../../../../3k-docs/platform/overview/overview-2.md).

#### How do I create a dashboard to identify builds that end with a timeout in a specific task?Direct link to heading(how-do-i-create-a-dashboard-to-identify-builds-that-end-with-a-timeout-in-a-specific-task)

You can create a custom dimension for this, such as:

### Debug modeDirect link to heading(debug-mode)

#### Why does the debug mode SSH session close after some time?Direct link to heading(why-does-the-debug-mode-ssh-session-close-after-some-time)

Sessions automatically terminate after one hour or at the step timeout limit, whichever occurs first.

#### Why can't I launch a remote debug session? Can I debug a pipeline that doesn't have an obvious failure?Direct link to heading(why-cant-i-launch-a-remote-debug-session-can-i-debug-a-pipeline-that-doesnt-have-an-obvious-failure)

There are several , namely that the pipeline must have a failed step in order to generate the debug session details. If your build doesn't have any failed steps, you won't be able to access a remote debug session. However, you can force a build to fail if you need to troubleshoot pipelines that appear to build successfully but still need remote troubleshooting. To do this, add a Run step with the command exit 1. This forces the build to fail so you can re-run it in debug mode.

#### Re-run in debug mode isn't available for a new pipelineDirect link to heading(re-run-in-debug-mode-isnt-available-for-a-new-pipeline)

Debug mode is not available for a pipeline's first build. Run the pipeline again and, if it meets the , you should be able to trigger re-run in debug mode.

### AI for CIDirect link to heading(ai-for-ci)

For information about using AI to troubleshoot your Harness CI builds, go to [Troubleshoot builds with AI](../../../../continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/ai.md).

### CI with CDDirect link to heading(ci-with-cd)

#### Why did the CI stage still go through despite setting a freeze window?Direct link to heading(why-did-the-ci-stage-still-go-through-despite-setting-a-freeze-window)

#### Can I use the expression <\+codebase.commitSha> in a CD stage to get the commit ID?Direct link to heading(can-i-use-the-expression-lesscodebasecommitshagreater-in-a-cd-stage-to-get-the-commit-id)

Yes, you can use `<+codebase.commitSha>` to get the commit ID if the CD stage is after the Build \(CI\) stage in your pipeline.

This expression doesn't work if there is no CI stage in your pipeline, or if the CD stage runs before the CI stage.

Additionally, including a clone step in your CD stage won't populate the `<+codebase.commitSha>` expression. This expression is dependent on the CI stage's built-in clone codebase step.

#### Can I reference a secret type output variable exported from a CD or custom stage in CI stage?Direct link to heading(can-i-reference-a-secret-type-output-variable-exported-from-a-cd-or-custom-stage-in-ci-stage)

No. Currently CI stages don't support secret type output variables from CD or custom stages.

#### Can I trigger a Build stage with an artifact trigger?Direct link to heading(can-i-trigger-a-build-stage-with-an-artifact-trigger)

While it is possible to [trigger deployments with artifact triggers](../../../../3k-docs/platform/triggers/trigger-on-a-new-artifact.md), there are currently no CI-specific triggers for artifacts.

#### Can I use Queue steps in Build stages?Direct link to heading(can-i-use-queue-steps-in-build-stages)

No. Queue steps are only available for Custom stages.

### Performance and build timeDirect link to heading(performance-and-build-time)

#### What are the best practices to improve build time?Direct link to heading(what-are-the-best-practices-to-improve-build-time)

There are many for making your pipelines faster and more efficient.

#### How do I reduce the time spent downloading dependencies for CI builds?Direct link to heading(how-do-i-reduce-the-time-spent-downloading-dependencies-for-ci-builds)

You can create pre-built Docker images that have all required dependencies, and then periodically update these images with the latest dependencies. This approach minimizes dependency download time during the build process by packaging your dependencies into one image. Harness offers [pre-build public images](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/public-docker-images.md) that contain common and useful tools for CI pipelines.

#### What are the benefits of excluding unnecessary files and packages from Docker images?Direct link to heading(what-are-the-benefits-of-excluding-unnecessary-files-and-packages-from-docker-images)

Excluding unnecessary files and packages reduces build times and creates in smaller, more efficient, and more portable Docker images.

#### How can Harness input sets help automate a CI pipeline?Direct link to heading(how-can-harness-input-sets-help-automate-a-ci-pipeline)

[Input sets](../../../../3k-docs/platform/overview/input-sets.md) are collections of runtime inputs for a pipeline executions. With input sets, you can use the same pipeline for multiple scenarios. You can define each scenario in an input set or overlay, and then select the appropriate scenario when you execute the pipeline.

#### Harness Platform rate limitsDirect link to heading(harness-platform-rate-limits)

For stability, Harness applies limits to prevent excessive API usage. Harness reserves the right to change these limits at any time. For more information, go to [Platform rate limits](../../../../3k-docs/platform/rate-limits.md).

#### Running concurrent builds shows "queued license limit reached"Direct link to heading(running-concurrent-builds-shows-queued-license-limit-reached)

Queued license limit reached means that your account has reached the maximum build concurrency limit. The concurrency limit is the number of builds that can run at the same time. Any builds triggered after hitting the concurrency limit either fail or are queued.

If you frequently run many concurrent builds, consider enabling for Harness CI, which queues additional builds rather than failing them.

#### Can I use Harness Queue Intelligence with Kubernetes cluster build infra?Direct link to heading(can-i-use-harness-queue-intelligence-with-kubernetes-cluster-build-infra)

Queue intelligence is currently supported for Harness Cloud only.

#### What is the timeout limit for a CI pipeline?Direct link to heading(what-is-the-timeout-limit-for-a-ci-pipeline)

By default, a stage can run for a maximum of 24 hours on a Kubernetes cluster build infrastructure and a maximum of 30 minutes on Harness Cloud build infrastructure.

For pipelines, the default timeout limit is, generally, the product of the stage limit multiplied by the number of stages. For example, a pipeline with three stages that use a Kubernetes cluster build infrastructure could run for a maximum of 72 hours. However, you can also set an overall pipeline timeout limit in each pipeline's **Advanced Options**.

For steps, you can set a custom timeout limit in each step's **Optional Configuration** settings. In stages that use a Kubernetes cluster build infrastructure, the default timeout for steps is 10 hours. However, this is constrained by the stage timeout limit of 24 hours. For example, if a stage has three steps, the total run time for the three steps can't exceed 24 hours or the stage fails due to the stage timeout limit.

#### Can I add an Approval step to a CI stage?Direct link to heading(can-i-add-an-approval-step-to-a-ci-stage)

Currently, Approval steps aren't compatible with CI stages.

### General issues with connectors, secrets, delegates, and other Platform componentsDirect link to heading(general-issues-with-connectors-secrets-delegates-and-other-platform-components)

For troubleshooting and FAQs for Platform components that aren't specific to CI, such as RBAC, secrets, secrets managers, connectors, delegates, and otherwise, go to the [Harness Platform Knowledge Base](../../../../kb/platform.md) or [Troubleshooting Harness](../../../../troubleshooting/troubleshooting-nextgen.md).

#### Can I use Harness CI for mobile app development?Direct link to heading(can-i-use-harness-ci-for-mobile-app-development)

Yes. [Harness CI offers many options for mobile app development.](../../../../continuous-integration/new-experience/troubleshooting-and-resources/tutorials-and-code-samples/mobile/mobile-dev-with-ci.md)

#### Can I use Terraform to create CI pipelines?Direct link to heading(can-i-use-terraform-to-create-ci-pipelines)

Yes, you can use the [Harness Terraform provider](https://registry.terraform.io/providers/harness/harness/latest/docs/resources/platform_pipeline).

#### When using the --no-push option in a Harness build step, where is the locally built image stored?Direct link to heading(when-using-the-no-push-option-in-a-harness-build-step-where-is-the-locally-built-image-stored)

Harness doesn't store the built image directly with `--no-push` in Kaniko builds; Kaniko stores layers locally \(e.g., `/kaniko`\) and requires [exporting as an image or tarball](https://github.com/drone/drone-kaniko/blob/main/cmd/kaniko-docker/main.go#L191) for using in subsequent steps. For more information, go to the [`--tar-path`flag description](https://github.com/GoogleContainerTools/kaniko/tree/cf9a334cb027e6bc6a35c94a3b120b34880750a9?tab=readme-ov-file#flag---tar-path) in the Kaniko readme.

#### In a CI/CD pipeline using Drone CI and the drone-aws-sam plugin, how can you pass multiple arguments to the AWS SAM build command?Direct link to heading(in-a-cicd-pipeline-using-drone-ci-and-the-drone-aws-sam-plugin-how-can-you-pass-multiple-arguments-t)

When using the drone-aws-sam plugin in a Drone CI pipeline, you can pass multiple arguments to the AWS SAM build command by specifying them in the `build_command_options` field of the plugin configuration. The arguments should be separated by spaces and enclosed in double quotes if they contain spaces or special characters. Here's an example:

#### A background service consistently generates logs containing "SIGQUIT: quit PC=0x46d441 m=0 sigcode=0..." messages during a specific stage execution. These messages appear only in logs scraped from the container and streamed to an external monitoring tool, not directly in the CI/CD platform logs. What might be causing this, and how can I troubleshoot it?Direct link to heading(a-background-service-consistently-generates-logs-containing-sigquit-quit-pc0x46d441-m0-sigcode0-mess)

Harness runs the service defined in the background step in a separate go-routine, which will be available until the lifetime of the stage. The service gets automatically killed during cleanup after the execution of the stage.

The container logs you're seeing mean that the go-routine has received the termination signal, most likely during pod clean-up. It does look like the logs are quite verbose, which could indicate that debug mode is enabled for this particular step.

#### Is there a public API in CI to obtain the day-by-day usage breakdown of Mac VMs for the account?Direct link to heading(is-there-a-public-api-in-ci-to-obtain-the-day-by-day-usage-breakdown-of-mac-vms-for-the-account)

As of now, there is no public API available to retrieve such information.

#### Is there a known issue or limitation with Kaniko that prevents the chmod command within ADD in a Dockerfile from working properly when building with native build and push steps?Direct link to heading(is-there-a-known-issue-or-limitation-with-kaniko-that-prevents-the-chmod-command-within-add-in-a-doc)

This seems like a known issue with Kaniko. https://github.com/GoogleContainerTools/kaniko/issues/2850

#### How can I rotate my Drone user token?Direct link to heading(how-can-i-rotate-my-drone-user-token)

To rotate a user token, you can use the following curl command:

#### What actions can I take to address the extended runtime of a Docker command, particularly when encountering timeouts during microdnf updates?Direct link to heading(what-actions-can-i-take-to-address-the-extended-runtime-of-a-docker-command-particularly-when-encoun)

The prolonged runtime of Docker commands, often exacerbated by timeouts during microdnf updates, can be primarily attributed to network issues. To address this, you should verify the connectivity of the repomirror being utilized. Additionally, you could examine and potentially adjust the timeouts configured on the repomirror to enhance performance. These steps can help mitigate the impact of network-related delays and improve the efficiency of Docker operations.

**What does the error "java. lang.IllegalStateException: Failed to execute ApplicationRunner" mean?**

The error `java.lang.IllegalStateException: Failed to execute ApplicationRunner` indicates that there was an issue while trying to execute an ApplicationRunner in a Java application. This could be due to various reasons such as missing dependencies, incorrect configuration, or runtime issues. Examining the stack trace and reviewing the application code further may be necessary to pinpoint the exact cause of the error.

**How can I a run background step in debug mode in Harness?**

To enable debug logging, set the environment variable to `DEBUG=true`. For more configuration information, go to [Relay proxy configuration reference](../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/relay-proxy/configuration.md).

**Kaniko error "error building image: deleting file system after stage 0: unlinkat /opt/nodejs: directory not empty"**

The error

is an issue that can occur when building images with Kaniko. This is tied back to a Kaniko issue, https://github.com/GoogleContainerTools/kaniko/issues/2164

Kaniko executes in user space and creates and destroys the file system repeatedly. In this case, if the files in location `/opt/nodejs` is being used by some other process, it will not be able to delete it.

In those cases, setting `ignore-path` in Kaniko overrides this behaviour: https://github.com/GoogleContainerTools/kaniko/blob/main/pkg/util/fs\_util.go\#L233

To do this within Harness, the following will need to be set as a variable so that `ignore-path` shows up in the Kaniko CLI Arguments. The environment variable will need to be set with `PLUGIN_IGNORE_PATH` and the path, in this case, `/opt/nodejs`.

If it is operating as expected, the Kaniko CLI will show the following in the CLI, and will continue to execute the code properly.

### Matrix Executions and Strategy FAQsDirect link to heading(matrix-executions-and-strategy-faqs)

#### Why am I seeing the error "should map to single port" when using JSON-based matrix executions?Direct link to heading(why-am-i-seeing-the-error-should-map-to-single-port-when-using-json-based-matrix-executions)

When using JSON input to define matrix combinations, you may encounter the following error during CI pipeline execution: **should map to single port**.

This typically occurs when the matrix input is dynamically constructed from a JSON object — and the ordering of keys in the matrix input is not preserved during evaluation. This can lead to internal mismatches between matrix labels and execution steps.

**Root Cause**

The issue arises from non-deterministic key ordering in matrix inputs derived from JSON strings. Engines like Jackson or the default Java Map do not guarantee key order, which causes:
- Inconsistent step identifiers between Initialize and Run steps
- Internal parsing errors
- Label mismatch during Kubernetes pod creation

**Workarounds**

Option 1: Disable Matrix Labels By Name
- Go to Pipeline Settings
- Uncheck the “Enable Matrix Labels By Name” option

Disabling this option prevents Harness from generating Kubernetes labels based on matrix key values, avoiding the problem entirely.

Option 2: Explicitly Define nodeName You can override the auto-generated node name by providing a stable, predictable naming pattern in your matrix config:

This bypasses the default label generator logic that may be affected by unordered JSON keys.

| [Previous Use images from multiple ACRs](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/using-images-from-multiple-acr.md) | [Next Harness Cloud FAQs](../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/harness-cloud-faqs.md) |

Last updated 6 days ago

Was this helpful?
```
- name: ADDITIONAL_CERTS_PATH
value: "/tmp/ca.bundle"
```
```
- name: DESTINATION_CA_PATH
value: "/etc/ssl/certs/ca-bundle.crt,/kaniko/ssl/certs/additional-ca-cert-bundle.crt"
```
```
{
"version": "0.1.2",
"docker_installed": true,
"git_installed": true,
"lite_engine_log": "no log file",
"ok": true
}
```
```bash
docker ps
docker logs --follow <docker-delegate-container-id>
```
```
Could not find an available, non-overlapping IPv4 address pool among the defaults to assign to the network.
```
```
Error response from daemon: the working directory 'C:\harness-DIRECTORY_ID' is invalid, it needs to be an absolute path
```
```bash
docker run -w C:\blah -it -d mcr.microsoft.com/windows/servercore:ltsc2022
```
```
./harness-docker-runner-darwin-amd64 server >log.txt 2>&1 &
disown
```
```
nohup ./harness-docker-runner-darwin-amd64 server >log.txt 2>&1 &
```
```
failed to create directory for host volume path: /addon: mkdir /addon: read-only file system
```
```
INFO io.harness.delegate.task.citasks.vm.helper.HttpHelper - [Retrying failed to check pool owner; attempt: 18 [taskId=1234-DEL] \
java.net.ConnectException: Failed to connect to /127.0.0.1:3000\
```
```
While using hosted infrastructure, all connectors should be configured to go via the Harness platform instead of via the delegate. \
Please update the connectors: [harnessImage] to connect via the Harness platform instead. \
This can be done by editing the connector and updating the connectivity to go via the Harness platform.
```
```perl
connector:
name: ExampleDockerConnector
identifier: ExampleDockerConnectorId
description: Example Docker Connector
orgIdentifier: Doc
projectIdentifier: Example
type: DockerRegistry
spec:
dockerRegistryUrl: https://registry.hub.docker.com/v2/
providerType: DockerHub
auth:
type: UsernamePassword
spec:
username: john.doe@example.com
passwordRef: docsdockerhubpassword
ignoreTestConnection: true
```
```bash
curl --location 'https://app.harness.io/ng/api/oidc/id-token/gcp' \
--header 'accept: application/json' \
--header 'Content-Type: application/json' \
--header 'x-api-key: YOUR_API_KEY' \
--data-raw '{
"accountId": "YOUR_HARNESS_ACCOUNT_ID",
"workloadPoolId": "YOUR_CONNECTOR_WORKLOAD_POOL_ID",
"providerId": "YOUR_CONNECTOR_PROVIDER_ID",
"gcpProjectId": "YOUR_CONNECTOR_PROJECT#_ID",
"serviceAccountEmail": "YOUR_CONNECTOR_SVC_ACCOUNT_EMAIL_ID"
}'
```
```
{
"status": "SUCCESS",
"data": "aaa9aAAaAaAAAV9AaAAAhAaAaAaAAAAaA9AaAaAaAaAaAAaA9AaAAAAAAa9AAAaAaAaAaAaAAbAaAbAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAa999AaAaAaAaAaAa-aAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaA.aAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaA",
"metaData": null,
"correlationId": "00a000aa-a0000-0a00-000a-0a00a0a0a000"
}
```
```
{
"sub": "YOUR_HARNESS_ACCOUNT_ID",
"iss": "https://app.harness.io/ng/api/oidc/account/<YOUR_HARNESS_ACCOUNT_ID>",
"aud": "https://iam.googleapis.com/projects/<YOUR_CONNECTOR_PROJECT#_ID>/locations/global/workloadIdentityPools/<YOUR_CONNECTOR_WORKLOAD_POOL_ID>/providers/<YOUR_CONNECTOR_PROVIDER_ID>",
"exp": 1750713017,
"iat": 1750711017,
"account_id": "YOUR_HARNESS_ACCOUNT_ID"
}
```
```
curl https://<HOSTNAME>/ng/api/oidc/account/<YOUR_HARNESS_ACCOUNT_ID>/.well-known/openid-configuration
```
```
{
"grantType": "urn:ietf:params:oauth:grant-type:token-exchange",
"audience": "//iam.googleapis.com/projects/<YOUR_CONNECTOR_PROJECT#_ID>/locations/global/workloadIdentityPools/<YOUR_CONNECTOR_WORKLOAD_POOL_ID>/providers/<YOUR_CONNECTOR_PROVIDER_ID>",
"scope": "https://www.googleapis.com/auth/cloud-platform",
"requestedTokenType": "urn:ietf:params:oauth:token-type:access_token",
"subjectToken": "<YOUR_JWT_FROM_ABOVE_STEPS>",
"subjectTokenType": "urn:ietf:params:oauth:token-type:id_token"

}
```
```
"cluster-autoscaler.kubernetes.io/safe-to-evict": "false"
```
```
Connectivity Error while communicating with the scm service
Unable to connect to Git Provider, error while connecting to scm service
```
```
environment:
 - ACCOUNT_ID=XXXX
 - DELEGATE_TOKEN=XXXX
 - MANAGER_HOST_AND_PORT=https://app.harness.io
 - DELEGATE_NAME=test
 - NEXT_GEN=true
 - DELEGATE_TYPE=DOCKER
 - SCM_SKIP_SSL=true
```
```
cat /kaniko/ssl/certs/additional-ca-cert-bundle.crt
```
```
npm config set strict-ssl false
```
```bash
- step:
type: Run
name: Run_1
identifier: Run_1
spec:
shell: Sh
command: |-
# Write the certificate content to a file
echo '<+secrets.getValue("crt")>' > ca.crt

# Create the Docker certificates directory for the private registry
mkdir -p /etc/docker/certs.d/PRIVATE_DOCKER_REGISTRY_SERVER:PRIVATE_DOCKER_REGISTRY_PORT

# Copy the certificate to the Docker certificates directory
cp ca.crt /etc/docker/certs.d/PRIVATE_DOCKER_REGISTRY_SERVER:PRIVATE_DOCKER_REGISTRY_PORT

# Update the system's trusted certificate store (for Ubuntu/Debian)
update-ca-certificates

# Update the system's trusted certificate store (for CentOS/RHEL/Fedora)
update-ca-trust
```
```bash
- step:
type: Run
name: Run_2
identifier: Run_2
spec:
shell: Sh
command: |-
docker login PRIVATE_DOCKER_REGISTRY_SERVER:PRIVATE_DOCKER_REGISTRY_PORT --username SOMEUSERNAME --password SOMEPASSWORD
```
```
version: "1"
instances:
 - name: windows-ci-pool
default: true
type: amazon
pool: 1
limit: 4
platform:
os: windows
spec:
account:
region: us-east-2
availability_zone: us-east-2c
access_key_id:
access_key_secret:
key_pair_name: XXXXX
ami: ami-088d5094c0da312c0
size: t3.large ## VM machine size.
hibernate: true
network:
security_groups:
     - sg-XXXXXXXXXXXXXX
disk:
size: 100 ## Disk size in GB.
type: "pd-balanced"
```
```bash
pipeline:
identifier: subprocess_demo
name: subprocess_demo
projectIdentifier: default
orgIdentifier: default
tags: {}
stages:
  - stage:
identifier: BUild
type: CI
name: Build
spec:
cloneCodebase: true
execution:
steps:
       - step:
identifier: Run_1
type: Run
name: Run_1
spec:
connectorRef: YOUR_DOCKER_CONNECTOR_ID
image: jtapsgroup/javafx-njs:latest
shell: Powershell
command: |-
cd folder
gradle --version
Start-Process -NoNewWindow -FilePath "powershell" -ArgumentList "Start-Sleep -Seconds 120"
Write-Host "Done!"
resources:
limits:
memory: 3Gi
cpu: "1"
infrastructure:
type: KubernetesDirect
spec:
connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR_ID
namespace: YOUR_KUBERNETES_NAMESPACE
initTimeout: 900s
automountServiceAccountToken: true
nodeSelector:
kubernetes.io/os: windows
os: Windows
caching:
enabled: false
paths: []
properties:
ci:
codebase:
connectorRef: YOUR_CODEBASE_CONNECTOR_ID
build:
type: branch
spec:
branch: main
```
```powershell
variables:
 - name: DATE_FORMATTED ## This variable's value is 'ToString' output.
type: String
description: ""
required: false
value: (Get-Date).ToString("yyyy.MMdd")
 - name: BUILD_VAR ## This variable's value concatenates the execution ID, the sequence ID, and the value of DATE_FORMATTED.
type: String
description: ""
required: false
value: <+<+pipeline.executionId>+"-"+<+pipeline.sequenceId>+"-"+<+stage.variables.DATE_FORMATTED>>
```
```powershell
variables:
 - name: DATE_FORMATTED ## This variable is unchanged.
type: String
description: ""
required: false
value: (Get-Date).ToString("yyyy.MMdd")
 - name: BUILD_VAR ## This variable's value concatenates only the execution ID and sequence ID. It no longer includes DATE_FORMATTED.
type: String
description: ""
required: false
value: <+<+pipeline.executionId>+"-"+<+pipeline.sequenceId>>
```
```bash
- step:
identifier: echo
type: Run
name: echo
spec:
shell: Powershell
command:
|- ## DATE_FORMATTED is resolved separately and then appended to BUILD_VAR.
$val = <+stage.variables.DATE_FORMATTED>
echo <+pipeline.stages.test.variables.BUILD_VAR>-$val
```
```bash
Invoke-WebRequest -UseBasicParsing "https://raw.githubusercontent.com/microsoft/Windows-Containers/Main/helpful_tools/Install-DockerCE/install-docker-ce.ps1" -o install-docker-ce.ps1
.\install-docker-ce.ps1
```
```
properties:
ci:
codebase:
connectorRef: YOUR_CODEBASE_CONNECTOR_ID
repoName: YOUR_CODE_REPO_NAME
build:
type: branch
spec:
branch: <+input>
sslVerify: false
resources:
limits:
memory: 4G ## Set the maximum memory to use. You can express memory as a plain integer or as a fixed-point number using the suffixes `G` or `M`. You can also use the power-of-two equivalents `Gi` and `Mi`. The default is `500Mi`.
cpu: "2" ## Set the maximum number of cores to use. CPU limits are measured in CPU units. Fractional requests are allowed; for example, you can specify one hundred millicpu as `0.1` or `100m`.
```
```bash
curl -X POST -H "Authorization: token YOUR_ACCESS_TOKEN" \
-H "Accept: application/vnd.github.v3+json" \
-d '{
"title": "Pull Request Title",
"head": "branch-to-merge-from",
"base": "branch-to-merge-into",
"body": "Description of the pull request"
}' https://api.github.com/repos/OWNER/REPOSITORY/pulls
```
```
<+pipeline.stages.PRIOR_STAGE.spec.execution.steps.PRIOR_STAGE_STEP.output.outputVariables.SOME_VAR>
```
```
https://app.harness.io/registry/harness/IMAGE_NAME/tags/list
```
```bash
version=$(cat pom.xml | grep -oP '(?<=<version>)[^<]+')
```
```bash
DOCKER_BUILDKIT=1 docker build -t IMAGE_NAME:TAG .
```
```
exit status 255 Found possible error on line 70. Log: signal: killed . Possible error: Out of memory. Possible resolution: Increase memory resources for the step
```
```
{
"access": [
{
"actions": [
"pull",
"push"
],
"name": "your-username/test-private-repo",
"parameters": {
"pull_limit": "200",
"pull_limit_interval": "21600"
},
"type": "repository"
}
],
"aud": "registry.docker.io",
"exp": 1724982164,
"https://auth.docker.io": {
"at_id": "02874e98-c6ce-46ed-934b-57d184441c38",
"pat_id": "02874e98-c6ce-46ed-934b-57d184441c38",
"plan_name": "free",
"username": "your-username"
}
}
```
```bash
pipeline:
name: blockwebsiteexample
identifier: blockwebsiteexample
projectIdentifier: PROJECT_NAME
orgIdentifier: default
stages:
  - stage:
name: test
identifier: test
type: CI
spec:
cloneCodebase: false
caching:
enabled: true
buildIntelligence:
enabled: true
platform:
os: Linux
arch: Amd64
runtime:
type: Cloud
spec: {}
execution:
steps:
       - step:
type: Run
name: Run_1
identifier: Run_1
spec:
shell: Bash
command: |-
DOMAIN="example.com"
IPS=$(dig +short $DOMAIN | grep -Eo '([0-9]{1,3}.){3}[0-9]{1,3}')
for IP in $IPS; do
sudo iptables -A OUTPUT -d "$IP" -j REJECT
done
       - step:
type: Run
name: Run_2
identifier: Run_2
spec:
shell: Sh
command: curl -I https://example.com
       - step:
type: Run
name: Run_3
identifier: Run_3
spec:
shell: Bash
command: |-
DOMAIN="example.com"
IPS=$(dig +short $DOMAIN | grep -Eo '([0-9]{1,3}.){3}[0-9]{1,3}')
for IP in $IPS; do
sudo iptables -D OUTPUT -d "$IP" -j REJECT
done
when:
stageStatus: All
       - step:
type: Run
name: Run_4
identifier: Run_4
spec:
shell: Sh
command: curl -I https://example.com
when:
stageStatus: All
```
```
package pipeline