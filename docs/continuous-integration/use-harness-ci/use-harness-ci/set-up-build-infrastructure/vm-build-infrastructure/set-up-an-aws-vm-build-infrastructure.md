---
title: "set-up-an-aws-vm-build-infrastructure"
path: /continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/set-up-an-aws-vm-build-infrastructure.md
depth: 5
in_degree: 2
out_degree: 9
images_b64: 3
---
## ExampleDirect link to heading(example)

## NotesDirect link to heading(notes)
- The certificate file inside `/custom-cert` must be named `ca-bundle.crt`.
- The `drone-git` container on Windows expects the certificate to be available at `C:\git\mingw64\ssl\certs\ca-bundle.crt`.
- The `DRONE_RUNNER_VOLUMES` path must use **Linux-style syntax** — use `/` as the path separator and omit the drive letter \(`C:`\), even though the build VM runs Windows.

#### Environment VariablesDirect link to heading(environment-variables)

Optionally set the following environment variables:

Variable Name

Description

Default

`HEALTH_CHECK_TIMEOUT`

Integer. Set a time out \(in minutes\) for the health check. Works only for Mac and Linux. For example, `HEALTH_CHECK_TIMEOUT=6` would set a 6 minute timeout.

3

`HEALTH_CHECK_WINDOWS_TIMEOUT`

Integer. Set a time out \(in minutes\) for the health check. Works only for Windows. For example, `HEALTH_CHECK_WINDOWS_TIMEOUT=6` would set a 6 minute timeout.

5

### Configure the Drone pool on the AWS VMDirect link to heading(configure-the-drone-pool-on-the-aws-vm)

The `pool.yml` file defines the VM spec and pool size for the VM instances used to run the pipeline. A pool is a group of instantiated VMs that are immediately available to run CI pipelines. You can configure multiple pools in `pool.yml`, such as a Windows VM pool and a Linux VM pool. To avoid unnecessary costs, you can configure `pool.yml` to hibernate VMs when not in use.
1. Create a `/runner` folder on your delegate VM and `cd` into it:
2. In the `/runner` folder, create a `pool.yml` file.
3. Modify `pool.yml` as described in the following example and the .

#### Example pool.ymlDirect link to heading(example-poolyml)

The following `pool.yml` example defines both an Ubuntu pool and a Windows pool.

#### Pool settings referenceDirect link to heading(pool-settings-reference)

You can configure the following settings in your `pool.yml` file. Go to the Drone documentation for the [Pool File](https://docs.drone.io/runner/vm/configuration/pool/) and [Amazon drivers](https://docs.drone.io/runner/vm/drivers/amazon/) for more details.

Setting

Type

Example

`name`

String

`name: windows_pool`

Unique identifier of the pool. You will need to specify this pool name in Harness when you .

`pool`

Integer

`pool: 1`

Warm pool size number. Denotes the number of VMs in ready state to be used by the runner.

`limit`

`limit: 3`

Maximum number of VMs the runner can create at any time. `pool` indicates the number of warm VMs, and the runner can create more VMs on demand up to the `limit`.

For example, assume `pool: 3` and `limit: 10`. If the runner gets a request for 5 VMs, it immediately provisions the 3 warm VMs \(from `pool`\) and provisions 2 more, which are not warm and take time to initialize.

`platform`

Key-value pairs, strings

Go to .

Specify VM platform operating system \(`os: linux` or `os: windows`\). `arch` and `variant` are optional. `os_name: amazon-linux` is required for AL2 AMIs. The default configuration is `os: linux` and `arch: amd64`.

`spec`

Key-value pairs, various

Go to and the examples in the following rows.

Configure settings for the build VMs and AWS instance. Contains a series of individual and mapped settings, including `account`, `tags`, `ami`, `size`, `hibernate`, `iam_profile_arn`, `network`, `user_data`, `user_data_path`, and `disk`. Details about these settings are provided below.

`account`

Go to .

AWS account configuration, including region and access key authentication.
- `region` \(required\): AWS region. To minimize latency, use the same region as the delegate VM.
- `availability_zone` \(optional\): AWS region availability zone. To minimize latency, use the same availability zone as the delegate VM.
- `access_key_id`: The AWS access key for authentication. If using an IAM role, this is the access key associated with the IAM role.
- `access_key_secret`: The secret associated with the specified `access_key_id`.
- `key_pair_name`: The key pair name specified when you set up the EC2 instance. Do not include `.pem`.

`tags`

Go to .

Optional tags to apply to the instance.

`ami`

`ami: ami-092f63f22143765a3`

The AMI ID. You can use the same AMI as your EC2 instance or [search for AMIs](https://cloud-images.ubuntu.com/locator/ec2/) in your Availability Zone for supported models \(Ubuntu, AWS Linux, Windows 2019\+\). AMI IDs differ by Availability Zone.

`size`

`size: t3.large`

The AMI size, such as `t2.nano`, `t2.micro`, `m4.large`, and so on. Make sure the size is large enough to handle your builds.

`hibernate`

Boolean

`hibernate: true`

When set to `true` \(which is the default\), VMs hibernate after startup. When `false`, VMs are always in a running state. This option is supported for AWS Linux and Windows VMs. Hibernation for Ubuntu VMs is not currently supported. Go to the AWS documentation on [hibernating on-demand Linux instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.md) for more details.

`iam_profile_arn`

`iam_profile_arn: arn:aws:iam::XXXX:instance-profile/XXX`

If using IAM roles, this is the instance profile ARN of the IAM role to apply to the build instances.

`network`

Go to .

AWS network information, including security groups. Go to the AWS documentation on [creating security groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/get-set-up-for-amazon-ec2.md#create-a-base-security-group) for details on these attributes.
- `security_groups`: List of security group IDs as strings.
- `vpc`: If using VPC, this is the VPC ID as an integer.
- `vpc_security_groups`: If using VPC, this is a list of VPC security group IDs as strings.
- `private_ip`: Boolean.
- `subnet_id`: The subnet ID as a string.

`user_data` or `user_data_path`

Go to .

Define custom user data to apply to the instance. Provide [cloud-init data](https://docs.drone.io/runner/vm/configuration/cloud-init/) in either `user_data_path` or `user_data` if you need custom configuration.

`disk`

Go to .

Optional AWS block information.
- `size`: Integer, size in GB.
- `type`: `gp2`, `io1`, or `standard`.
- `iops`: If `type: io1`, then `iops: iops`.
- `kms_key_id`: Your [AWS KMS Key ID](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.md)

**platform example**

**account example**

**tags example**

**network example**

**user data example**

Provide [cloud-init data](https://docs.drone.io/runner/vm/configuration/cloud-init/) in either `user_data_path` or `user_data` if you need custom configuration. Go to the [user data examples for supported runtime environments](https://github.com/drone-runners/drone-runner-aws/tree/master/app/cloudinit/user_data).

Below is a sample `pool.yml` for GCP with `user_data` configuration:

**disk example**

The property exemplified above follows a key/value pair format. This will add tags to the disk/volume directly.

**MINIMUM VERSION**

To tag the disk, make sure you are using drone runner version of `1.0.0-rc.190` or newer.

### Start the runnerDirect link to heading(start-the-runner)

[SSH into your EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-ssh.md) and run the following command to start the runner:

This command mounts the volume to the Docker runner container and provides access to `pool.yml`, which is used to authenticate with AWS and pass the spec for the pool VMs to the container. It also exposes port 3000.

You might need to modify the command to use sudo and specify the runner directory path, for example:

**WHAT DOES THE RUNNER DO?**

When a build starts, the delegate receives a request for VMs on which to run the build. The delegate forwards the request to the runner, which then allocates VMs from the warm pool \(specified by `pool` in `pool.yml`\) and, if necessary, spins up additional VMs \(up to the `limit` specified in `pool.yml`\).

The runner includes lite engine, and the lite engine process triggers VM startup through a cloud init script. This script downloads and installs Scoop package manager, Git, the Drone plugin, and lite engine on the build VMs. The plugin and lite engine are downloaded from GitHub releases. Scoop is downloaded from `get.scoop.sh` which redirects to `raw.githubusercontent.com`.

Firewall restrictions can prevent the script from downloading these dependencies. Make sure your images do not have firewall or anti-malware restrictions that are interfering with downloading the dependencies. Go to for more details.

### Install the delegateDirect link to heading(install-the-delegate)

Install a Harness Docker Delegate on your AWS EC2 instance.
1. In Harness, go to **Account Settings**, select **Account Resources**, and then select **Delegates**.
You can also create delegates at the project scope. In your Harness project, select **Project Settings**, and then select **Delegates**.
2. Select **New Delegate** or **Install Delegate**.
3. Select **Docker**.
4. Enter a **Delegate Name**.
5. Copy the delegate install command and paste it in a text editor.
6. To the first line, add `--network host`, and, if required, `sudo`. For example:
7. [SSH into your EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-ssh.md) and run the delegate install command.

The delegate install command uses the default authentication token for your Harness account. If you want to use a different token, you can create a token and then specify it in the delegate install command:
1. In Harness, go to **Account Settings**, then **Account Resources**, and then select **Delegates**.
2. Select **Tokens** in the header, and then select **New Token**.
3. Enter a token name and select **Apply** to generate a token.
4. Copy the token and paste it in the value for `DELEGATE_TOKEN`.

Go to [Delegate installation overview](../../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview.md) for details about delegates and delegate installation.

### Verify connectivityDirect link to heading(verify-connectivity)

Follow these steps to verify connectivity:
1. Verify that the delegate and runner containers are running correctly. You might need to wait a few minutes for both processes to start. You can run the following commands to check the process status:
2. In the Harness UI, verify that the delegate appears in the delegates list. It might take two or three minutes for the Delegates list to update. Make sure the **Connectivity Status** is **Connected**. If the **Connectivity Status** is **Not Connected**, make sure the Docker host can connect to `https://app.harness.io`.
![][img-1]

The delegate and runner are now installed, registered, and connected.

### Specify build infrastructureDirect link to heading(specify-build-infrastructure)

Configure your pipeline's **Build** \(`CI`\) stage to use your AWS VMs as build infrastructure.
1. In Harness, go to the CI pipeline that you want to use the AWS VM build infrastructure.
2. Select the **Build** stage, and then select the **Infrastructure** tab.
3. Select **VMs**.
4. Enter the **Pool Name** from your .
5. Save the pipeline.

![][img-2]

#### Delegate selectors with self-managed VM build infrastructuresDirect link to heading(delegate-selectors-with-self-managed-vm-build-infrastructures)

Currently, delegate selectors for self-managed VM build infrastructures is behind the feature flag `CI_ENABLE_VM_DELEGATE_SELECTOR`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

Although you must install a delegate to use a self-managed VM build infrastructure, you can choose to use a different delegate for executions and cleanups in individual pipelines or stages. To do this, use or .

Delegate selections take precedence in the following order:
1. Stage
2. Pipeline
3. Platform \(build machine delegate\)

This means that if delegate selectors are present at the pipeline and stage levels, then these selections override the platform delegate, which is the delegate that you installed on your primary VM with the runner. If a stage has a stage-level delegate selector, then it uses that delegate. Stages that do not have stage-level delegate selectors use the pipeline-level selector, if present, or the platform delegate.

For example, assume you have a pipeline with three stages called `alpha`, `beta`, and `gamma`. If you specify a stage-level delegate selector on `alpha` and you do not specify a pipeline-level delegate selector, then `alpha` uses the stage-level delegate, and the other stages \(`beta` and `gamma`\) use the platform delegate.

Early access feature: Use delegate selectors for codebase tasks

Currently, delegate selectors for CI codebase tasks is behind the feature flag `CI_CODEBASE_SELECTOR`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

By default, delegate selectors are not applied to delegate-related CI codebase tasks.

With this feature flag enabled, Harness uses your [delegate selectors](../../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) for delegate-related codebase tasks. Delegate selection for these tasks takes precedence in order of over .

### Export runner metrics to SplunkDirect link to heading(aws-fargate-limitations)

The VM runner exposes Prometheus metrics on port 3000 at `/metrics`, covering build queue time, VM provisioning latency, pool utilization, and per-build CPU and memory peaks. You can forward these to your own Splunk instance by running an [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) container alongside the delegate and runner. The collector scrapes the runner over loopback and pushes to the Splunk [HTTP Event Collector \(HEC\)](https://docs.splunk.com/Documentation/Splunk/latest/Data/UsetheHTTPEventCollector).

This requires no changes to the runner or the delegate. The collector runs out-of-process, so a collector crash, a misconfiguration, or a Splunk outage cannot degrade or block builds.

Because the scrape is a loopback call and the only egress is outbound HTTPS, no new inbound ports or security group rules are required.

#### Metrics export requirementsDirect link to heading(metrics-export-requirements)

Metrics export needs the following:
- Docker on the primary VM. This is already required to run the delegate and runner.
- A Splunk HEC endpoint and token, with HEC enabled on your Splunk instance.
- A pre-created **metrics** index in Splunk. HEC does not create indexes on demand, and metrics sent to an events index do not chart correctly. The HEC token's allowed-index list must include this index.
- Outbound HTTPS from the primary VM to your Splunk endpoint. This is port 443 for Splunk Cloud, or port 8088 for self-managed Splunk Enterprise.

The Splunk HEC token is the only credential involved. No Harness API key or delegate token is used, because the collector reads the runner's endpoint over localhost.

#### Runner version requirements for metricsDirect link to heading(runner-version-requirements-for-metrics)

Metrics export requires drone runner version 1.0.0-rc.313 or newer.

`docker run` does not consult the registry when a matching local image already exists, so a `latest` tag can serve a months-old cached image indefinitely. Pull the version explicitly and check the image age before you begin:

If the runner is running an older image, some metrics are **absent** from `/metrics` entirely rather than reported as zero. The symptom is easy to misread, because the collector logs no errors and other metrics continue to arrive normally.

#### Create the collector configurationDirect link to heading(create-the-collector-configuration)

Create `/runner/otel-config.yaml` on your primary VM:

The endpoint must use `https://`. Splunk HEC is HTTPS-only on port 8088 by default, and a plain `http://` endpoint produces a bare `EOF` error from the exporter.

The token is read from the environment rather than written inline, so the configuration file can be committed to source control without exposing the credential.

#### Start the collectorDirect link to heading(start-the-collector)

The persistent send queue needs two writable directories: one for the queue itself and one as scratch space for compaction. The collector image runs as UID `10001`, so a root-owned bind mount prevents the storage extension from starting:

The queue writes to disk on every export and deletes each entry once Splunk accepts it, so it stays small during normal operation. It grows only while Splunk is unreachable, bounded by `queue_size`. Because the underlying database does not return freed space to the operating system on its own, the `compaction` settings reclaim it once a backlog drains. Allow free disk space roughly equal to the queue ceiling, since compaction briefly holds both the original and compacted copies.

Start the collector:

`--network host` is what makes `localhost:3000` resolve to the runner, matching how the delegate and runner are started elsewhere in this topic.

`--memory=512m` is what actually caps the collector. The `memory_limiter` processor throttles the collector's pipeline but does not cap the process, so pair the two and keep `limit_mib` comfortably below the container limit.

> Pin the collector image tag rather than using `latest`. Collector configuration schemas change between releases, so a floating tag can turn an unrelated container restart months later into a crash loop on a configuration that previously worked.

#### Verify metrics are flowingDirect link to heading(verify-metrics-are-flowing)

Follow these steps to verify that metrics are flowing:
1. Confirm the runner is serving the `runner_*` metric families:
A non-zero count confirms the runner version supports the full catalog.
2. Confirm the collector is actually scraping. This runner-side counter increments once per scrape interval:
The `code="200"` value should increase every 30 seconds, while `code="500"` and `code="503"` stay at zero.
3. Check the collector logs:
A healthy collector logs nothing after startup, because successful exports are not logged. Silence is expected here. However, silence is also what a stale runner image looks like, so treat steps 1 and 2 as the positive confirmation rather than relying on the absence of errors.
4. Run a pipeline on your VM build infrastructure, then query your metrics index in Splunk.

#### Runner metrics referenceDirect link to heading(runner-metrics-reference)

The following metrics are the most useful for capacity and queue analysis.

**Queue and allocation latency**

Metric

Answers

`harness_ci_runner_wait_duration_seconds`

Histogram

How long a build waited for a VM. Buckets span 0.5s to 1800s.

`harness_ci_runner_total_vm_init_duration_seconds`

Total time to get a usable machine, including wait, provision, health check, and setup.

`runner_vm_creation_duration_seconds`

Time spent in the cloud provider's instance-creation call alone.

`runner_vm_init_duration_seconds`

Per-attempt init duration, including failed attempts.

`runner_vm_health_check_duration_seconds`

Duration of the lite engine health-check phase, which is dominated by VM boot time.

`runner_vm_setup_duration_seconds`

Duration of the lite engine setup phase.

**Capacity and pool health**

`harness_ci_pipeline_warm_pool_executions`

Gauge

Warm pool availability.

`harness_ci_pipeline_running_executions`

Concurrent builds in flight.

`harness_ci_pipeline_per_account_running_executions`

Concurrent builds in flight, per account.

`harness_ci_pipeline_pool_fallbacks`

Counter

Builds that fell back to another pool.

`runner_vms_current`

Live VM count by pool, VM type, source, and lifecycle state.

`harness_ci_capacity_reservation_total`, `_errors_total`, `_fallbacks_total`

Capacity reservation outcomes.

**Build outcomes and resource usage**

`harness_ci_pipeline_execution_total`

Completed executions, both passed and failed.

`harness_ci_pipeline_execution_errors_total`

Executions that failed due to system errors.

`harness_ci_pipeline_max_cpu_usage_percent`

Peak CPU per build, for right-sizing instance types.

`harness_ci_pipeline_max_mem_usage_percent`

Peak memory per build.

`runner_vm_usage_duration_seconds`

How long a VM stayed in use.

**Cleanup and cost**

`runner_purger_instances_force_deleted_total`

Leaked instances force-deleted, which signals a cloud cost leak.

`runner_purger_last_run_timestamp_seconds`

Purger liveness, per pool.

`harness_ci_predictor_idle_age_seconds`

Idle age of predictor-created instances.

Some labels are only populated when the corresponding pool setting is present. For example, `zone` is empty unless the pool declares `availability_zone` in `pool.yml`, because the runner does not read the zone back from AWS when the setting is omitted.

#### Control metrics ingest volumeDirect link to heading(control-metrics-ingest-volume)

Splunk bills on ingest, so filtering in the collector rather than at search time is what reduces cost. Histograms dominate the series count, because each one emits a series per bucket plus `_sum` and `_count`. For example, `harness_ci_runner_wait_duration_seconds` produces 31 series for every distinct combination of its labels.

To forward only the metrics you need, uncomment the optional `filter/keep_selected_metrics` block in the collector configuration and edit the condition to name the metrics you want to keep. Then add the processor to the pipeline, after `memory_limiter` and before `batch`, so you are not batching datapoints you are about to discard:

#### Troubleshoot metrics exportDirect link to heading(troubleshoot-metrics-export)

Symptom

Cause and resolution

Exporter logs a bare `EOF`

The endpoint uses `http://`. Splunk HEC is HTTPS-only on port 8088 by default. Change the endpoint to `https://`.

HEC returns `400` with `{"text":"Incorrect index","code":7}`

The target index does not exist, or the HEC token is not authorized for it. The collector treats this as a permanent error and drops the batch. Create the metrics index and add it to the token's allowed-index list.

`connect: connection refused` on the Splunk endpoint

Splunk is unreachable from the primary VM. Check the endpoint host and port and confirm outbound HTTPS is permitted.

Some metrics are missing in Splunk while others arrive normally, and the collector logs no errors

The runner is running an image older than `1.0.0-rc.313`, most likely a stale cached `latest` tag. Run `docker pull` for a pinned version and recreate the runner container.

Collector fails to start with a storage extension error

`/var/lib/otelcol` is not writable by UID `10001`. Run `sudo chown -R 10001:10001 /var/lib/otelcol`.

Collector logs nothing and no metrics reach Splunk

Confirm the collector is scraping by checking that `promhttp_metric_handler_requests_total{code="200"}` increments on the runner. If it does not, the scrape target is wrong.

Metrics stop arriving without any error

Alert on the `up` metric that the Prometheus receiver synthesizes for each scrape target. `up == 0` means the scrape failed, and absence of the series means the collector is not running.
* * *

### AWS Fargate limitationsDirect link to heading(aws-fargate-limitations-1)

If you are running builds on AWS Fargate, be aware of the following limitations.

#### Docker delegate on AWS ECS Fargate backed instanceDirect link to heading(docker-delegate-on-aws-ecs-fargate-backed-instance)

When operating ECS delegates on AWS Fargate, it is critical to note that AWS Fargate will terminate the delegate if the tasks running on the delegate exceed the infrastructure's specified limits. This is a limitation inherent in using infrastructure not owned by the customer. Harness Delegate cannot circumvent this restriction. However, ECS delegates operating on an EC2 instance do not have this issue. To avoid this limitation, consider using Kubernetes delegates where the infrastructure and associated YAML definitions address these issues.

#### Docker in Docker does not work with AWS FargateDirect link to heading(docker-in-docker-does-not-work-with-aws-fargate)

AWS Fargate does not support the use of privileged containers. Privileged mode is required for DinD, thus, you cannot use DinD with AWS Fargate.

#### AWS Fargate does not support IAM rolesDirect link to heading(aws-fargate-does-not-support-iam-roles)

Amazon requires the Amazon EKS Pod execution role to run pods on the AWS Fargate infrastructure. Go to [Amazon EKS Pod execution IAM role](https://docs.aws.amazon.com/eks/latest/userguide/pod-execution-role.md) in the AWS documentation for more details.

If you deploy pods to Fargate nodes in an EKS cluster, and your nodes needs IAM credentials, you must configure IRSA in your AWS EKS configuration \(and then select the Use IRSA option for your connector credentials in Harness\). This is due to [Fargate limitations](https://docs.aws.amazon.com/eks/latest/userguide/fargate.md).

### Troubleshoot AWS VM build infrastructureDirect link to heading(troubleshoot-aws-vm-build-infrastructure)

The following pages cover common issues with AWS VM build infrastructure:
- [Optimize Windows VM runner](../../../../../continuous-integration/troubleshooting-and-resources/troubleshoot-harness-ci/optimize-windows-vm-runner.md)
Go to the [CI Knowledge Base](../../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for a broader list of frequently asked questions and answers.

| [Previous Set up VM build infrastructures](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure.md) | [Next Set up a Microsoft Azure VM build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/define-a-ci-build-infrastructure-in-azure.md) |

Last updated 19 hours ago

Was this helpful?
```bash
C:\ProgramData\Amazon\EC2-Windows\Launch\Scripts\InitializeInstance.ps1 -Schedule
```
```bash
docker run -d \

 -v /runner:/runner \

 -p 3000:3000 \

 -e DRONE_RUNNER_VOLUMES=/custom-cert:/git/mingw64/ssl/certs \

 <your_registry_domain>/drone/drone-runner-aws:latest \

 delegate --pool /runner/pool.yml
```
```
mkdir /runner
cd /runner
```
```
version: "1"
instances:
 - name: ubuntu-ci-pool ## The settings nested below this define the Ubuntu pool.
  default: true
  type: amazon
  pool: 1
  limit: 4
  platform:
   os: linux
   arch: amd64
  spec:
   account:
    region: us-east-2 ## To minimize latency, use the same region as the delegate VM.
    availability_zone: us-east-2c ## To minimize latency, use the same availability zone as the delegate VM.
    access_key_id: XXXXXXXXXXXXXXXXX # Optional if using an IAM role
    access_key_secret: XXXXXXXXXXXXXXXXXXX # Optional if using an IAM role
    key_pair_name: XXXXX
   ami: ami-xxx ## Ubuntu Amd64 AMI must be passed
   size: t2.nano
   iam_profile_arn: arn:aws:iam::XXXX:instance-profile/XXXXX
   network:
    security_groups:
     - sg-XXXXXXXXXXX
 - name: windows-ci-pool ## The settings nested below this define the Windows pool.
  default: true
  type: amazon
  pool: 1
  limit: 4
  platform:
   os: windows
  spec:
   account:
    region: us-east-2 ## To minimize latency, use the same region as the delegate VM.
    availability_zone: us-east-2c ## To minimize latency, use the same availability zone as the delegate VM.
    access_key_id: XXXXXXXXXXXXXXXXXXXXXX
    access_key_secret: XXXXXXXXXXXXXXXXXXXXXX
    key_pair_name: XXXXX
   ami: ami-xxx ## Windows AMI with Docker Installed should be passed
   size: m5.large
   hibernate: true
   disk:
    size: 60 ## Min Size Generally Required for Windows based AMI with Docker Installed , The size mentioned is in GBs
   network:
    security_groups:
     - sg-XXXXXXXXXXXXXX
```
```
instance:
 platform:
  os: linux
  arch: amd64
  version:
  os_name: amazon-linux
```
```
account:
 region: us-east-2
 availability_zone: us-east-2c
 access_key_id: XXXXX
 access_key_secret: XXXXX
 key_pair_name: XXXXX
```
```
tags:
 owner: USER
 ttl: "-1"
```
```
network:
 private_ip: true
 subnet_id: subnet-XXXXXXXXXX
 security_groups:
  - sg-XXXXXXXXXXXXXX
```
```bash
version: "1"
instances:
 - name: linux-amd64
  type: google
  pool: 1
  limit: 10
  platform:
   os: linux
   arch: amd64
  spec:
   account:
    project_id: YOUR_PROJECT_ID
    json_path: PATH_TO_SERVICE_ACCOUNT_JSON
   image: IMAGE_NAME_OR_PATH
   machine_type: e2-medium
   zones:
    - YOUR_GCP_ZONE # e.g., us-central1-a
   disk:
    size: 100
   user_data: |
    #cloud-config
    {{ if and (.IsHosted) (eq .Platform.Arch "amd64") }}
    packages: []
    {{ else }}
    apt:
     sources:
      docker.list:
       source: deb [arch={{ .Platform.Arch }}] https://download.docker.com/linux/ubuntu $RELEASE stable
       keyid: 9DC858229FC7DD38854AE2D88D81803C0EBFCD88
    packages: []
    {{ end }}
    write_files:
     - path: {{ .CaCertPath }}
      path: {{ .CertPath }}
      permissions: '0600'
      encoding: b64
      content: {{ .TLSCert | base64 }}
     - path: {{ .KeyPath }}
    runcmd:
     - 'set -x'
     - |
      if .ShouldUseGoogleDNS; then
       echo "DNS=8.8.8.8 8.8.4.4\nFallbackDNS=1.1.1.1 1.0.0.1\nDomains=~." | sudo tee -a /etc/systemd/resolved.conf
       systemctl restart systemd-resolved
      fi
     - ufw allow 9079
```
```
disk:
 size: 16
 type: io1
 iops: iops
 kms_key_id: arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab
 tags:
  volumekey: volumeValue
  key1: value1
```
```bash
docker run -v /runner:/runner -p 3000:3000 drone/drone-runner-aws:latest delegate --pool /runner/pool.yml
```
```bash
sudo docker run --network host -v ./runner:/runner -p 3000:3000 drone/drone-runner-aws:latest delegate --pool /runner/pool.yml
```
```bash
sudo docker run --cpus=1 --memory=2g --network host
```
```
docker ps
docker logs DELEGATE_CONTAINER_ID
docker logs RUNNER_CONTAINER_ID
```
```
  - stage:
    name: build
    identifier: build
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     infrastructure:
      type: VM
      spec:
       type: Pool
       spec:
        poolName: POOL_NAME_FROM_POOL_YML
        os: Linux
     execution:
      steps:
      ...
```
```
Primary VM

 Harness Delegate ──▶ drone-runner-aws
              :3000 /metrics
                 ▲
                 │ scrape every 30s (loopback)
                 │
            otel-collector-contrib
                 │
                 │ outbound HTTPS
                 ▼
             Customer Splunk HEC
```
```bash
docker pull drone/drone-runner-aws:1.0.0-rc.313
docker image inspect --format '{{.Created}}' drone/drone-runner-aws:1.0.0-rc.313
```
```
receivers:
 prometheus:
  config:
   scrape_configs:
    - job_name: 'drone-runner-aws'
     scrape_interval: 30s
     static_configs:
      ## The runner is on this VM. The default /metrics path is implied.
      - targets: ['localhost:3000']

processors:
 ## Must be listed first in the pipeline. Applies backpressure so the collector
 ## cannot grow unbounded alongside the runner and delegate on the same VM.
 memory_limiter:
  check_interval: 1s
  limit_mib: 256
  spike_limit_mib: 64

 ## Tags every metric with the source VM so multiple runners stay separable.
 resourcedetection:
  detectors: [env, system, ec2]
  timeout: 5s

 cumulativetodelta:
  initial_value: auto

 ## Optional. Add this block only if you want to forward a specific set of
 ## metrics instead of all of them; otherwise skip it. The condition below
 ## keeps the two named metrics and drops everything else. If you add this
 ## block, also add it to the processors list under service.pipelines.metrics.
 # filter/keep_selected_metrics:
 #  error_mode: ignore
 #  metric_conditions:
 #   - 'metric.name != "harness_ci_pipeline_execution_total" and metric.name != "harness_ci_pipeline_running_executions"'

 batch:
  send_batch_size: 512
  timeout: 10s

extensions:
 ## Buffers metrics on disk so a Splunk outage doesn't lose data. Entries are
 ## removed as they are exported successfully, so this stays small in normal
 ## operation and only grows while Splunk is unreachable.
 file_storage/splunk:
  directory: /var/lib/otelcol/storage
  timeout: 1s
  ## Reclaims disk space after a backlog drains. Without this, the database
  ## file stays at the size of the largest backlog it has ever held.
  compaction:
   on_start: true
   on_rebound: true
   directory: /var/lib/otelcol/tmp
   rebound_needed_threshold_mib: 100
   rebound_trigger_threshold_mib: 10
   max_transaction_size: 65536

exporters:
 splunk_hec:
  ## Splunk Cloud:   https://http-inputs-STACK.splunkcloud.com/services/collector
  ## Splunk Enterprise: https://SPLUNK_HOST/services/collector
  endpoint: "https://SPLUNK_HOST/services/collector"
  token: "${env:SPLUNK_HEC_TOKEN}"
  source: "drone-runner-aws"
  sourcetype: "harness:ci:runner:metrics"
  index: "YOUR_METRICS_INDEX"
  tls:
   insecure_skip_verify: false
   ## For self-managed Splunk behind a private CA, point to your CA bundle.
   ## Omit this for Splunk Cloud: setting it replaces the system trust store
   ## rather than adding to it.
   # ca_file: /etc/otelcol/splunk-ca.pem
  ## Worst-case disk usage is roughly queue_size multiplied by batch size, so
  ## this caps how large the on-disk queue can grow. Beyond this limit new
  ## items are dropped rather than buffered. Builds are unaffected either way.
  sending_queue:
   enabled: true
   storage: file_storage/splunk
   queue_size: 1000
  retry_on_failure:
   enabled: true
   initial_interval: 5s
   max_interval: 60s
   max_elapsed_time: 300s

service:
 extensions: [file_storage/splunk]
 telemetry:
  metrics:
   level: basic
 pipelines:
  metrics:
   receivers: [prometheus]
   processors: [memory_limiter, resourcedetection, cumulativetodelta, batch]
   exporters: [splunk_hec]
```
```bash
sudo mkdir -p /var/lib/otelcol/storage /var/lib/otelcol/tmp
sudo chown -R 10001:10001 /var/lib/otelcol
```
```bash
sudo docker run -d --name otel-collector \

 --network host \

 --restart unless-stopped \

 --memory=512m \

 -e SPLUNK_HEC_TOKEN='YOUR_HEC_TOKEN' \

 -v /runner/otel-config.yaml:/etc/otelcol-contrib/config.yaml \

 -v /var/lib/otelcol:/var/lib/otelcol \

 otel/opentelemetry-collector-contrib:0.159.0
```
```bash
curl -s localhost:3000/metrics | grep -c '^runner_'
```
```bash
curl -s localhost:3000/metrics | grep promhttp_metric_handler_requests_total
```
```
docker logs otel-collector
```
```
service:
 pipelines:
  metrics:
   processors: [memory_limiter, resourcedetection, cumulativetodelta, filter/keep_selected_metrics, batch]
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This feature is planned to be deprecated at the end of January 2027 as we transition to our Unified Runner \(Delegate 3.0\), which merges the runner and delegate into a single component and introduces additional capabilities and improvements.

The current implementation will continue to be fully supported while the Unified Runner is introduced, and both will be available side-by-side during the transition period. We will share detailed guidance well ahead of the change, and customers will have sufficient time, tooling, and support to plan and complete their migration before the deprecation takes effect.

If you have any questions, contact your account representative or [Harness Support](mailto:support@harness.io).

This topic describes how to use AWS VMs as Harness CI build infrastructure. To do this, you will create an Ubuntu VM and install a Harness Delegate and Drone VM Runner on it. The runner creates VMs dynamically in response to CI build requests. You can also configure the runner to hibernate AWS Linux and Windows VMs when they are not needed.

This is one of several CI build infrastructure options. For example, you can also [set up a Kubernetes cluster build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md).

The following diagram illustrates a CI build farm using AWS VMs. The [Harness Delegate](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-concepts/delegate-overview.md) communicates directly with your Harness instance. The [VM runner](https://docs.drone.io/runner/vm/overview/) maintains a pool of VMs for running builds. When the delegate receives a build request, it forwards the request to the runner, which runs the build on an available VM.

![][img-3]

This is an advanced configuration. Before beginning, you should be familiar with:
- Using the AWS EC2 console and interacting with AWS VMs.
- [Harness key concepts](../../../../../harness-platform/new-to-harness-platform/overview.md)
- [CI pipeline creation](../../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md)
- [Harness Delegates](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-concepts/delegate-overview.md)
- Drone VM Runners and pools:
 - [Drone documentation - VM runner overview](https://docs.drone.io/runner/vm/overview/)
 - [Drone documentation - Drone Pool](https://docs.drone.io/runner/vm/configuration/pool/)
 - [Drone documentation - Amazon drivers](https://docs.drone.io/runner/vm/drivers/amazon/)
 - [GitHub repository - Drone runner AWS](https://github.com/drone-runners/drone-runner-aws)

### Prepare the AWS EC2 instanceDirect link to heading(prepare-the-aws-ec2-instance)

These are the requirements to configure the AWS EC2 instance. This instance is the primary VM where you will host your Harness Delegate and runner.

**IMPORTANT**

AWS Spot instances, of any kind, are not supported to use as self-managed build infrastructure.

#### Configure authentication for the EC2 instanceDirect link to heading(configure-authentication-for-the-ec2-instance)

The recommended authentication method is an [IAM role](https://console.aws.amazon.com/iamv2/home#/users) on the VM instance, but using IAM user and access key and secret \([AWS secret](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.md#Using_CreateAccessKey)\) is also supported. It is best practice to use an IAM role over an access key and secret for security reasons.
1. Create or select an IAM role for the primary VM instance. This IAM role must have CRUD permissions on EC2. This role provides the runner with temporary security credentials to create VMs and manage the build pool. For details, go to the Amazon documentation on [AmazonEC2FullAccess Managed policy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEC2FullAccess.md).
2. If you plan to run Windows builds, You must add the [AdministratorAccess policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-account-iam.md) to the IAM role associated with the access key and access secret.
3. If you have not done so already, create an access key and secret for the IAM role.

#### Launch the EC2 instanceDirect link to heading(launch-the-ec2-instance)

Follow these steps to launch the EC2 instance:
1. In the [AWS EC2 Console](https://console.aws.amazon.com/ec2/), launch a VM instance that will host your Harness Delegate and runner. This instance must use an Ubuntu AMI that is `t2.large` or greater.
The primary VM must be Ubuntu. The build VMs \(in your VM pool\) can be Ubuntu, AWS Linux, or Windows Server 2019 or higher. All machine images must have Docker installed.
2. Attach a key pair to your EC2 instance. Create a key pair if you do not already have one.
3. You do not need to enable **Allow HTTP/HTTPS traffic**.

#### Configure ports and security group settingsDirect link to heading(configure-ports-and-security-group-settings)

Follow these steps to configure ports and security group settings:
1. Create a Security Group in the EC2 console. You need the Security Group ID to configure the runner. For information on creating Security Groups, go to the AWS documentation on [authorizing inbound traffic for your Linux instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.md).
2. In the Security Group's **Inbound Rules**, allow ingress on port 9079. This is required for security groups within the VPC.
3. In the EC2 console, go to your EC2 VM instance's **Inbound Rules**, and allow ingress on port 22.
4. If you want to run Windows builds and be able to RDP into your build VMs, you must also allow ingress on port 3389.
5. Allow ingress rules for port 3000 as well.
6. Outbound access to githubusercontent.com over 443, which is allowed by default in a typical security group.
7. Outbound access to googleapis.com over 443 to ship the task logs. Can be avoided by using the account setting "Account Settings"->"Default Settings"->"Continuous Integration->"Upload Logs via Harness".
8. Set up VPC firewall rules for the build instances on EC2.

#### Install Docker and attach IAM roleDirect link to heading(install-docker-and-attach-iam-role)

Follow these steps to install Docker and attach the IAM role:
1. [SSH into your EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-ssh.md).
2. [Install Docker](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/create-container-image.md#install_docker).
3. [Install Docker Compose](https://docs.docker.com/compose/install/).
4. Attach the IAM role to the EC2 VM. For instructions, go to the AWS documentation on [attaching an IAM role to an instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.md#attach-iam-role).

#### Use a custom Windows AMIDirect link to heading(use-a-custom-windows-ami)

If you plan to use a custom Windows AMI in your AWS VM build farm, you must delete `state.run-once` from your custom AMI.

In Windows, sysprep checks if `state.run-once` exists at `C:\ProgramData\Amazon\EC2Launch\state.run-once`. If the file exists, sysprep does not run post-boot scripts \(such as `cloudinit`, which is required for Harness VM build infrastructure\). Therefore, you must delete this file from your AMI so it does not block the VM init script.

If `C:\ProgramData\Amazon\EC2Launch\state.run-once` is not found, run the following command instead:

If you get an error about an unrecognized `refreshenv` command, you might need to [install Chocolatey](https://chocolatey.org/install) and add it to `$profile` to enable the `refreshenv` command.

This configuration applies to Harness CI VM Runners used for Windows build VMs.

You can make custom CA certificates available inside all build step containers \(including the `drone/git` clone container\) on **Windows build VMs** by setting the `DRONE_RUNNER_VOLUMES` environment variable when starting the VM runner.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,AAAAGGZ0eXBhdmlmAAAAAG1pZjFtaWFmAAAA0m1ldGEAAAAAAAAAIWhkbHIAAAAAAAAAAHBpY3QAAAAAAAAAAAAAAAAAAAAADnBpdG0AAAAAAAEAAAAeaWxvYwAAAABEAAABAAEAAAABAAAA8gAAK7AAAAAjaWluZgAAAAAAAQAAABVpbmZlAgAAAAABAABhdjAxAAAAAFZpcHJwAAAAOGlwY28AAAAUaXNwZQAAAAAAAAWHAAAA4QAAAAxhdjFDgT9AAAAAABBwaXhpAAAAAAMKCgoAAAAWaXBtYQAAAAAAAAABAAEDAYIDAAAruG1kYXQSAAoKP+nsNwF4CGg2gDKfV2cFTjtJLRv+/2A/0BAwCGQAAAAAAHHHHBBBFQAAYgv2CjO8+Hx59DfwV8m7lh2fY8H1BYHjkDREKkzI5s9pOjR5M0vZaJJ5sMIZ8ezf95DwXBRCSw9pLRYjEWLSF2Dmv3KpNu4/8inrV2RWXAzCrPOcTdt0cjgt4u6fes8z9qC5B1+Sa7eK2bzL28taVVvmB1mM+bu4iCNQKjGL2dFr0jPNLOdPg2joewfsdsfogYnhDIuvorFloIOVteWr3ZAeAg5Bq7ct7RYnmZFqn71IxyG2Lr+IgbeYEit4Hg8eWx5yc8hxbys1kqQbc5RZXLzXxKwc7xUWheygT78yd1dFYBXinOlUNBzQ/qDaJ8DXL5hO8jF04+fSE9dNtO5UWqPO+E20sqMtPZyB8N342n1eIepKVr19owIpaPZM6AVxOkOuNILqXiuAbXlMhSUyfeTwC2bpf9JfmrR35y/0Y02N9GY3C8iQsexK1uFHEp1cLjbLRTV+j8tk0H1Q2YHCLd7AnmhQWuWHs+010GHmH02uA8UcLdE1atGQDJjQLZionsBEMZcjgxr/q4Tc/kciVRNquikrSrDK7isPPikf8zUWgJaXALY9GlabSHah+e5rEsnxTb0wETMbF+VhW2+ld1mOO+mhdD4gkaa/9Y6HGnchM18mLTm6fjtEQtdZVj+guYT8M779SFhKZHAFKTQEOOEBVHm1IN4aVRc9k4ACff/SjrtDCoq2uXVFxyu5GGm3RO06jgTcQ7XLEGecfEftr3zDk+MhgabIvm170X6op70dkVsFGCvrT7tbKuY8sEMYPsTZ0pGFIG0hYEKZTzhp7IjCD0ZblD6e1pmW3mFJ6MMz8xMcuNZ04XTv9CrzneVjl9GP/eT9gUgIKmuyoT9gnx8bPJfbUUWJeUpYJhIp1nGzoI+YLB1Ff8x99EXK1FjMJG0YJvpk3McD3nOniVAA0cBdcF9y1gx1SiDoSruZ7U4xVnYK8bcBenbmTRNP91uijC6I5aucl5DH4EB0cSo3PCeNWm0wSkzMRNfDhlwwA2gdJlsOJ1R9N04ovUjseSY73OiK1d/A+zqAzgoxvGNCXQYpdVOo8PyCVXhlxpe9CWIp6AjbbJspmHYNkCsv7GxHx6jIiQ3fbKjVNHgJ0fx1i53Eqz6xBapnNhD74PeZy8aGvpIHU2gtKKwAAlcmWbPQbWb3w2FctxvdKIxcnx8AjCkLIERincBL058+KDebamc5UiQGlrWH0HGBTc0rhJTc/S3SHxr57caIyDjVnWalH86gC0CCa8QqF8cOXjsm2AisiEeJRcD9CQqXXDNkLYV5WMTfUEaEdj9EAm72hi8K3Z+thsThFN7/3qJUNgjW/AWF8m+cmKdtblj6HSoZ+yk/DsaP2nqN1a9SA6X1NdXPB+39shsoMgvt+aCR4cM8AM0puf/Yyzg84UcMIcKpZaiSAvYFX31DTPRrkKi+DEXKlpu74K5heHaMbPBdT6MFb+pdDYy8tzZUBeFkQgAt1qaMXamujO194Oh+CDZq8YBqW/ufPGVVLPwyp2ajhw5K8i/Cv3aXSHCvOBsqnjt3HwDd0XhEL1wvkj/HFDZJ89mqHP2laguTJzuY2hZ4DZLlRFN5q8oJQdoWOY2pCNtQppfe5DbhnpxRj26HAvEpLvuQjOq+4e0Ngu6FDB/Q54DRWERZND2sbNHjk6LL3GNerlDywM4YZ6H5TCDQ93q713VfSa4g9di4E7hN9cewIKN0q6iBoajWgPfjpzdEsGLckDwQHfh1x0loz/zywWw1A0vLbv2CVossvUyKHSKJMC/Q1plO343xkJnvOAFBcgT9h+gLPG+i72WxVEukMzKM0L2K9zxBbwBSh6t7nI4hbSDVzQYMZxUPXGT7Qe3HO+vb8d5SQtTz+aMWT/mc9PALL8f0BZOdhD+ffvkDRtx7YPScSlM99IFekWAAJhTyxWmauLGqGRwPD6vtom3rFLtH1BUE3HPY21SPxGNbHd6qSgycPQ5hdoGsHeb+3PvyLD4vS3ZMqACnHeDJWIzLwU60anly9+2oYwGHaUZMnCEO5DxjpcDc9TPlrqdLKqr+EmBek5LO/nWFasbv9KoepPUrRT4llFWv4EpLOXVPPngjKZ2k5ADw2LKuMt/GxDS/wT9Y4NO2W33E86csEoWtLLW+5d55T3zPYj82fs3ApCBMKgqzkHSEx2o/MX0EApH6we6sAfffpBGYBKR2dLo8PhULKHjvcs0KuRiaVe13bGYw2ZjqGr1zOWQEedr5/8ommsn4kB3u1Gn8ZEBabI3qHWvmWrrVhaPzSuRUglwO3Of1cxzwEZSWym0pJ2GJFge6/ipkFtAKPTPvEScrKlU7dPO1ykljObAekcL1+E0SgX/y5N3qKpjJ8Ca8PZZpCYKjZoQJFXr/QSEJYizaMYaJGdu+rR1lwkFY0CggRCHRMscck3MRFL69VZ+LVu5TzZwxaD1r0ZQFzWbquuzaopexTYHnZQ24VJ7Ab2U9rskZT2hESzGU2f7nT1xIXH1DDqyOjaAbnRtbwn0fmTnrYoTmuT4w+qt2dlnGluXYaOEl9Za+3O8BH5agJiXNq7L1J9stqqE9fIXKOQFTZaZgtBsUCqGHewLYRCsdPGcM7nnAG20Hq95TkBfMIq6BqCS2r41HAvS0bV/MBNKggX44bMPu/pBZWGqNzIy9GAvljd+PrLSpm4ZicoWgvMa08OQnlYTVB0NMYIjhJbCvaezMKtArH/SLJuduIrZuiwViOKJo0NoEm+LFsTO4BzVrlLFuD1QDDB76uG1+Jq5jjvNL7aH524ag16csCEC5rttAUy+y4ozwQN6+8wOa/L5zSFRi94EMo6aupzkHSfzyvbEzaFl6e5iQTHY539S6fsyS28i6ZSQnytLZhMjbLxVzXEniiEMmiQ1XL01bT+yCdRayWMyiKvJ01xtFPrFWpE/ZMDloye0goxqfFvIVarHM+9eg43usep5NdCh9hRn9BDLHoqqsMflzMpiRGRpMYPzMzg/aMKIj2mpLQ8XabIB8rGLY6Ds7WX/oQdm/XR7lefwtScxxgpw4vm6pdljKLf+tsSsKEwRq7xydaYEWm6mdSF5+AWp0y+f0Uj0cQHzxKZp8Go3K3n2RCxa3xXCsghK35PlfEr1yA1JlpgxQaHPyH//S5PAUAjxpsLUtS1W3Sa81t1zt4vxRBYEKwMDdLWFOaPWfwzuxuOpP/GzwEUzFm9vY8rgV50I8dxNqSCrI9D4hzETTzThUVw0LVYkifki2Xb/m2oLRATZvDJ2j3keFy3BDZiWhbnJlnaw6cKYNSGQrM22bRmcz+2yvh99NhsJBBt/V0S0UPqAAV3NTBQDsQtxhY6GgxKHJe+7hS2H3XYEwrYF1J1p5ZwoidSecAvhCgpLxVriSLOC2o7nChZ22GBi9+MBfU9BLiY/1zW3JdOOPaWbbmWRYJmRwbUWRlBn7b0XRWvJaNf/D2TEo5YIlRjuUtl0D3WVy+adWrd46OyAX2+n4/TGjB57fWtx0PRGZ25Ar+HsV5gsYjjtbB8edU7TjTKfue4cT7oMQ8FAE2E4E0zRM26clDPfjkhoP+nOMwZvo15VWA0oRJ3FHUZlD/buTak3siYMkrXSfcrCEwSY9MXI1s8RbOxCqP0h35tDCda9ck0H5sOWVr8eGfHg2MgS4FXTjam3TJYQIFlSvWaLxykye19M2yjidFFIbM9BV/XwQTTrSKV8p+8FCnu3j411Y5u08ozEi03GOo1gmfxu/8nIhq8iy5sWw3fj7XN7KkOx80jLlCaT9009zsafi9Bjfza1odo44LB+OLB4ThUXTOfGkF/OF5PHU3bsTe7FGflQC0By/+iAQkIS+EO6LgqDNJ7Pi+QUJX/4iQxCoWv2GyHPAS3Z/tcWT66MadY0EGfSFfK+sFPSOLbTJqssy6pQJB+ty/q0rXg1TG67JdtqJXXJjXJxO97lTy+xx4+jFlaTHhaUzPjJJh9dkceIjHXO7CHZwslf1/nKM3O2I8awoZz32EvNgJWrmoP8ITTbfCRfYMGxXxalxidG7c/7NVCGqAGtka16moB9LcL7mLNtBhedofRWrMug4ZSFjmyTfc36HWOcIexjNISp8cZOSUfWUYpqFNO/1kr1x0VP9+fX6g2DqOdq4hhRXJ7+75FFwJOFhiBfT4WSh9fIFBxkphLPcELg3UYEmVS4uuMn3Vsy4UaROZa0hy1GfGS0ZvpJ+Hmlo8JDXt9jdSC2OkPxWPw+h1bf280O6ccZ1rPiQiMK9nqh43Yu/oHFlzPS+glLWwwPP/K8WGHarqLZIMh7d2/5huzbCaupx2gu7mQ98IrzeH59r5r7YTyZN4mBf1vGRFthXkKohXWQgSckF8KdVSWGXSgQgoo70jHeaGZ235XO38e99R4RJMMsm0MCk/wA9BxMMyWcl9DuZz3qRePMV6c74UfsI0c3A1kppob86YOmWBjTkL1TWVDbhWegjf+Fi0gA7XvINhsBszpD7uVNoQCDzymtavY3rpxW3ooLrXtkzYTilXQIL6dOZyyetLzfpXVcyVR2IaXQcamPoXP80oariz8DW+i6BE+MQK+ldBoul/iBjJJnbh1P/oAeXaJ8JoW39K3RyvqBKgZTBHk/vao9lTnWEhFcjlhKSuamMSztzkFXTdMK8bOSvRlZHLJEMUeQNAQQYxosgJEdfW+K1OgfktiHgqYUnb43zK5wJNch55oSdsZQjaqQLT5w7jYxGsCYbR8rBq8PtYyd6zDE4afak1ohjAujy1SMXn0D2cx69nv3DLlyHuFK4jxk70Ay/nvp6XPXlU8Au+6JMkw5MhIkhc0Jma4IfhhDLvpA7YeNn7mp58qb3WK/cuDBo3MRH3WAwNsL1SbPyyW0em/REl45shp/tet7Cw815JfWZhkoIq/OZCwUEAk8YPZB1wBXxNe37o4H+f03UCQdk3TWWhttGyXPeL66V8U42BbwnaGWxIy/Lq5+v40mWRKMia7D7kk+lIuH8OYJVBg5643mRe0/fjgpCV6lhEcHUzv4rk54xlVaKE8JBzIVXk/tbuOtbEMAkqGBrxz5Iz+pWaHHwT5WpJplk81O0LoJQuy0dG6sHvGCFF4UusPj1hTCAKoIYBuG5Eyy2z53F/kIZ/4umekzv2uVDvuc5meWFQNtsW3bSLgQRboL5Ir2JXX0wUbj7P1JqdM4tmHTjQ9EPi6M3lB3qU9j5gg+ySV93HdMd0iVVDtxHbxFvpXyR7DH+Zm5OGFMf6HRvYisy4ssQG8UXHqJorfBDkKrnsBoeC+CNDiu8ZaAv+J3pDpjNdYX3qLij4D8/kvyUI+lVF94aE5KzAe72VKvS+E/8MchV4m+L9odiGNCpLcR/XhJSOXglBV5CYJsDQ2hAG81UYgCYmezANDK4RaZcu8lsPDv8wqYHF6EMEdIpm/kdbBG0EpMdauMUxC2wONYCejfviTWAyJIhGCsW8Og13crI9rAFgkssrn5PdixFDh6d0honbc1+9sFLgR4oWTfk4AC6da1l4s1PoLUx+VS1chTjHB0jzu2tNRfOjIKpsbozP9Z9tWnE3MemWyJD7PKDzxlZAAgtAZqzwZD7j4rQl8HNRk8oV7W2z9S0f1x38+qCqUjJJdYzTFonJndhy5VtUKja9h4zoMqs9oLe5CEEQm/aUzBC50CbQSNxCSxdHkhmj3zngnqlsGrVy92rxeyhJ+Bz/vMULvzx3KWFMJf+wRzDoI0XeRJMhSDcqux+KxGXiiLjBBZpsqYhAjmxZ6JX2jpQ5TPbbvk8EZkZYEuP92jOsKvl7SEkW53wD2qCXhopbhf39DCEgKsa1kfycZCuEti3y7vqCfhz1f5WQRmmsU7khtgB4kDqk4euyWG+GsmmQA2KDe0uXj2EyeYOqOL3yzqFLxtEuYhaB/mjm/MvXIGhvDWZFwhTRRAsCi1jAeNQnqDIiIFVra71ti8d/K0JRmJcrpoVBSti79OAEfF3b/M8EhpNYXfJZHzTEmU0wry1O8eUTtgMSLzRN2tqEAHDE1ighTIvOQprsrTq7ESySF8hylei6Jab/bSO7UxbBkQ/PsgIzPAD6uemZPJhAlYVs7VNWD/V1fIIRxAmzCAFw/bTtcIr+NNSPld+btOjsNn0xf25oyCVgFDiBahBQnKZbDWOP7zatGmvzxF1jOFtiEwhvcY0lH0wap3bfABTEDAvhWNyxLd99aKOPnCNiW6uiZeYk36ZBrB0thbs5ZNj2AW3/axNcj9UHtoxeY2LrApBgOj2ErfoiN0XaW+vbcLF60lxRN24h5ZybjzfESYKh5Gki72FIU7Wds88V0WlogRt1oY603WDxlkWZo4475JAcuyK7vICVogHk5G+XKJlgbsVRYn1j8TU2lrvxX/kliw+QL6GFS6QNiP9jj73ly7wq8Qa9dJykx2KKoN9JxhASQwlau8ojN6x6Q/v0mkJ8zvshDnU7Q+Kmznmz+pJ2dvf1rHTwMdSqX2S/N1TRP6IRQ/3+Zc6gGSorYyohi/FMtbCSUs+7eiFgjUHsNJmOXPgX8ep3JpuPiEhOKqoO6XO5/fo1N05fbJTTzUiDHQj4LUWelJ454E/12bdTeZtaws4AdVa9rp5DllAW0TVnke5VJ3d2ytNaoq97wr3aRWHMplVLGRdhXLDVRlM22i6vLaAOuAk+e6fSZZw7cH08WytHUeyje5W7oXT6yXbRqjBM9WLPs8ae4+z2lHdWaLr5+aIxJI3ASOBeg4HCULlSehYiSQEKT3eXdI7thhJDgKnAUVYDO7/U5D2hMvVR0VsSdT0GzL7Vz5kYxn8mct1zkBQs3+Jvz79/8zg8p8IivIWDItC3lLEY8PMJfmRGAgx2ck9IdanpncTenP7vSrEozz20qsh9C0zG3Lid3zNCWsMZItjKaaoxXq+mSNAPWKTZgeYFEsA8RiOyMKotlTY+j4DXb2o6UzkXcn7EBXoBSshryrkbrrO8kejMoQqoZ4ca10+wTt4gD4ZWpN47PeusUip5wonKRVd4JtkzV0KeuL7yCWjy/5SFyVomS6taEMPk45R6JY4JyB9BAuGD4dhf1tQJ3k78NfgyHb3FdQG+DDw2WoiXs5QBfm2UzLtPwp9Hegh33xzFYbcoRAMFDK+mFxboN0E2kD/2FlQyI3aM4rZ+nXAlp5WoNSO7OH6S7xy5yIakTGcj8PRZkHqtQoptVCs+3ZbDAfrcv6tK14NUxuuyXbaiV1ydvTtetfMbu6dBsIqGObTpRd5uAjSygLX61bdkGbjH1NVS1y/Fq86h6AhHb/UwbL5wcANIxemRFUtidOY2bDNRf+e6un11XmNfFZgIWzFek+iByoRc4X1LB/0krY0v6Dq9xTo8rHisNXpbP4yuVEHEEZoHZM7FfEuDBGe/8480ED8hFAseaU3UuVjQ0KgZW2vfcsMuIi/F38EirdYV6YQG4gzhjq7A4VcVRmsEjFAzzsGwJI9kEmdxgO1ZR9gID+7OcN5t1RBKfIScl8mfAFAeYrfUAQjPceT1jrC2VTp0OLflVSPvYcYv3Z6i5srmbe9OZtw968haCwK7nFKw4Izzo1/GbUW2VeXHVuXi3edRSN0C35XLhJlJiz1mFSwgSBn/iVpfwDwbS+8o5AkZAM+Soxt1t4ZwgF6yFLfgA4NfiX/6HwbDb9kNY6mNtjsMH26978LJm84xuxXUqN4qjXDhalPV+q2qpEIZte8bGds5t2F6ZcAqxZrLBJqDp9HI9RNsDlgk4+5mdCxqCeKk9pDKhvebAn2Ab4I+iH7XSxcpNDclM9YQjdEIVqEtwt2gR69w1Be5+Wr8dlfyEJEH1xSDG75q2gCVwhlhrDg3sfBcSa3VW10PRjJl201fKdshanQa5RVIbJhj0CPepnQObUpLWh9VdpODLPLU2Babn704sRNvP0mwh4/yvR2rzALCf99czObcK6SVBXgKBUT7Bp98gb8RslKvSEC9nLo1DrFr4eO7Fmmb9t5Y0w1u6mot6VvpIeaLG4/uHWt1IZqGEDyHv2mphurjRBSFFoek6l3t4mVwcmxGoWn11WGX/L5cOC4VxGEQ58UQxk+G0tU3ZH+jzKM4hXmKPkt8g+cVlrbrFAcYIyrsCegyX3osfN8uWb2SjLdbgkOvXL+KIF7VVcrTrGmMhXY+kDPqqpusKE8vH3hveMl4VxTHUmQK5GNJqq3WDa3YHCgqz9/sLupoIPulZI7Xs/Wtgv2oMWcgYQzitcfU7agXOFUkRGE2JJgn5WZwbobTnQDDlIHn2EuBI/pXuBqNFi0aqGyA3DnMFs9gDAh5JsYcl4jAoa2fdEe27dWqHWVqRl2ppHU2VG0e+b9yU8PIuR7OTZ+cijXiYi7gR8Zlv66NyVbw5QM7o4bqeT/vS8ch1moCgdAAW28iRcZ8AOiYlMEb8eSzC1dOHoEkYsZfjBfBQFDeFB4E+tkfSTWjE9mImkSKHscCve1Ns9f4K2iKFOwla4TDlFadSUVJw/gPx0AaPVR67+PLN0RK65NEk/zH4ux3zJdC9Pfsa+cqtZwFSMzxYXDgAHR1VzQS3tCamn+FJ1lShvPJ2bxKUt3nonIiZ6xJbIx0pSCW0WQU8wFulbZw8MI7IBya7qyMhWkTBhK45/cS5uvGEwNRTZ2RtJgjfMjNIYznTjLZOQwSDW5yYS3DOGSOcpMSiyQ3zbIr72DsnxsIHjQUcGoIDKGWAWOwvNegTOrn0jdF0OZU+xG6t+u5dPjNvc0iXxoQB9io7BQfO8k75wr45/tKuWaiU+I8WuZAPXjMcOIuJcD9yu27k2QONbnVDvoBS44g6hLH48ZMlmeYqUxm7mcUtx08mJRfgvpTaHLdoK0VPw1fdBCdV7VVzGxvWg3/XwrH9V7616DvbDchC8PkKdjFzqhwWsahZHYj2IXJ8yhTGMo3ksw6kT7e1mtoYtlIczr8hF6VtA0kzqHCMimAv+Z8HsNf1puVZ/Aj/dN/umxTHDEzeQszJYUXN3lZ2Cl0/qPVh5HmgNEzIqAiS1FiLSRWlk5EAzkXg69bvpBq6Lgk6RdFL8LQOHqo3no7cyVUkSqv8Kqjq4Zya3suo2m5e+9Xu2Ao5Rug6HJuGIvAYX6bsM8coIL+0ZIpxnOUtGbsee4EVwuDV25hAyA0GrpFqoEK8hqsVsGXxJg7bx4yxuN4b+jJuII01HIYu/mgIU51e6dMBNxcirpds4y5N73tSHZdu9cetOvdBHrweZYpRdZjphXcy2hj/eAuLzL+5fXGpYOU1w7gPRd4gUC+ohYxZcQLHJSv9sxjP2MqiKbW7SH4rEpd//3svQK7iQ1o9zmqFiaVOPSADMtutbebCaBxnMMhlC+MXl5sgz5XSQYxB2MjRslaDgNDWS83r+gGasY4PVe7j3tudxo+lFjTeXVPvSqwzLHJvqaZzQoKYuIFonyQ3TdCHrVxI13XfbiEnVaMWbz4bUKFUmYV/PbvSaf1FX3WTtS1ObnuR6qHxJP0bvRvV9EM2cp3nJNDrDsDKMsiLfEhiXqYCpWakuhfs2BrOI1iztPXk2nRUAftZ2q5MgqajYNGJzhvLSMdGWiy2Q7nwJ/xEgAr410m5FJJ8FAI/LcAKQXiWhu3YkV43x1XfYLyJBS5aS0ygp+8x4TL4GMZc5QT9/mUu7W6U6kSxXhko2CtzAiUvC16YB4bAEzfFPmQdJqpl2zmBc98/GelZu8xXhdsq45/WAecznrGUvFEtSBMvAqQfNNR/zCUz8xYF0cS759iB2PqrRBcB3k04mtvGhCTqLDeoplkPlKM2b0K7L/ePEOcxI4JyxVOqSw8WnzbHUxwSN6UjTp3iu/cUj+ioyVd4pTGzTirqc7iapE6nTpfSdR3ppBzlAiBiHpDeU0pQdxaCT4Ty1SMWUrILceiPRyl4+gmCZQItrytVWcqXf61tHiyVWo+CCtAXgMYGduINkDJ9haUABpUQnHwJUG8yRdNW6QfPDNlHufOJpmfL4I1uAh8wLF7b6cbsdm4oCvNp1ZEkKb45b5xqjwoJkIVv1Xz/8uG7dZKWG5gpyxiuXohj85Ib79CdOiiH3X6GzEcqPNm3Pnyz2Bor+db9+csDt7AKURqWMhbrDRwpf/s80rtZmGC8oVI95FgXjBathewWkw6cNNzKguv6jyesRLf0Kf8F+VGQoSdLAZ77ntaMDcxXhsXT+3IqvFObqUleV29RhgZ8SdYhYzxiYAc5ciTKcEr7EOzRo7cRjBy0zzberw7GHwSrjyruea+ZFYmjR7b4mI3WFpmGJ5cOD/dodJ3iOFeBk8TKPW+vTUcNS5gEnUl/0o7vjGC54jj1A/t+tg8pgnz6q+kn5lrEGvd7EqUwbfoBBMlcN+Q0y40KY8ClLuxT2iGyup60v0g9fdPHuvvLp7ImsVH4Zfyv+6iaSIOJA8Oy++MoSbA29oTYOSq1m15dt8w8QU5YHA4GOrrysKoNxffWkitLO1gHrImAmvnnVte++nZQYAK4i1DAapQIafouOmbkJQTbqfknAKLgK0vmDxS/m8pjF5Y7bVLESN+mdPLld4qU8X4xCp2K1kpmJ/6gtgxQJQJzoH/3vIrZBbvhYkH9ujOmxV4wzKr4iYUbQ3P7TlrMF/eLjd0aurm4nrUBFmeZvnL18da8Fctk1Vzg9EAhlYGGiS++naSw+ocHwaVQIQqrCofyGvzZbAGyBc1G/bGs0vY2ByDXsfnKJkYaZrIH/kPRfVP3fpk2RhYrczqNslOjwToL+yJTLSwRaQWVY+sJcmF5A9tq96SL9vVVpsHnDfVWYc7tUQfLwunhrRwHMS1lYYQXl4GQXlR9EhLs32FiYcKNboJJtSOapaI589KPrLk6LYyF+xhSPTFhC6soz65WthqzPRvdrU3Df9uhRL5TTP543Q/froQyHg1/Kj6A2jQ2cZzO1OiBVfG+IN+wH3vmBaInmt+JWzYPs9BFHjAySj82gd/ATxOdYclg0LWdChYbDgzEl1Z2L7GJp/3Wfoo6c+ZLMac+KKnk9lSO4IbeTBTaXhSCR3QiZ+UY+UX1bzApafReL9sNgEYl8uxJMOfAEdCIOdQwgFC8Q1LL1Xy4mZQq8Ya2MqvR2vZfrUUKXp26qnirceMmZJVR1dYbxvIt2CiUlufdyEl+KVHkJvDBWnLbx9N7jQR8wLsArzal7AmT+HJvhCHxa6pfiADYpV2wZDE0CwCuiosSdBw8IpRcSembDqEb7kIF9Mc32dS5iKx/8JyIIb2svNn6j9Rci162ORkypO9lmPpiDfSgQMHq+9nlRDLaVGyJi4mG5Q1mfsVCBd49VALWJYsiuPwbqABIqZ/lTt72sDjH1DyRMcvdrLjn3d1r0g+JJCEkSEb5qbxN1yqtDKvTMdrCvqNcC4sPMRoonsVNhzmWijen/soUfhGuODvg3jmsTuEEt8pXYOW81QR/LMaB584cEoA9nAVvCF7LdgEKd9iJbXVB9VXuBkm8LVPlCUB9Ld/BcWN+wQdr9pGJ5fvnfRwgNJX99sXgJ1UM+kXGKZvxBgSaC7M0IzicTzUhM2GvsbTAU+zdClYYgY5aWjQqBSfUVU5wfbCwVwaQ8uCiz+J8znMAvJTcvKfanx0MlAA5NBVnQC2ZWb5s9WIObDkgVysE8I129MFYF9vEVHUC58khf/NamsGPBzG8KdajEktKQprPSQ19vjcU6FlMR6tQ+B0RJmEehUqXRwRYYf3biNa2pHOLr6g2Q0aD2WTbXiY3t34PdvzPq7VY7WjdOn48dztFWG4pKGEOq8UAfGQdSwIC7VIHeysm3RFkueXWnXK0nmdzR4ycGUiRBGOMHhxpBvGMqNwsDGpIrdEhp80j4T9f6BmsGTBJ1BbQnajrXDCyZx6HAQolxnBF6f2FG7weeKuuoDy/BzL7fMGeXC5jvxPzXZuwKSveOcKTRLHS8zKktcv6FBgq3WTsPrdVbf6JgPYnvm/GokWI2ojGg+gpQY33u5cxrY3ujecDBlm8bJL0WJPuoeBO4RaJPH0Nu6Z5DAzrKjUlvqDkxwYxbsUdQp3l6jBoHnOaBPq3aD9rz54YQVfSC7j7sP4HKJ39Tr/AFibHW/olKbb/8q9wh7397YtjxTi0Ja0HtD1UMp0HsobKGdIm4aZ6DBJJ/O6VVa2d21Af6hlu2SHQRYG/VDN+Y3jMFe3ozymQO/3oSHoUBZddL6ItrtM2T/n7EGleLIRXN0AwNBShqN6xt8pRvdzmDLlEF6ug3rS1pjwGAytXypC11n1QcWFRSRoBlkns6Nn19+rpUnKrdHtLrjvFbqhKZYz4+ELJZASHH/12msToCqtRzn1m4sCqZOS2m4dogXjPmzE4XoZ/wGJzZzHRuDcxfah+4/T2+WmpfwriT0Wt5t9yxA2shKjeORa5sDkvEiqoehGSRlMbych5xLQtsUN0C7B/qnQ+cJlFhMpwztdxh99lOhiN+FJDxcJlPXDtGTfgF/3Tq2Clw6DAB9oZpguWpMBaQqS0ppe02rQdcZqqVDX+3+xbl52R/h2Ugr35AD2/+aaET1mNrSTyxvMGe33AYJn9iGnn/fNIZ9pnAjL5IS91fdUCtyPj69CKW7P/NUFGajuJEwg1Wmj4S2OyvuiJKEVK59e992vowUz3N6Ud9f9iLGIsuS4fresJq8eCBy9vAO1EH3xTYYQGZF5OeN3hHB+fQwloM96T9fYQ+fDc884Bbz/NdawBL5Wn9jXdCIxBjcoBUIG6rXN848qOYfAQT2MooRm+rl+804u6yWlXTCgWO86IX+lsQxpAt4HZ9OuGa3yKU7QH+HiGxdIORqr/rqtfQDTIIba7xL1s6cdwv40UzqrnE5EQCR5pDyQvW/EnkpwL440MDH8QCICOlEUz1l45ZGAh178e7dtqVRW/LClT16Xt42h0Yr7e1J8Z9pCa7PHzVG3TAmNVD4Jvb0yPEB13U3zGrbKD0+pfwZk3/nmQvy2yncSlUsE/ZZEqFdu5ituCfxjLOdFOg60F4q7hiFL43FO+7yx293aPNz4//wSh8J4qtqNM7x0WjP1yDqK8rpSBRzIKf3y83x8L8SO9qZx+PvDGvsIMM+9lp0goxIGp/5VRZtX//9N5JP8oLyIoUMwbfdrcbUjbByJydO46riFjhbzWmTiOoIzcE/gsHBVgf0e8YnyLe1MvYiwlDusvW6BfTRmgcahuetQEP4GiRGhYA2cqjwsOeiime2AejksJoW0izrhPuA+nP7FRQ0Zc2qauftS9TGb2W0BDKZeOjiWVjS3k3larBpE/bt5vOfVKeyLGazWof2Ba9tXVimKBc87aU397XjuPZ8/7e0Fjf7JYq7wuRNy3KWaJDVWZGtK6tWn3FZGLBBdoqSCwUplYHHI72LGZX+OqEuWf4BJQgT4wg2FEMSBwtpHzeo41FVlHCqPsGjYUs1h2K2Gf7mlbdja1/AIc8a2OC0umxz9c71/wRsGjS4vcV9xHNuN6MFiazSSRRGr+vOaUvb8HO7R/466z0exMM3R8bsbOaFNXoqN2doN1Ilre/QCgcrHYbIBChYwAkXMOPTmCr7HQantSTrZhGMg8GAguX36b9sRD9mAI8cKeGP/dpfXI3VE0gmtxBGiPs42t1cMaCzkP6uaDx0McxgrQbe6pr27/bhj3dBAVO/jB+Otj+j5s9BR/6Qjs1NWLWWA0zaDLMA0X7Jp3xFOAljbRUVWL6CUTxNDoDzBVxLy48rdMrXGuX2rc8gx1fC5cLoPAaDVkonf00IXYR7u/WZsFOZaFyXaE5cf7nHa/ToLDQZAgnKbQbDJPBk3SweL9cQ1W+CK+cxkjsW1FPCqjXziJXv1q7N6qAO2sS72vUgrYfP49bRKVkjei2hAt7ZgZKEUF1T52RQ55KHBK1r9eMpb4B35cK26B/0dirZ74IipZMTJv8XW2a026rnQhZe4lgWCMev+BKFE3vW1WIYpC7btLhJu2+oaNTUPfa77xauFg5H3mxSc9v9UYn1FP7z1em+QquVKj2PGHPAVSmMdKe9DUPbnBUOZGNRyXRTGE1znFFhPHkQQqbLL+eHbprRiBYme6dZsINhn7BvNyptVWQ6o7vZvG5UCgNLLwtzhQgn6/HoPauziYdSycE/ifo5NOAh5SA25/yktvCX++xXBYfSUYqg485gAfV0COmNmPkfxvxjh0CXUFLEz0wGXD3zIDordwQ96cK7BX9NSZoKMoEQtArfsRGsLcWHmQVMMObB9/erk7DW7zTpQJ2KltkgwwocS4E8k4aiZyGBbj8PEjn22jwXh9rTffOB64byL9e3lkO50b68wevBPbEM0RkPbwSHZ7mb/yTsnAOGUXe2b/9BjrJz8xNPSyZgQCtZ2bCD25+LDi4MB1r/bi1piwZBLPtyeIJOeWnHhiG9euUNnUITt3/rxr0M/HUkDVFHR3f78CNWBc9rdXwIf4RSSO1iwu2OAM329diKkeOtC4i9U85Gpao1Fqaow7J83XITcLqyKERzPJx0NYuU+5H1EdiM4mctqMoMP81ASvu5ZMjc1VDyNoaUIYhMFihlIm+tHZwM7wuJnjRDoKKeLROkJf0ymGCB6fDJ2CxIid/nkclFCClixbtB2FrV61aXUC/2AhLZUBBtFPl74xZzkzQq5ihrPOjL2kxrRYMogOBk95MQSV+EgIn4sNf5FGJGZFJnylrdEjQAoQ7VSimTuZTRQpEXQYShQBL4iI4VCGASTgZBm1IMShnyjD+XdWuKGofqAXZnsEt5ymnQspSzM9k2rjjMMyl/ccgwHjkV3+R7uftf3FvRynvP+Rgr3BdW6TAFzTmwIaJwtoih3tQ7O569CoZAZSD+WNC44gAH1Ngx0WSnALJtCSPdxkWZjcon6PaKbztdi6QzaWIg1UIKJJBDLJklJkIP4m6M9qyskvERcssaLhZmVXGY7XA=
[img-2]: data:image/png;base64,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
[img-3]: data:image/png;base64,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
