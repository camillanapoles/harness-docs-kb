---
title: "manage-public-keys"
path: /harness-ai/use-harness-platform/authentication/manage-public-keys.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will know how to:
- Generate a GPG or SSH key pair on your local machine.
- Add a GPG or SSH public key to your Harness user profile.
- Delete a key from your profile when it is no longer needed.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you manage GPG and SSH public keys, ensure you have the following:
- **Harness account**: An active Harness account. Go to [Onboarding guide](../../../harness-ai/new-to-harness-platform/get-started.md) to set up your account.
- **GPG tools \(for GPG keys\)**: GPG command-line tools installed on your machine.
- **SSH client \(for SSH keys\)**: An SSH client installed on your machine.
* * *

### Generate a new GPG keyDirect link to heading(generate-a-new-gpg-key)

Before you upload a GPG public key to Harness, generate a GPG key pair on your local machine.

#### Step 1: Install GPGDirect link to heading(step-1-install-gpg)

Download and install the GPG command-line tools for your operating system:
- **macOS**: `brew install gnupg`
- **Windows**: Download [Gpg4win](https://www.gpg4win.org/).
- **Linux**: GPG is usually pre-installed. If not, use your package manager \(for example, `sudo apt install gnupg`\).

#### Step 2: Generate the key pairDirect link to heading(step-2-generate-the-key-pair)

Open a terminal and run:

When prompted, provide the following:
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
* * *

### Add a GPG public key to HarnessDirect link to heading(add-a-gpg-public-key-to-harness)

To add your GPG public key to your Harness profile:
1. In Harness, select your avatar in the bottom-left corner to open your **User Profile**.
2. Under **My Public Keys**, locate the **GPG Keys** section.
3. Select **\+ GPG Key**.
4. In the **Add new GPG key** dialog, fill in the following fields:
  - **Name** \(required\): A descriptive name for the key.
  - **Id:** An identifier for the key \(auto-generated from the name, editable\).
  - **Description** \(optional\): A note about the key purpose.
  - **Tags** \(optional\): Key-value pairs for organization.
  - **Public Key** \(required\): Paste the full PGP public key block you exported earlier.
5. Click **Save**.

Harness confirms the key and adds it to your GPG Keys list, showing the key name and fingerprint.

You can now use your GPG key to sign commits. Harness verifies the signature against this public key and marks signed commits as **Verified**, giving your team confidence that the commit is authentic and has not been tampered with.
* * *

### Delete a GPG keyDirect link to heading(delete-a-gpg-key)

To delete a GPG key from your profile:
1. Go to your **User Profile** and locate the GPG key under **My Public Keys**.
2. Select **More Options** \(⋮\) on the key card.
3. Click **Delete**.
4. Confirm the deletion in the dialog.
* * *

### Generate a new SSH keyDirect link to heading(generate-a-new-ssh-key)

Before you upload an SSH public key to Harness, generate an SSH key pair on your local machine.

#### Step 1: Generate the key pairDirect link to heading(step-1-generate-the-key-pair)

Replace `your_email@example.com` with the email address associated with your Harness account.

**ED25519 NOT SUPPORTED?**

If your system does not support Ed25519, use RSA instead:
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
* * *

### Add an SSH public key to HarnessDirect link to heading(add-an-ssh-public-key-to-harness)

To add your SSH public key to your Harness profile:
1. In Harness, select your avatar in the bottom-left corner to open your **User Profile**.
2. Under **My Public Keys**, locate the **SSH Keys** section.
3. Select **\+ SSH Key**.
4. In the **New SSH Key** dialog, fill in the following fields:
  - **Name** \(required\): A descriptive name for the key.
  - **Id:** An identifier for the key \(auto-generated from the name, editable\).
  - **Description** \(optional\): A note about the key purpose.
  - **Tags** \(optional\): Key-value pairs for organization.
  - **Public Key** \(required\): Paste the SSH public key you copied in .
5. Click **Save**.

Harness confirms the key and adds it to your SSH Keys list with its fingerprint.

You can now use your SSH key to sign commits. Harness verifies the signature against this public key and marks signed commits as **Verified**, confirming the commit came from you and has not been altered.
* * *

### Delete an SSH keyDirect link to heading(delete-an-ssh-key)

To delete an SSH key from your profile:
1. Go to your **User Profile** and locate the SSH key under **My Public Keys**.
2. Select **More Options** \(⋮\) on the key card.
3. Click **Delete**.
4. Confirm the deletion in the dialog.
* * *

### Next stepsDirect link to heading(next-steps)

Continue with the following related topics:
- : Use your GPG or SSH keys to sign commits in Harness Code Repository.
- [Two-factor authentication](../../../harness-ai/use-harness-platform/authentication/two-factor-authentication.md): Add a second verification step to your Harness login.

| [Previous Switch account](../../../harness-ai/use-harness-platform/authentication/switch-account.md) | [Next Organizations & Projects](../../../harness-ai/use-harness-platform/organizations-and-projects.md) |

Last updated 1 month ago

Was this helpful?
```bash
gpg --full-generate-key
```
```bash
gpg --list-secret-keys --keyid-format=long
```
```bash
gpg --armor --export <YOUR_KEY_ID>
```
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

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When you add a GNU Privacy Guard \(GPG\) or Secure Shell \(SSH\) public key to your Harness user profile, Harness uses it to verify that actions like actually come from you. This gives your team confidence that commits are authentic and untampered.