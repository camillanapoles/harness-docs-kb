---
title: "ci-cloud-windows-vm-image-updates-for-emudhra"
path: /harness-ai/knowledge-base-and-faqs/articles/ci-cloud-windows-vm-image-updates-for-emudhra.md
depth: 3
in_degree: 3
out_degree: 4
images_b64: 0
---
## Windows Server 2025 v20261031: emSign/eMudhra CA distrust and tool updatesDirect link to heading(windows-server-2025-v20261031-emsign-emudhra-ca-distrust-and-tool-updates)

**Image:** Windows Server 2025 \(build 10.0.26100\), amd64. Pipelines get it through `imageName: windows-2025`. Image name: `byoi-hosted-vm-windows25-v20261031`.

### WhyDirect link to heading(why)

Private keys belonging to eMudhra intermediate CAs were compromised. Microsoft added the affected intermediate certificates to the Windows Disallowed list. Tools that use the Windows verifier \(Schannel and CryptoAPI\), including .NET, Windows PowerShell, PowerShell 7, `curl.exe`, Go and Git with the Windows backend, use that block. Tools that use separate CA bundles or Java keystores need additional trust-store changes. See [Microsoft's incident response](https://www.microsoft.com/en-us/msrc/blog/2026/10/microsoft-response-to-compromised-emudhra-certificate-authority-keys) for the distinction between blocking intermediates and removing trust in roots.

The image was tested against hosts that serve the compromised chains \(an emSign chain and a chain cross-signed through AAA Certificate Services\), with no CA variables set. All of these clients reject both chains and still connect to normal HTTPS sites: Windows PowerShell 5.1, PowerShell 7, `curl.exe`, Git \(default, Schannel and OpenSSL backends\), OpenSSL, every toolcache Python and Miniconda with certifi and pip, Node.js, every Java JDK, every Go version, Ruby, the AWS, Azure, Google Cloud and AWS SAM CLIs, cargo and the Docker CLI. Tools that install themselves were tested too: a fresh venv with requests and certifi from PyPI, pip download, and `npm`. The sanity pipeline finished with 153 checks OK, 1 warning, and 0 failures. The CLI probe and the advisory follow-up finished with 0 failures.

### Breaking changesDirect link to heading(breaking-changes)

Change

Before

After

What to do

Machine-wide CA settings

none

Tools continue using the Windows store or their own cleaned CA bundles. Existing `pip.ini`, `.aws\config` and `NODE_OPTIONS` settings are preserved. Adding a private CA to `LocalMachine\Root` affects tools that use the Windows store; tools with separate CA bundles need that CA in their configured bundle. The image's `C:\ProgramData\CA-Bundle\cacert.pem` is a build-time snapshot and does not include CAs added at run time.

Docker Engine and CLI

28.4.0

**29.9.2**

Major version upgrade. Check scripts that depend on 28.x behavior.

Docker Compose

**5.6.1**

Major version upgrade. Check `docker compose` files and scripts that depend on 2.x behavior.

Superseded patch versions removed from the toolcache

Python 3.13.15 and 3.14.7, Node.js 22.23.2 and 24.19.0, Go 1.25.13 and 1.26.6

Replaced by the new patch versions below

A pipeline that pins an exact old patch version will download it at run time. Pin the minor version \(`3.13`, `22`, `1.26`\) instead.

Roots removed from the Windows store

present

**removed**

Seven roots are gone from the Windows root store: emSign ECC Root CA - G3, emSign Root TLS CA - G3, emSign Root CS CA - G3, emSign Root Client Auth CA - G3, emSign Root SMIME CA - G3, emSign Root TSA CA - G3, and Sectigo's AAA Certificate Services. A site whose certificate chains only to one of these will fail verification.

The default Python and Go versions are unchanged: `python` is 3.12.10 and `go` is 1.24.13. The default Node.js major version remains 22, with a patch update from 22.23.2 to 22.23.4.

### Certificate storesDirect link to heading(certificate-stores)

Component

Windows root store \(`LocalMachine\Root` and `AuthRoot`\)

Refreshed from Windows Update, then the 7 roots above removed

Windows `LocalMachine\Disallowed`

All 16 advisory intermediates added. Their SHA-256 values are checked during the build

Windows `LocalMachine\CA`

Advisory intermediates removed

Clean CA bundle `C:\ProgramData\CA-Bundle\cacert.pem`

New. Built from the cleaned Windows store during the image build. No machine-wide variable points to it. Set one in a step if a tool needs a PEM file. It does not include CAs added later at run time

Bundled certificate files: Python certifi and pip, Git, Ruby, Perl, AWS CLI, AWS SAM CLI, Azure CLI, Google Cloud CLI, Miniconda

Affected roots removed in place. Tool versions unchanged unless listed below

Java `cacerts` in every JDK

Affected roots deleted. JDK versions unchanged

CA bundles inside archives \(pip `ensurepip` wheels, JDK zips\)

Rewritten without the affected roots

pip in every toolcache Python

Upgraded to **26.2.2** \(Python 3.10 to 3.12 bundled an older pip\)

EmSign C1 and C3 roots are not part of the compromise and are **not** removed on Windows. Linux removes them to match Mozilla NSS.

### Languages and runtimesDirect link to heading(languages-and-runtimes)

Tool

Python 3.13

3.13.15

**3.13.17**

Python 3.14

3.14.7

**3.14.10**

Python 3.10, 3.11, 3.12

3.10.11, 3.11.9, 3.12.10

Unchanged. These are the newest releases with Windows binaries

Node.js 22 \(toolcache and the default `node`\)

22.23.2

**22.23.4**

Node.js 24

24.19.0

**24.22.2**

Go 1.24

1.24.13

Unchanged. Already the newest

Go 1.25

1.25.13

**1.25.14**

Go 1.26

1.26.6

**1.26.10**

Miniconda \(conda\)

26.5.3

**26.7.3**

rustup

1.29.0

**1.29.2**

Java, Ruby, .NET and PowerShell 7 keep their versions. Their trust is fixed through the certificate store changes above.

### Developer toolsDirect link to heading(developer-tools)

Git for Windows

2.55.0.windows.4

**2.56.0.windows.4**

GitHub CLI

2.97.0

**2.103.3**

Tailscale

1.102.2

**1.104.4** \(1.104.2 and later carry the eMudhra fix. 1.104.4 also fixes TS-2026-015\)

The AWS CLI \(2.36.25\), Azure CLI \(2.89.1\), Google Cloud CLI \(580.0.0\) and AWS SAM CLI \(1.165.0\) were checked on this image. Their bundled certificate files are clean and their versions are unchanged by this release.

### Known limitsDirect link to heading(known-limits)

Item

Why

Chrome, Edge and browser-based TLS tests

Browsers and their drivers were not updated in this release. Cleaning the Windows store and tool CA bundles does not update browser-managed trust lists or revocation data. Apply the browser vendor's trust and component updates before relying on browser-based TLS tests.

Windows cumulative updates

This release changes the trust stores and the tools above. It does not apply new Windows cumulative updates.

`DisableRootAutoUpdate` stays at 1

The root list is frozen on purpose. It is refreshed once during the image build.

Python 3.10, 3.11, 3.12 and 3.13 versions

The advisory lists 3.11.18, 3.12.16 and 3.13.18 as fixed, but they are source-only releases with no Windows installer, and 3.10 has no fixed release. These lines keep 3.10.11, 3.11.9, 3.12.10 and 3.13.17. They rely on the certificate store changes, pip 26.2.2 and the cleaned certifi files, and reject both compromised chains in testing.

Miniconda \(conda\) 26.7.3

The advisory lists conda 26.9.4 as fixed. The bundled certificate files of conda 26.7.3 were cleaned, and it rejects both compromised chains in testing.

Tools a step installs itself

An old certifi, pip, Node.js or other tool installed by a pipeline brings its own root list, which this image does not change. Use current versions.
* * *

## Windows Server 2022 v20261030: emSign/eMudhra CA distrust and tool updatesDirect link to heading(windows-server-2022-v20261030-emsign-emudhra-ca-distrust-and-tool-updates)

**Image:** Windows Server 2022 \(build 10.0.20348\), amd64. Pipelines get it through `imageName: windows-2022`. Image name: `byoi-hosted-vm-windows22-v20261030` \(software report version 20261030.1.0\).

This release patches the existing Windows Server 2022 image, built in October 2023, in place. Many tools on it were two to three years old, so the version jumps are larger than on Windows Server 2025, and language versions with no fixed release were removed. Read **Breaking changes** before upgrading.

### WhyDirect link to heading(why-1)

The reason is the same as for Windows Server 2025 above. Tools that use the Windows verifier \(Schannel and CryptoAPI\) are protected by the Disallowed list and the cleaned root store. Tools that read their own certificate files or Java keystores were not protected, and this release fixes them.

The image was tested against hosts that serve the compromised chains \(an emSign chain and a chain cross-signed through AAA Certificate Services\), with no CA variables set. All of these clients reject both chains and still connect to normal HTTPS sites: Windows PowerShell 5.1, PowerShell 7, `curl.exe`, Git \(default, Schannel and OpenSSL backends\), the Git, standalone and Strawberry OpenSSL builds, every toolcache Python \(x64 and x86\), PyPy, Miniconda and the Visual Studio Python with `certifi` and `pip`, Node.js, every Java JDK, every Go version, Ruby, Strawberry Perl, the AWS, Azure, Google Cloud and AWS SAM CLIs and their bundled Python, cargo and the Docker CLI. Tools that install themselves were tested too: a fresh venv with requests and certifi from PyPI, pip download, `npm`, `gem`, Maven, `go get`, NuGet and `conda search`. The sanity pipeline finished with 190 checks OK, 0 warnings and 0 failures. The Azure DevOps extension check finished with 0 failures.

### Breaking changesDirect link to heading(breaking-changes-1)

Tools continue using the Windows store or their own cleaned CA bundles. Existing `pip.ini`, `.aws\config` and `NODE_OPTIONS` settings are preserved. Adding a private CA to `LocalMachine\Root` affects tools that use the Windows store; tools with separate CA bundles need that CA in their configured bundle. The image's `C:\ProgramData\CA-Bundle\cacert.pem` is a build-time snapshot and does not include CAs added at run time. The standalone OpenSSL \(`C:\Program Files\OpenSSL`\) and Strawberry's `openssl.exe` still have no default CA file. Pass `-CAfile C:\ProgramData\CA-Bundle\cacert.pem` or set `SSL_CERT_FILE` in the step.

Default `python`, `node`, `go` and `ruby`

Python 3.9.13, Node.js 18.18.2, Go 1.20.10, Ruby 3.0.6

**Python 3.12.10, Node.js 22.23.4, Go 1.26.10, Ruby 3.3.13**

Scripts that call these tools without selecting a version now get the new defaults. Select the version you need in the step if a script depends on the old one.

Python removed from the toolcache \(x64 and x86\)

3.7.9, 3.8.10, 3.9.13, 3.10.11

These lines are end of life or have no fixed release. A pipeline that needs one of them must install it at run time. Move to Python 3.11 or later.

PyPy removed from the toolcache

2.7.18, 3.7.13, 3.8.16, 3.9.18

PyPy 3.10.13 stays. Move to PyPy 3.10.

Node.js removed from the toolcache

14.21.3, 16.20.2, 18.18.2, 20.8.1

Only Node.js 22 and 24 have fixed releases. Move to Node.js 22 or 24.

Go removed from the toolcache

1.19.13, 1.20.10, 1.21.3

The `GOROOT_1_19_X64`, `GOROOT_1_20_X64` and `GOROOT_1_21_X64` variables are gone too. Move to Go 1.26 or 1.27.

Ruby removed from the toolcache

2.7.8, 3.0.6, 3.1.4

Move to Ruby 3.3 or 3.4.

Python 3.11.6 and 3.12.0

Replaced by 3.11.9 and 3.12.10

A pipeline that pins an exact old patch version will download it at run time. Pin the minor version \(`3.11`, `3.12`\) instead.

24.0.6

Major version upgrade. Check scripts that depend on 24.x behavior.

Docker Compose v2 plugin

not installed

`docker compose` now works. The older Chocolatey `docker-compose` \(v1\) is still on the image.

Azure CLI and the `azure-devops` extension

2.53.0, extension 0.26.0

**2.91.0, extension 1.0.10**

Large upgrade. Check scripts that parse `az` output or depend on removed commands.

Google Cloud Tools for PowerShell \(`GoogleCloud` module\)

installed with Google Cloud CLI 450.0.0

Google deprecated this module on January 14, 2026, and the Google Cloud CLI update uninstalls it. `Import-Module GoogleCloud` and its cmdlets, such as `Get-GcsBucket`, no longer work. Use the Google Cloud CLI \(`gcloud`, `gsutil` and `bq`\) from PowerShell instead. It is on the image and on `PATH`.

Chrome, Edge, Firefox and their drivers

118

**156, 156, 159**

Check browser tests that depend on version 118 behavior.

emSign ECC Root CA - G3 present

None of the seven roots \(emSign ECC Root CA - G3, emSign Root TLS CA - G3, emSign Root CS CA - G3, emSign Root Client Auth CA - G3, emSign Root SMIME CA - G3, emSign Root TSA CA - G3, and Sectigo's AAA Certificate Services\) is in the Windows root store. A site whose certificate chains only to one of these will fail verification.

### Certificate storesDirect link to heading(certificate-stores-1)

All 16 advisory intermediates added. Their SHA-256 values are checked during the build. `EnableDisallowedCertAutoUpdate` is set to 1 so the list keeps updating

New, with 559 certificates. Built from the cleaned Windows store during the image build. No machine-wide variable points to it. Set one in a step if a tool needs a PEM file. It does not include CAs added later at run time

Bundled certificate files: Python certifi and pip, Git, Ruby, Perl, AWS CLI, AWS SAM CLI, Azure CLI, Google Cloud CLI, Miniconda, MSYS2, Rtools, R, Julia, .NET and NuGet, Visual Studio, pgAdmin, Android SDK

Java `cacerts` in every JDK, including the JDK embedded in Bazel

CA bundles inside archives \(pip `ensurepip` and virtualenv wheels\)

4167 archives scanned, 12 rewritten without the affected roots

pip in every toolcache Python \(x64 and x86\) and PyPy

Upgraded to **26.2.2**

Miniconda package cache \(`C:\Miniconda\pkgs`\)

Cleaned with `conda clean`, so no old package archives are left

### Languages and runtimesDirect link to heading(languages-and-runtimes-1)

Python 3.11 \(x64 and x86\)

3.11.6

**3.11.9**

Python 3.12 \(x64 and x86\)

3.12.0

**3.12.10** \(default\)

Python 3.13, 3.14, 3.15 \(x64 and x86\)

**3.13.17, 3.14.10, 3.15.2**

PyPy 3.10

3.10.13

Unchanged. pip upgraded

Node.js \(toolcache\)

**22.23.4, 24.22.2**

Node.js \(default `node`\)

18.18.2

Go

**1.26.10** \(default\), **1.27.3**

Ruby

**3.3.13** \(default\), **3.4.12**

23.5.2

**26.9.4**

1.26.0

Java 8, 11 and 17, .NET, PowerShell 7 and the Rust toolchain keep their versions. Their trust is fixed through the certificate store changes above.

### Developer toolsDirect link to heading(developer-tools-1)

2.42.0.windows.2

2.37.0

Bazel

9.3.1

Unchanged. Already a fixed version

pipx

1.2.1, on Python 3.9.13

**1.18.11**, on the default Python 3.12.10

yamllint \(installed with pipx\)

1.32.0

**1.38.0**

### Cloud CLIsDirect link to heading(cloud-clis)

Azure CLI

2.53.0

**2.91.0**

Azure CLI `azure-devops` extension

0.26.0

**1.0.10** \(0.26.0 does not load on the new Azure CLI\)

AWS CLI v2

2.13.26

**2.39.3**

AWS SAM CLI

1.98.0

**1.171.0**

Google Cloud CLI

450.0.0

**591.0.0**. Cloud Tools for PowerShell is removed, see **Breaking changes**

### BrowsersDirect link to heading(browsers)

Browser

Google Chrome and `chromedriver`

118.0.5993.89

**156.0.8078.80**

Microsoft Edge and `msedgedriver`

118.0.2088.46

**156.0.4314.58**

Mozilla Firefox

118.0.2

**159.0**, `geckodriver` 0.37.1

### Known limitsDirect link to heading(known-limits-1)

This release changes the trust stores and the tools above. It does not apply new Windows cumulative updates, so the OS stays at its October 2023 patch level.

Python 3.11, 3.12 and 3.13 versions

The advisory lists 3.11.18, 3.12.16 and 3.13.18 as fixed, but they are source-only releases with no Windows installer. These lines keep 3.11.9, 3.12.10 and 3.13.17. They rely on the certificate store changes, pip 26.2.2 and the cleaned certifi files, and reject both compromised chains in testing.

Java 8, 11 and 17

The JDKs are the 2023 builds. Their `cacerts` files were cleaned, and every JDK rejects both compromised chains in testing.

.NET 7 SDK, OpenSSL 1.1.1w and the Rust 1.73 toolchain

These are end of life but not part of the advisory, so they were not upgraded. Their certificate files were cleaned where they have them.

Leftover `PATH` and `PSModulePath` entries

`PATH` still lists `C:\Program Files (x86)\GitHub CLI`, and `PSModulePath` still lists the Google Cloud CLI PowerShell folder. Both folders are gone after the updates. They are harmless, because `gh` runs from its new location and PowerShell skips missing module folders. They will be cleaned in a later build.

Browsers do not update themselves

Browser auto-update is turned off, as on the previous image and the upstream images, so Chrome, Edge and Firefox stay at the versions listed above until the next image.

Rust and `nbgv` in CI steps

CI steps run as `SYSTEM`. Rust \(`cargo`, `rustc`, `rustup`\) and `nbgv` are only on the `PATH` of the default user profile, so a step does not find them by name. To use Rust, set `CARGO_HOME=C:\Users\Default.cargo` and `RUSTUP_HOME=C:\Users\Default.rustup` in the step and add `C:\Users\Default.cargo\bin` to `PATH`. This is the same as on the previous image.

## ReferencesDirect link to heading(references)
- [Windows Server 2025 software report](https://github.com/wings-software/harness-docs/blob/main/harness-cloud/Windows2025-Readme.md)
- [Windows Server 2022 software report](https://github.com/wings-software/harness-docs/blob/main/harness-cloud/Windows2022-Readme.md)
- [Microsoft's response to the compromised eMudhra intermediate CA keys](https://www.microsoft.com/en-us/msrc/blog/2026/10/microsoft-response-to-compromised-emudhra-certificate-authority-keys)
- [Google Cloud Tools deprecations](https://docs.cloud.google.com/tools/deprecations)

| [Previous CI Cloud macOS VM image updates for eMudhra](../../../harness-ai/knowledge-base-and-faqs/articles/ci-cloud-macos-vm-image-updates-for-emudhra.md) | [Next Cross-namespace access for Harness Delegates](../../../harness-ai/knowledge-base-and-faqs/articles/cross-ns-delegate.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page describes the Harness Cloud Windows image updates that mitigate the compromise of eMudhra intermediate certificate authority \(CA\) private keys.

Go to [CI Cloud Linux VM image updates for eMudhra](../../../harness-ai/knowledge-base-and-faqs/articles/ci-cloud-vm-image-updates-for-emudhra.md) to review the Linux image changes.

Go to [CI Cloud macOS VM image updates for eMudhra](../../../harness-ai/knowledge-base-and-faqs/articles/ci-cloud-macos-vm-image-updates-for-emudhra.md) to review the macOS image changes.

Check the **Breaking changes** section of each release before upgrading pipelines that depend on a specific tool version or on the machine certificate settings.

For image labels and complete software inventories, see [Harness Cloud VM images](../../../harness-ai/use-harness-platform/references/harness-cloud-vm-images.md). These changes apply to the tools and certificate stores included in the images. Tools, containers, or CA bundles installed or restored by your pipeline must be updated separately.