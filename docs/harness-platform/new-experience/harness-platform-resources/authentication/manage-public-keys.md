---
title: "manage-public-keys"
path: /harness-platform/new-experience/harness-platform-resources/authentication/manage-public-keys.md
depth: 4
in_degree: 4
out_degree: 5
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will know how to:
- Generate an SSH or GPG key pair on your local machine.
- Add an SSH or GPG public key to your Harness user profile.
- Delete a key from your profile when it is no longer needed.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you manage SSH and GPG public keys, ensure you have the following:
- **Harness account**: An active Harness account. For instructions on setting one up, see the [Onboarding guide](../../../../harness-platform/new-to-harness-platform/get-started.md).
- **SSH client \(for SSH keys\)**: An SSH client installed on your machine.
- **GPG tools \(for GPG keys\)**: GPG command-line tools installed on your machine.
* * *

### Generate a key pair and add it to HarnessDirect link to heading(generate-a-key-pair-and-add-it-to-harness)

Use the **SSH Key** tab unless you have a specific reason to use GPG.

#### Step 1: Generate the key pairDirect link to heading(step-1-generate-the-key-pair)

Open a terminal and run:

Replace `your_email@example.com` with the email address associated with your Harness account.

**ED25519 NOT SUPPORTED?**

If your system does not support Ed25519, use RSA instead:

When prompted, provide the following:
1. **File location:** Press **Enter** to accept the default \(`~/.ssh/id_ed25519`\).
2. **Passphrase:** Enter a secure passphrase \(recommended\) or press **Enter** for no passphrase.

#### Step 2: Start the SSH agentDirect link to heading(step-2-start-the-ssh-agent)

#### Step 3: Add the key to the SSH agentDirect link to heading(step-3-add-the-key-to-the-ssh-agent)

**macOS:**

Open or create the `~/.ssh/config` file and add the following lines:

This appends the config lines to the file \(and creates it if it does not exist\).

Then add the key:

**Linux:**

**Windows \(Git Bash\):**

#### Step 4: Copy the public keyDirect link to heading(step-4-copy-the-public-key)

Alternatively, open the file and copy its contents manually:

#### Step 5: Add the public key to HarnessDirect link to heading(step-5-add-the-public-key-to-harness)
1. In Harness, select your avatar to open your **User Profile**.
2. Select the **Public keys** tab.
3. Add a key. If you have no keys yet, the tab shows **No public keys yet** with an **Add a public key to get started** prompt.
4. In the **Public Key** panel, fill in the following fields:
  - **Name** \(required\): A descriptive name for the key. Harness suggests a name and derives an **Id** from it. To change the identifier, select the edit icon next to **Id**.
  - **Key type** \(required\): Select **SSH**.
  - **Public Key** \(required\): Paste the contents of your `.pub` file.
  - **Metadata** \(optional\): Expand this section to add a description or tags.
5. Select **Save**.

Harness confirms the key and adds it to your **Public keys** list with its fingerprint.

You can now use the key to sign commits. Harness verifies the signature against this public key and marks signed commits as **Verified**, confirming the commit came from you and has not been altered.

If **SSH** is not available as a **Key type**, the `CODE_SSH_ENABLED` feature flag is off for your account. Contact [Harness Support](mailto:support@harness.io) to enable it.

#### Step 1: Install GPGDirect link to heading(step-1-install-gpg)

Download and install the GPG command-line tools for your operating system:
- **macOS**: `brew install gnupg`
- **Windows**: Download [Gpg4win](https://www.gpg4win.org/).
- **Linux**: GPG is usually pre-installed. If not, use your package manager \(for example, `sudo apt install gnupg`\).

#### Step 2: Generate the key pairDirect link to heading(step-2-generate-the-key-pair)
1. **Key type**: Select **RSA and RSA**.
2. **Keysize**: Enter `4096` for maximum security.
3. **Expiration**: Press **Enter** for no expiration, or specify an expiration period.
4. **Confirm** your selections.
5. **User ID:** Enter your real name and the email address associated with your Harness account.
6. **Passphrase**: Enter a secure passphrase.

#### Step 3: Find your key IDDirect link to heading(step-3-find-your-key-id)

List your GPG secret keys:

In the output, find the `sec` line. The key ID follows the algorithm and key size. For example, in `sec rsa4096/3AA5C34371567BD2`, the key ID is `3AA5C34371567BD2`.

#### Step 4: Export the public keyDirect link to heading(step-4-export-the-public-key)

Export your public key in ASCII armor format:

Copy the entire output, including the `-----BEGIN PGP PUBLIC KEY BLOCK-----` and `-----END PGP PUBLIC KEY BLOCK-----` lines.

#### Step 5: Add the public key to HarnessDirect link to heading(step-5-add-the-public-key-to-harness-1)
1. In Harness, select your avatar to open your **User Profile**.
2. Select the **Public keys** tab.
3. Add a key. If you have no keys yet, the tab shows **No public keys yet** with an **Add a public key to get started** prompt.
4. In the **Public Key** panel, fill in the following fields:
  - **Name** \(required\): A descriptive name for the key. Harness suggests a name and derives an **Id** from it. To change the identifier, select the edit icon next to **Id**.
  - **Key type** \(required\): Select **GPG**.
  - **Public Key** \(required\): Paste the full block you exported, beginning with `-----BEGIN PGP PUBLIC KEY BLOCK-----`.
  - **Metadata** \(optional\): Expand this section to add a description or tags.
5. Select **Save**.

Harness confirms the key and adds it to your **Public keys** list, showing the key name and fingerprint.

You can now use the key to sign commits. Harness verifies the signature against this public key and marks signed commits as **Verified**, giving your team confidence that the commit is authentic and has not been tampered with.
* * *

### Delete a public keyDirect link to heading(delete-a-public-key)

Deleting a key stops Harness from verifying new signatures against it. Commits that were already verified with the key keep their **Verified** status.
1. Open your **User Profile** and select the **Public keys** tab.
2. Locate the key you want to remove.
3. Select **More Options** \(⋮\) on the key card.
4. Select **Delete**.
5. Confirm the deletion in the dialog.
* * *

### Next stepsDirect link to heading(next-steps)
- [Sign commits](../../../../code-repository/use-harness-code/collaborate-and-develop/signing-commits.md): Use your SSH or GPG keys to sign commits in Harness Code Repository.
- [Two-factor authentication](../../../../harness-platform/new-experience/harness-platform-resources/authentication/two-factor-authentication.md): Add a second verification step to your Harness login.

| [Previous Advanced SAML configuration](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-saml/advanced-saml-configuration.md) | [Next Single Sign-On \(SSO\) with LDAP](../../../../harness-platform/new-experience/harness-platform-resources/authentication/single-sign-on-sso-with-ldap.md) |

Last updated 1 month ago

Was this helpful?
```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```
```bash
ssh-keygen -t rsa -b 4096 -C "your_email@example.com"
```
```bash
eval "$(ssh-agent -s)"
```
```
cat >> ~/.ssh/config << 'EOF'
Host *
 AddKeysToAgent yes
 UseKeychain yes
 IdentityFile ~/.ssh/id_ed25519
EOF
```
```bash
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```
```
ssh-add ~/.ssh/id_ed25519
```
```
pbcopy < ~/.ssh/id_ed25519.pub
```
```bash
xclip -selection clipboard < ~/.ssh/id_ed25519.pub
```
```
clip < ~/.ssh/id_ed25519.pub
```
```
cat ~/.ssh/id_ed25519.pub
```
```bash
gpg --full-generate-key
```
```bash
gpg --list-secret-keys --keyid-format=long
```
```bash
gpg --armor --export <YOUR_KEY_ID>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When you add a Secure Shell \(SSH\) or GNU Privacy Guard \(GPG\) public key to your Harness user profile, Harness uses it to verify that actions like [signing commits](../../../../code-repository/use-harness-code/collaborate-and-develop/signing-commits.md) actually come from you. This gives your team confidence that commits are authentic and untampered.

Harness recommends SSH keys. Most developers already have an SSH key pair and an SSH agent set up, so there is nothing extra to install. Choose GPG if your organization requires OpenPGP signatures, or if you need key expiration and revocation, which SSH keys do not support.