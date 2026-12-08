---
title: "Cache on all nodes:"
path: /continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/define-macos-build-infra-with-orka.md
depth: 5
in_degree: 2
out_degree: 7
images_b64: 1
---
# Cache on all nodes:
curl -X POST "$ORKA_API_URL/api/v1/namespaces/$ORKA_NAMESPACE/cache/images" \

-d '{"image": "ghcr.io/your-org/orka-images/harness-ci:latest", "all": true}'

# Or cache on specific nodes:
curl -X POST "$ORKA_API_URL/api/v1/namespaces/$ORKA_NAMESPACE/cache/images" \

-d '{"image": "ghcr.io/your-org/orka-images/harness-ci:latest", "nodes": ["node-1", "node-2"]}'
```
```
mkdir /runner
cd /runner
```
```
version: "1"
instances:
 - name: orka-macos
default: true
type: orka
pool: 1 # Number of warm VMs kept ready. Use 0 to provision on demand.
limit: 2 # Max VMs at any time. Each Orka node runs at most 2 macOS VMs, so keep this at or below 2 x eligible nodes.
platform:
os: darwin
arch: arm64
spec:
controller_url: https://orka.example.com # Your Orka API URL.
namespace: harness-ci
# token: supplied with the ORKA_TOKEN environment variable (see "Start the runner").
image: ghcr.io/your-org/orka-images/harness-ci:latest # The OCI image you pushed with vmPush.
cpu: 3
memory: 6 # In GB.
timeout: 1200 # Per-VM provision timeout, in seconds.
```
```
ORKA_TOKEN=YOUR_ORKA_TOKEN
```
```
chmod 600 /runner/.env
```
```bash
docker run -v /runner:/runner -p 3000:3000 drone/drone-runner-aws:latest delegate --pool /runner/pool.yml --envfile /runner/.env
```
```bash
sudo docker run -v ./runner:/runner -p 3000:3000 drone/drone-runner-aws:latest delegate --pool /runner/pool.yml --envfile /runner/.env
```
```bash
sudo docker run --cpus=2 --memory=4g --network host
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
os: MacOS
execution:
steps:
...
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Harness recommends** [**Harness Cloud**](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) **for macOS builds.**

This recommendation is due to licensing requirements and the complexity of managing macOS VMs.

With Harness Cloud, your builds run on Harness-managed runners, and you can start running builds in minutes.

This topic describes how to run a macOS build farm on a [MacStadium Orka](https://macstadium.com/orka) cluster. In this configuration, you run a Harness Delegate and the [VM runner](https://github.com/drone-runners/drone-runner-aws) on a host that has network connectivity to your Orka cluster. Working through the Orka API, the runner creates macOS VMs dynamically in response to CI build requests, runs the build on them, and then deletes them.

The following describes how Harness CI and Orka work together:
- The [Harness Delegate](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-concepts/delegate-overview.md) communicates directly with your Harness instance.
- The [VM runner](https://github.com/drone-runners/drone-runner-aws) provisions macOS VMs on your Orka cluster and runs builds on them.
- When the delegate receives a build request, it forwards the request to the runner. The runner deploys a VM on Orka, waits for it to report an IP, runs the build on the VM, and deletes the VM when the build finishes.

The delegate and runner do not have to run on a Linux host or inside your Orka cluster. You can run them anywhere that can reach your Orka API and nodes. Go to to pick a layout.

This is one of several build infrastructure options. For example, you can also run Mac builds on [Harness Cloud build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md).

### RequirementsDirect link to heading(requirements)

This configuration requires:
- A [MacStadium Orka](https://macstadium.com/orka) cluster with:
 - Apple-silicon \(`arm64`\) nodes. The Harness Orka integration deploys VMs from OCI-based images, which is Apple-silicon only.
 - An Orka **service account token** with permission to deploy and delete VMs in the target namespace. Create one with `orka3 sa token` \(valid for 1 year by default, or use `--no-expiration`\). If the service account lives in another namespace, add a role binding in the VM namespace. Do not use a user login token; it is short-lived, and the runner fails once it expires.
- A host with [Docker](https://docs.docker.com/engine/install/) installed and network connectivity to your Orka API URL and to your Orka nodes. Go to to pick a layout.
- An Orka **base image** prepared for CI builds. Go to to build one.
- Familiarity with Orka and the macOS ecosystem.
 - [MacStadium Orka documentation](https://orkadocs.macstadium.com/)
 - [Orka API reference](https://macstadium.github.io/orka-api-docs/)
- Familiarity with the [Harness Platform](../../../../../harness-platform/new-to-harness-platform/overview.md) and [CI pipeline creation](../../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md).
- Familiarity with Harness Delegates, VM runners, and pools.
 - [Harness Delegates](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-concepts/delegate-overview.md)
 - [GitHub repository - Drone runner AWS](https://github.com/drone-runners/drone-runner-aws)

### Where to run the delegate and runnerDirect link to heading(where-to-run-the-delegate-and-runner)

The **runner** communicates with Orka, so the host that runs the delegate and runner must be able to reach:
- Your Orka **API URL**, to deploy and delete VMs.
- Your Orka **nodes**, on TCP ports **9079–9080**. With Orka's default NAT networking, a VM reports its node's IP address, and the node forwards host ports `9079`/`9080` to lite-engine \(port `9079`\) inside the guest. So the runner host must be able to reach every Orka node on TCP `9079–9080`, not just the Orka API URL.

You can run the delegate and runner wherever both are true. Common options:
- **Colocated VM.** Run the delegate and runner together on a single VM inside your Orka private network.
- **Kubernetes.** Run the delegate and runner as separate workloads in a cluster that is bridged into your Orka network. Go to [High Availability](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/high-availability.md) for a related pattern.
- **Site-to-site VPN \(preferred for more than a few nodes\).** Connect the runner host's network to the Orka network with a VPN. This gives the runner private access to the API and all nodes without exposing them publicly.
- **Public IPs.** You can expose Orka publicly, but every Orka **node** needs its own public IP \(not just the Orka API URL\), and egress allowlisting must cover all of them. This is workable for a few nodes but does not scale; prefer a VPN for larger clusters.

### Prepare your Orka base imageDirect link to heading(prepare-your-orka-base-image)

The runner provisions each VM from a base image that you build once and push to an OCI registry. The runner bootstraps each VM with a small `launchd` daemon in the base image that, on boot, fetches the startup script the runner passes through Orka VM metadata and runs it. The startup script then downloads and starts lite-engine, which runs the build. Without this daemon, lite-engine never starts and builds never begin.

Orka 4.0 adds native boot scripts through the `userdata` API field \(`--userdata` in the CLI\); a future runner release will use that directly. Until then \(and always on Orka 3.x clusters, or on images without the Orka 4.0 VM Tools\), the `launchd` daemon described here is required, so these steps set it up either way. This is separate from the runner's own `user_data` pool setting, which overrides the generated startup script.

**Builds run as root unless you set**`vm_username`**.** By default, lite-engine and every build step run as `root` on the VM. Some macOS tooling does not work well as root: Homebrew refuses to run as root, and keychain, code signing, and Simulator workflows can be unreliable. Set in `pool.yml` to the VM's login user, and the runner starts lite-engine \(and therefore every build step\) as that user with `HOME` set to `/Users/<vm_username>` instead of root. \(This applies to the runner's `launchd` daemon; Orka 4.0 `userdata`, if you use it, still runs as root.\)

Prepare the base image as follows, then push it \(see the final steps in this section\) and reference it as the `image` in `pool.yml`.
1. Create the bootstrap script `/usr/local/bin/orka-bootstrap.sh`. It fetches the startup script from the Orka VM metadata endpoint, extracts the value, base64-decodes it, and runs it. It uses `plutil` to parse the metadata JSON, which is built into macOS and needs no extra tools:
  Set its owner and permissions:
2. Create the `launchd` daemon `/Library/LaunchDaemons/com.harness.orka-bootstrap.plist`. The `EnvironmentVariables` dictionary is required: `launchd` jobs start with a minimal `PATH` that excludes `/opt/homebrew/bin`, and with no `$HOME`, both of which break the startup script.
  Set its owner and permissions:
3. Validate the daemon:
  Copying the plist into place is enough; it loads automatically on the next boot. Do **not** run `launchctl bootstrap` on the template VM: that starts the script immediately, and it fails after about a minute because there is no VM metadata to fetch yet.
4. Install the tools your pipelines use so they are on the `PATH` \(for example, Git and any language toolchains\). The runner's startup script places `lite-engine` and its helper binaries under `/opt/homebrew/bin` and `/usr/local/bin`, so make sure those directories exist.
5. Clear the bootstrap logs so the saved image starts clean:
6. Push the image to an OCI registry with [vmPush](https://macstadium.github.io/orka-api-docs/#tag/VMs/operation/vmPush) \(for example, GitHub Packages or Harbor\). You reference the pushed image as `image` in `pool.yml`. \(Orka also has an older `imageSave` that stores NFS-backed, cluster-local images, but that path is deprecated in Orka 4.0, so use an OCI registry.\)
  First, register the registry credentials once per namespace. This is not needed for MacStadium's public base images \(`ghcr.io/macstadium/orka-images/...`\):
  The registry must present a TLS certificate that the Orka nodes trust. On MacStadium-hosted clusters, that means a publicly trusted certificate.
  Then push the image:
7. \(Strongly recommended\) Cache the image on the nodes you use most, so the runner does not pull the full image on each deploy and VMs start faster. An uncached image pull can take several minutes; a cached one starts in seconds. You can do this from the Orka UI or with the [addImageToCache](https://macstadium.github.io/orka-api-docs/#tag/Image-Cache/operation/addImageToCache) API. Target specific `nodes`, a set of `tags`, or `all` nodes:
  Caching runs asynchronously per node. If you schedule builds onto specific nodes with the `tag`, `tag_required`, or `node` pool settings, cache the image on those nodes.

### Configure pool.ymlDirect link to heading(configure-poolyml)

The `pool.yml` file defines the VM pool and the Orka connection details used to run your builds. A pool is a group of VMs that the runner hands out to builds. The runner can keep VMs warm \(ready to use\) or provision them on demand.
1. On the host where you run the runner, create a `/runner` folder and `cd` into it:
2. In the `/runner` folder, create a `pool.yml` file.
3. Modify `pool.yml` as described in the following example and the . You can configure multiple pools in `pool.yml`, but you can only specify one pool \(by `name`\) in each Build \(`CI`\) stage in Harness.

### Pool settings referenceDirect link to heading(pool-settings-reference)

**Instance settings**

Setting

Required

Description

`name`

Unique identifier of the pool. You specify this name in Harness when you .

`type`

Must be `orka`.

`pool`

Warm pool size. The number of VMs kept in a ready state. Use `0` to provision VMs on demand.

`limit`

Maximum number of VMs the runner creates at any time, including warm VMs. Each Orka node runs at most two macOS VMs, so a useful `limit` cannot exceed 2 × the number of eligible nodes \(fewer if `node` or `tag_required` restricts placement\).

`default`

No

Set to `true` to use this pool when a stage does not specify a pool name.

`platform.os`

Must be `darwin`.

`platform.arch`

Must be `arm64`. Orka OCI images are Apple-silicon only.

**Spec settings**

`controller_url`

Your Orka API URL \(the same URL you pass to `orka3 config set --api-url`\). Must be reachable from the runner. \(The setting name is `controller_url` for historical reasons.\)

`namespace`

The Orka namespace that VMs are deployed into.

`token`

Orka service account token. Leave it empty in `pool.yml` and supply it with the `ORKA_TOKEN` environment variable so the token stays out of the file. Go to for the full steps.

`vm_config`

Yes\*

The name of a predefined Orka VM configuration to deploy. An Orka VM config is a reusable template \(created through Orka's VM Configs API or UI\) that bundles an image with resource settings. Required unless you set `image`. If both are set, the runner uses `vm_config` \(this is runner behavior; Orka itself allows deploying a VM config with a different image\).

`image`

The OCI image reference to deploy, pushed with `vmPush` \(for example, `ghcr.io/your-org/orka-images/harness-ci:latest`\). Required unless you set `vm_config`.

`cpu`

Number of CPU cores requested for the VM.

`memory`

Amount of memory requested for the VM, in GB.

`timeout`

Per-VM provision timeout, in seconds. `0` uses the driver default \(10 minutes\).

`tag`

An Orka node tag. Schedules the VM onto nodes that have this tag.

`tag_required`

Whether `tag` is mandatory. If `true`, Orka deploys the VM only on a node that has `tag` and fails if none is available. If `false` \(default\), `tag` is a preference and Orka falls back to any available node.

`node`

Pin the VM to a specific Orka node.

`scheduler`

The Orka scheduler used to place the VM. Leave unset to use the cluster default.

`vnc`

Set to `true` to enable VNC access to the VM.

`display_width`, `display_height`, `display_dpi`

Virtual display resolution and DPI for the VM.

`custom_metadata`

Extra Orka `customMetadata` key/value pairs to pass to the VM. The runner's own startup-script metadata key takes precedence over a collision.

`vm_username`

Login user that lite-engine and build steps run as, instead of `root`. The runner starts lite-engine as this user with `HOME` set to `/Users/<vm_username>`. Leave unset to run as `root`.

\* Set either `vm_config` or `image`. If you set both, the runner uses `vm_config`.

**Advanced:** The `user_data` and `user_data_path` settings override the startup script the runner generates for the VM. The default startup script already downloads and starts lite-engine, so only set these if you need to customize the VM boot sequence. An incorrect override prevents lite-engine from starting. \(This is the runner's own startup-script template, not Orka's native `userdata` field in Orka 4.0.\)

### Install the delegate and runnerDirect link to heading(install-the-delegate-and-runner)

Install a Harness Docker Delegate and the VM runner on the .

### Start the runnerDirect link to heading(start-the-runner)

Store the Orka token in an environment file so it stays out of `pool.yml`, and load it with the runner's `--envfile` flag.
1. In the `/runner` folder, create a `.env` file and add your Orka token:
2. Restrict the file's permissions:
3. Start the runner:
  This command mounts the `/runner` volume into the runner container, which provides access to `pool.yml` and `.env`, and exposes port 3000. The runner reads `ORKA_TOKEN` from the environment file and uses it as the Orka service account token.
  To use `sudo` and a different runner directory path, modify the command, for example:

**WHAT DOES THE RUNNER DO?**

When a build starts, the delegate receives a request for a VM on which to run the build. The delegate forwards the request to the runner, which then allocates a VM from the warm pool \(specified by `pool` in `pool.yml`\) or, if necessary, provisions a new VM on your Orka cluster \(up to the `limit` specified in `pool.yml`\).

### Install the delegateDirect link to heading(install-the-delegate)

Install a Harness Docker Delegate on the same host as the runner:
1. In Harness, go to **Account Settings**, select **Account Resources**, and then select **Delegates**.
  You can also create delegates at the project scope. In your Harness project, select **Project Settings**, and then select **Delegates**.
2. Select **New Delegate** or **Install Delegate**.
3. Select **Docker**.
4. Enter a **Delegate Name**.
5. Copy the delegate install command and paste it in a text editor.
6. To the first line, add `--network host`, and, if required, `sudo`. The delegate is a JVM and needs at least 4 GB of memory. For example:
  The `--network host` option lets the delegate reach the runner at `http://localhost` without additional configuration.
7. Run the delegate install command on the host where the runner is running.

The delegate install command uses the default authentication token for your Harness account. If you want to use a different token, you can create a token and then specify it in the delegate install command:
1. In Harness, go to **Account Settings**, then **Account Resources**, and then select **Delegates**.
2. Select **Tokens** in the header, and then select **New Token**.
3. Enter a token name and select **Apply** to generate a token.
4. Copy the token and paste it in the value for `DELEGATE_TOKEN`.

Go to [Delegate installation overview](../../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview.md) to learn about delegates and delegate installation.

### Verify connectivityDirect link to heading(verify-connectivity)
1. Verify that the delegate and runner containers are running correctly. You might need to wait a few minutes for both processes to start. You can run the following commands to check the process status:
2. In the Harness UI, verify that the delegate appears in the delegates list. It might take two or three minutes for the delegates list to update. Make sure the **Connectivity Status** is **Connected**. If the **Connectivity Status** is **Not Connected**, make sure the Docker host can connect to `https://app.harness.io`.

The delegate and runner are now installed, registered, and connected.

### Specify build infrastructureDirect link to heading(specify-build-infrastructure)

Configure your pipeline's **Build** \(`CI`\) stage to use your Orka VMs as build infrastructure.
1. In Harness, go to the CI pipeline that you want to use the Orka VM build infrastructure.
2. Select the **Build** stage, and then select the **Infrastructure** tab.
3. Select **VMs**.
4. For **Operating System**, select **MacOS**.
5. Enter the **Pool Name** from your .
6. Save the pipeline.

![][img-1]

### Delegate selectors with self-managed VM build infrastructuresDirect link to heading(delegate-selectors-with-self-managed-vm-build-infrastructures)

Delegate selectors for self-managed VM build infrastructures are behind the feature flag `CI_ENABLE_VM_DELEGATE_SELECTOR`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

Although you must install a delegate to use a self-managed VM build infrastructure, you can choose to use a different delegate for executions and cleanups in individual pipelines or stages. To do this, use or .

Delegate selections take precedence in the following order:
1. Stage
2. Pipeline
3. Platform \(build machine delegate\)

This means that if delegate selectors are present at the pipeline and stage levels, then these selections override the platform delegate, which is the delegate that you installed alongside the runner. If a stage has a stage-level delegate selector, then it uses that delegate. Stages that do not have stage-level delegate selectors use the pipeline-level selector, if present, or the platform delegate.

### Troubleshoot self-managed VM build infrastructureDirect link to heading(troubleshoot-self-managed-vm-build-infrastructure)

Go to the [CI Knowledge Base](../../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for questions and issues related to self-managed VM build infrastructures.

Common Orka-specific issues:
- **The delegate crash-loops shortly after starting \(exit code 137\).** The delegate ran out of memory. Give it at least `--memory=4g`.
- **Builds can't reach the runner.** Make sure the delegate runs with `--network host` and that the runner is listening on port `3000`.
- **VM provisioning fails immediately.** Make sure the runner can reach your Orka API URL and that `ORKA_TOKEN` is a valid, unexpired service account token.
- **The build is stuck after the VM is provisioned.** lite-engine did not start on the VM. Confirm the runner host can reach the node on TCP `9079–9080`, check that your base image includes the , and review `/var/log/orka-bootstrap.log` and `/var/root/lite-engine.log` on the VM.
- **Deploy fails with "Requested reserved port range not available on the chosen node\(s\)".** Both reserved port ranges \(`9079` and `9080`\) are already in use on the candidate node\(s\), which usually means the node is at capacity \(two VMs\). Free a VM, add nodes, or lower the pool's concurrency.
- **The first build on a node is slow.** The node had to pull the full image. Cache the image on the nodes your pool uses \(go to \) so later deploys start in seconds.
- **VMs are left running after the runner stops.** If the runner stops mid-deploy, a VM can be orphaned. List and delete stray VMs in the target namespace from the Orka UI or with `orka3`.
- **Deploy fails when**`tag_required`**is set.** No node has the required `tag`. Add the tag to a node, or set `tag_required: false` to let Orka fall back to any available node.

### Next stepsDirect link to heading(next-steps)
- Go to [CI pipeline creation overview](../../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) to build a pipeline that uses this build infrastructure.
- Go to [Use Harness Cloud build infrastructure](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) to compare against a managed alternative.

| [Previous Set up a macOS VM build infrastructure with Anka Registry](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/define-macos-build-infra-with-anka-registry.md) | [Next High Availability \(HA\)](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure/high-availability.md) |

Last updated 19 hours ago

Was this helpful?
```bash
#!/bin/bash
set -uo pipefail

METADATA_URL="http://169.254.169.254/metadata/startup_script"
MAX_ATTEMPTS=30
RETRY_DELAY=2

decoded=""
for attempt in $(seq 1 "$MAX_ATTEMPTS"); do
raw=$(curl --retry-connrefused -sf "$METADATA_URL" 2>/dev/null || true)
value=$(printf '%s' "$raw" | plutil -extract value raw -o - - 2>/dev/null)
if [ -n "$value" ] && decoded=$(printf '%s' "$value" | base64 --decode 2>/dev/null) && [ -n "$decoded" ]; then
break
fi
decoded=""
sleep "$RETRY_DELAY"
done

if [ -z "$decoded" ]; then
echo "orka-bootstrap: failed to fetch a valid startup script after ${MAX_ATTEMPTS} attempts" >&2
exit 1
fi

printf '%s' "$decoded" | bash
```
```
sudo chown root:wheel /usr/local/bin/orka-bootstrap.sh
sudo chmod 755 /usr/local/bin/orka-bootstrap.sh
```
```html
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
<key>Label</key>
<string>com.harness.orka-bootstrap</string>
<key>ProgramArguments</key>
<array>
<string>/usr/local/bin/orka-bootstrap.sh</string>
</array>
<key>EnvironmentVariables</key>
<dict>
<key>PATH</key>
<string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
<key>HOME</key>
<string>/var/root</string>
</dict>
<key>RunAtLoad</key>
<true/>
<key>StandardOutPath</key>
<string>/var/log/orka-bootstrap.log</string>
<key>StandardErrorPath</key>
<string>/var/log/orka-bootstrap.err</string>
</dict>
</plist>
```
```
sudo chown root:wheel /Library/LaunchDaemons/com.harness.orka-bootstrap.plist
sudo chmod 644 /Library/LaunchDaemons/com.harness.orka-bootstrap.plist
```
```bash
plutil -lint /Library/LaunchDaemons/com.harness.orka-bootstrap.plist
```
```bash
sudo rm -f /var/log/orka-bootstrap.log /var/log/orka-bootstrap.err
```
```bash
orka3 regcred add <registry-url> --username <user> --password-stdin --namespace <namespace>
```
```php
curl -X POST "$ORKA_API_URL/api/v1/namespaces/$ORKA_NAMESPACE/vms/$VM_NAME/push" \

-H "Authorization: Bearer $ORKA_TOKEN" \

-H "Content-Type: application/json" \

-d '{"imageReference": "ghcr.io/your-org/orka-images/harness-ci:latest"}'
```
```

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
