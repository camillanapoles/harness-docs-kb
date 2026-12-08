---
title: "add-use-ssh-secrets"
path: /harness-platform/new-experience/harness-platform-resources/secrets/add-use-ssh-secrets.md
depth: 4
in_degree: 6
out_degree: 3
images_b64: 0
---
### PrerequisitesDirect link to heading(prerequisites)

Before creating SSH credentials, ensure you have:
- **Permissions**: permissions for Secrets at the account, organization, or project level
- **SSH key pair**: A valid SSH private key
- **Harness Delegate**: A running delegate in your environment

**CONVERT OPENSSH KEYS TO PEM FORMAT**

Harness requires SSH keys in PEM format. If your SSH key was generated with OpenSSH \(common with newer versions of `ssh-keygen`\), you need to convert it to PEM format before uploading.

Use this command to convert your OpenSSH key:

```bash
ssh-keygen -p -m PEM -f your_private_key
```
This converts the key header from `-----BEGIN OPENSSH PRIVATE KEY-----` to `-----BEGIN RSA PRIVATE KEY-----` \(or similar PEM format\), which Harness can process.

### Add an SSH credentialDirect link to heading(add-an-ssh-credential)

To create an SSH credential, go to your desired scope \(Account, Organization, or Project\)**Settings** → **\[YOUR-SCOPE\]-level resources** → **Secrets** and select **SSH Credential**.

Complete the SSH credential configuration:
1. Enter a **Name** for the SSH credential and select **Continue**.
2. Under **Select an Auth Scheme**, select one of the following:
  - **SSH Key:** Add SSH keys for Harness to use when connecting to remote servers.
  - **Kerberos:** SSH into a target host via the Kerberos protocol.
3. Choose your authentication method:
  - **Username/SSH Key:** Upload your SSH key as an [encrypted file secret](../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md). You can create a new file or select an existing one.
  - **Username/SSH Key File Path:** Specify the file path to an SSH key on the server running the Harness Delegate \(e.g., `/home/user/example.pem`\)
  - **Username/Password:** Use password authentication \(less secure\)
4. Provide the relevant **Username**. This may be the username for the user account on the remote server or another username. For example, if you want to SSH into an AWS EC2 instance, the username would be `ec2-user`.
**CODE REPO CONNECTORS**
If this SSH key secret is for a [code repo connector](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md), the **Username** must be `git`.
5. In **Select or create a SSH Key**, create or select an [Encrypted File Secret](../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md) that contains the relevant SSH Key file.
To update an SSH key, you must create a new encrypted file secret. You cannot edit existing encrypted file secrets.
6. \(Optional\) Enter the [SSH Key Passphrase](https://www.ssh.com/ssh/passphrase) if your key requires one. Most SSH keys do not require passphrases. Passphrases are stored as Harness [Encrypted Text Secrets](../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md).
7. For **SSH Port**, leave the default port **22** or enter a different port, if needed, and then select **Save and Continue**.
8. Enter the **Host Name** of the remote server you want to SSH into. For example, if it is an AWS EC2 instance, it might be something like `ec2-76-939-110-125.us-west-1.compute.amazonaws.com`.
9. Select **Test Connection**.
If the test is unsuccessful, you might see an error stating that no Harness Delegate could reach the host, or that a credential is invalid. Make sure that your settings are correct and that a Harness Delegate is able to connect to the server.
When the test succeeds, select **Submit** to save the SSH credential.

| [Previous Add and reference file secrets](../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md) | [Next Add and reference text secrets](../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

SSH credentials provide secure authentication to remote servers and Git repositories. You can use SSH credentials in Harness pipelines and connectors without exposing private keys.