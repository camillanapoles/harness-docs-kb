---
title: "Install Unzip <a href=\"#install-unzip\" id=\"install-unzip\"></a>"
path: /harness-platform/use-harness-platform/delegates/delegate/delegate-reference/common-delegate-profile-scripts.md
depth: 5
in_degree: 1
out_degree: 3
images_b64: 0
---
# Install Unzip <a href="#install-unzip" id="install-unzip"></a>
microdnf install unzip
```
```bash
# Install jq and unzip for JSON parsing and unzipping files <a href="#install-jq-and-unzip-for-json-parsing-and-unzipping-files" id="install-jq-and-unzip-for-json-parsing-and-unzipping-files"></a>
microdnf install jq unzip
# Fetch the latest Terraform version <a href="#fetch-the-latest-terraform-version" id="fetch-the-latest-terraform-version"></a>
latest_version=$(curl -s https://checkpoint-api.hashicorp.com/v1/check/terraform | jq -r .current_version)
# Download the latest Terraform version <a href="#download-the-latest-terraform-version" id="download-the-latest-terraform-version"></a>
curl -O -L "https://releases.hashicorp.com/terraform/${latest_version}/terraform_${latest_version}_linux_amd64.zip"
# Unzip and move Terraform to your bin directory <a href="#unzip-and-move-terraform-to-your-bin-directory" id="unzip-and-move-terraform-to-your-bin-directory"></a>
unzip "terraform_${latest_version}_linux_amd64.zip"
mv terraform /usr/bin/
# Cleanup downloaded zip file <a href="#cleanup-downloaded-zip-file" id="cleanup-downloaded-zip-file"></a>
rm "terraform_${latest_version}_linux_amd64.zip"
# Check Terraform installation <a href="#check-terraform-installation" id="check-terraform-installation"></a>
terraform --version
```
```bash
microdnf update
# Install pip <a href="#install-pip" id="install-pip"></a>
microdnf -y install python3-pip
# Check pip install <a href="#check-pip-install" id="check-pip-install"></a>
pip -v
```
```bash
# Install AWS CLI <a href="#install-aws-cli" id="install-aws-cli"></a>
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
./awscli-bundle/install -b ~/bin/aws
# install <a href="#install" id="install"></a>
./aws/install
# Check AWS CLI install <a href="#check-aws-cli-install" id="check-aws-cli-install"></a>
aws --version
```
```bash
aws ec2 describe-instances --filters "Name=network-interface.private-dns-name,Values=ip-10-0-0-205.ec2.internal" --region "us-east-1"
```
```bash
aws ec2 describe-instances --query 'Reservations[*].Instances[*].[InstanceId,State.Name,InstanceType,PrivateIpAddress,PublicIpAddress,Tags[?Key==`Name`].Value[]]' --region "us-east-1" --output json | tr -d '\n[] "' | perl -pe 's/i-/\ni-/g' | tr ',' '\t' | sed -e 's/null/None/g' | grep '^i-' | column -t
```
```bash
microdnf update
# Install Git with auto approval <a href="#install-git-with-auto-approval" id="install-git-with-auto-approval"></a>
microdnf -y install git
# Check git install <a href="#check-git-install" id="check-git-install"></a>
git --version
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can run scripts on Harness Delegate pods, hosts, and containers to install applications or run commands.

Go to [Build custom delegate images with third-party tools](../../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/build-custom-delegate-images-with-third-party-tools.md) to review script availability and some common delegate initialization scripts.

#### LimitationsDirect link to heading(limitations)

Delegate initialization scripts have the following limitations:
- When you edit or delete scripts, the binaries that were already installed by those scripts are not automatically removed. To remove them, you must restart or clean up the pod or VM.
- You cannot use Harness secrets in scripts. This is because the script runs before the delegate is registered with and establishes a connection to Harness.

#### Review: What can I run In a script?Direct link to heading(review-what-can-i-run-in-a-script)

You can add any command that the host, container, or pod running the delegate supports. Linux shell commands are most common. If `kubectl`, Helm, or Docker is running on the host, container, or pod where you install the delegate, you can use those commands. Kubernetes and Docker delegates include Helm.

The base image for the delegate uses the Red Hat Universal Base Image \(Red Hat/UBI8\). This means you can use any default Red Hat package in the delegate script.

**Harness Delegate**

Harness Delegate is packaged with `cURL` and `tar`.

**When is the script executed?**

Delegate scripts are applied under the following conditions:
- **New Delegate.** Scripts added on delegate creation run before the delegate starts.
- **Running Delegate.** Scripts applied during delegate runtime, either by application as a new script or by switching the Delegate's current script, run on delegate restart, before the delegate reaches steady state.

#### UnzipDirect link to heading(unzip)

Run `microdnf update` before you run `microdnf` commands.

#### TerraformDirect link to heading(terraform)

Here is an example of a script for installing Terraform:

#### Helm 3Direct link to heading(helm-3)

You do not need to add a script for Helm 3. Harness includes Helm 3 support in any Delegate that can connect to the target Kubernetes cluster.

#### PipDirect link to heading(pip)

#### AWS CLIDirect link to heading(aws-cli)

The following script installs the [AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/install-cliv2-linux.md) on the delegate host.

#### AWS describe instanceDirect link to heading(aws-describe-instance)

The following script describes the EC2 instance based on its private DNS hostname:

The value for the `Values` parameter is the hostname of the delegate.

#### AWS List All Instances in a RegionDirect link to heading(aws-list-all-instances-in-a-region)

The following script lists all the EC2 instances in the region you specify:

#### Git CLIDirect link to heading(git-cli)

#### Cloud Foundry CLIDirect link to heading(cloud-foundry-cli)

Harness supports Cloud Foundry \(CF\) CLI version 7 only. Below is an example of CF CLI installation; the version of the CF CLI that you install on the delegate should match the PCF features you use in your Harness PCF deployment.

For example, if you are using buildpacks in the `manifest.yml` file of your Harness service, the CLI you install on the delegate must be the same version or later.

In order to install the PCF CLI, follow their [installation instructions](https://github.com/cloudfoundry/cli/wiki/V7-CLI-Installation-Guide) for Debian and Ubuntu distributions.

| [Previous Required SDKs](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-reference/delegate-required-sdks.md) | [Next Environment Variables](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-reference/delegate-environment-variables.md) |

Last updated 1 month ago

Was this helpful?
```
microdnf update