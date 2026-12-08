---
title: "ci-cloud-macos-vm-image-updates-for-emudhra"
path: /harness-ai/knowledge-base-and-faqs/articles/ci-cloud-macos-vm-image-updates-for-emudhra.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
## macOS Sequoia 28102026: emSign/eMudhra CA distrust and tool updatesDirect link to heading(macos-sequoia-28102026-emsign-emudhra-ca-distrust-and-tool-updates)

**Image:** macOS 15.6.1 Sequoia, arm64, with Xcode 16.3, 16.4 \(default\), 26.0.1, 26.1.1, 26.2, 26.3, 26.4.1 and 26.5. Pipelines get it through `imageName: macos_sequoia`. Image tag: `sequoia_15.6.1_xcodes_pc_16.4_default_16.3_26.0_26.1_26.2_26.3_26.4_26.5_28102026`.

### WhyDirect link to heading(why)

Private keys belonging to eMudhra intermediate CAs were compromised. Apple blocks the affected certificates in applications that use its networking and security frameworks. Tools that use separate CA bundles or Java keystores need additional trust-store changes. See [Apple's incident advisory](https://support.apple.com/en-us/149555) for the distinction between Apple's verifier and file-based certificate stores.

The image removes emSign ECC Root CA - G3 and AAA Certificate Services to block chains through the compromised eMudhra intermediate CAs. Apple signed files are not edited, so every Xcode keeps a valid signature.

The image was tested against hosts that serve the compromised chains. All of these clients reject both chains and still connect to normal HTTPS sites: system and Homebrew curl, git, openssl, wget, aria2c, every Python and certifi, Xcode pip, 6 Rubies, 2 Node.js versions, 5 JDKs, the AWS and Azure CLIs, and cargo. All 8 Xcodes still build \(clang, swiftc, SwiftPM, xcodebuild\), and iPhone, iPad, Apple TV, Apple Watch and Apple Vision Pro simulators boot and run an app.

### Breaking changesDirect link to heading(breaking-changes)

Tools that rely only on the cleaned CA bundle may reject legitimate HTTPS connections if the certificate chain depends on emSign ECC Root CA - G3 or AAA Certificate Services, even through an unaffected intermediate CA. Update affected endpoints to use a certificate chain to a trusted root.

Change

Before

After

What to do

Node.js 18 and 20 removed from the toolcache and Homebrew

18.20.8, 20.19.5

**removed**

They are end of life and have no fixed release. Select a patched Node.js 22 release. Installing an older version at run time can restore the affected trust store.

Node.js 22 in the toolcache

22.19.0

**22.23.4**

Pin `22`, not `22.19.0`. The default `node` \(Homebrew node@22 22.19.0\) is unchanged.

Chrome for Testing and ChromeDriver

140.0.7339.185

**156.0.8078.47**

Now matches Google Chrome 156. Tests that pin ChromeDriver 140 must update.

Browsers

Chrome 140.0.7339.186, Edge 140.0.3485.81, Firefox 143.0.1

Chrome **156.0.8078.48**, Edge **156.0.4314.50**, Firefox **159.0**

Check browser tests that depend on a browser version. The bundled Edge WebDriver remains **140.0.3485.81** and is incompatible with Edge 156. Install a driver matching **156.0.4314** and configure your tests to use it, or use a driver manager to obtain a compatible version.

New system pip config `/Library/Application Support/pip/pip.conf`

none

`cert = /etc/ssl/cert.pem`

Sets pip's default CA bundle to the cleaned system bundle. User or environment-specific configuration, `PIP_CERT`, and `pip --cert` can override this setting. Ensure any custom bundle includes the required trust-store updates.

Homebrew `openssl`

OpenSSL 1.1.1w on `PATH` in the previous software report

**OpenSSL 4.1.0**

Review builds and scripts that depend on OpenSSL 1.1 behavior or libraries. See the [Sequoia software report](https://github.com/wings-software/harness-docs/blob/main/harness-cloud/macos-15-xcode-26.5-Readme.md) for the installed version.

Homebrew

4.6.11 in the previous software report

**7.0.11**

Check scripts that install formulas or third-party taps. If Homebrew requires a tap to be trusted, use `brew trust --tap <tap>` for a tap you trust before installing from it.

Azure CLI

2.77.0 in the previous software report

**2.91.0**

Check scripts that parse `az` output or manage the Homebrew `azure-cli` installation.

### Other fixesDirect link to heading(other-fixes)

`/Users/runner` link to `/Users/anka`

missing, so toolcache Ruby 3.1.7, 3.2.9, 3.3.9 and 3.4.6 failed to start \(their paths point to `/Users/runner`\)

**added**, all four Rubies start

Tailscale

1.102.2 standalone binaries

**1.104.2** Homebrew formula, built with Go 1.27.3. Not running and no saved state in the image

### Certificate storesDirect link to heading(certificate-stores)

Component

System bundle `/etc/ssl/cert.pem` \(curl, git, openssl, Perl, Ruby, CocoaPods, fastlane, Homebrew\)

Both roots removed

Homebrew ca-certificates

2025-09-09 → **2026-10-20**, then both roots removed

Apple system trust \(Keychain\)

Apple's block is active in the image, checked during the build

Java cacerts: Temurin 11.0.28, 17.0.16, 21.0.8, Homebrew OpenJDK 21.0.8 and 25, CodeQL and Bazel JDKs

Both roots deleted. JDK versions unchanged

Bundled certificate files: Python certifi and pip \(python.org, Homebrew, toolcache, Android NDK\), AWS CLI and SAM CLI, Azure CLI, Ruby gems, Homebrew portable Ruby, Android emulator, .NET NuGet trust lists

Both roots removed in place. Tool versions unchanged

Xcode and Command Line Tools pip \(Apple signed certifi\)

Not edited, because that breaks Apple's signature. The pip.conf above makes this pip use `/etc/ssl/cert.pem`

Go toolcache 1.22.12, 1.23.12, 1.24.7

Unchanged. On macOS, Go checks certificates through Apple's verifier, which blocks both chains

### Known limitsDirect link to heading(known-limits)

Item

Why

Browser certificate verification

Cleaning the image's CA bundles does not update browser-managed trust lists or revocation data. Apply the browser vendor's trust and component updates before relying on browser-based TLS tests. Microsoft documents Edge's separate trust-list and component updates in its [incident response](https://www.microsoft.com/en-us/msrc/blog/2026/10/microsoft-response-to-compromised-emudhra-certificate-authority-keys).

iOS, tvOS, watchOS and visionOS simulator runtimes still contain both roots

They are Apple signed. Only an Apple runtime update fixes this.

Code that imports `pip._vendor.certifi` from Xcode's Python 3.9 directly

The Apple signed file is kept. pip itself is covered by pip.conf.

## macOS Tahoe 28102026: emSign/eMudhra CA distrust and tool updatesDirect link to heading(macos-tahoe-28102026-emsign-emudhra-ca-distrust-and-tool-updates)

**Image:** macOS 26.5 Tahoe, arm64, Xcode 26.4.1 is the default. Pipelines get it through `imageName: macos-tahoe`. The image tag and installed Xcode versions are:

Image tag

Xcode versions

`tahoe_26.5_xcodes_pc_26.4.1_default_26.3_26.5_27.0.0_27.2.0_Beta_28102026`

26.3, 26.4.1 \(default\), 26.5, 27.0, 27.2 beta

The macOS version, the installed Xcodes and the default Xcode are unchanged.

### Breaking changesDirect link to heading(breaking-changes-1)

Node.js 18 and 20 removed from the toolcache

18.20.8, 20.20.2

They are end of life and have no fixed release. Select a patched Node.js 22 or 24 release. Installing an older version at run time can restore the affected trust store.

Node.js 22 and 24 in the toolcache

22.22.3, 24.15.0

**22.23.4, 24.22.1**

Pin `22` or `24`, not an exact patch. The default `node` \(Homebrew node@22 22.22.3\) is unchanged.

148.0.7778.167

**156.0.8078.73**

Now matches Google Chrome 156. Tests that pin ChromeDriver 148 must update.

Chrome 148.0.7778.168, Edge 148.0.3967.70, Firefox 150.0.3

Chrome **156.0.8078.74**, Edge **156.0.4314.50**, Firefox **159.0**

Check browser tests that depend on a browser version. Edge WebDriver is still 148. Install an Edge WebDriver matching 156.0.4314 and ensure the test process uses that executable, or configure a driver manager to obtain a compatible version.

`openssl` on PATH is 1.1.1w; openssl@3 3.6.2 linked into `/opt/homebrew`

**OpenSSL 4.1.0** is on PATH and linked into `/opt/homebrew/include` and `/opt/homebrew/lib`

openssl@1.1 and openssl@3 are still installed. Builds that need them should use `$(brew --prefix openssl@3)` or `$(brew --prefix openssl@1.1)`.

2.86.0 \(Homebrew formula\)

**2.91.0** \(Homebrew cask\)

Homebrew moved `azure-cli` to a cask. `az` points to the cask.

5.1.12

Homebrew 7 asks for third-party taps to be trusted. Pipelines that install from `aws/tap`, `azure/bicep` or `hashicorp/tap` may need `brew trust --tap <tap>` first, after confirming that they trust the tap.

### Other fixesDirect link to heading(other-fixes-1)

1.102.2 standalone binaries \(27.2 beta image\), not installed \(27.0 image\)

**1.104.4** Homebrew formula, built with Go 1.27.3. Not running and no saved state in the image

### Certificate storesDirect link to heading(certificate-stores-1)

2026-05-14 → **2026-10-20**, then both roots removed

Apple's block is active in the image, checked during the build with both Apple's verifier and PowerShell

Java cacerts: Temurin 11.0.31, 17.0.19, 21.0.11, 25.0.3, Homebrew OpenJDK 25.0.2, CodeQL and Bazel JDKs

Bundled certificate files: Python certifi and pip \(python.org, Homebrew, toolcache\), AWS CLI, Azure CLI, Ruby gems, Node.js

.NET SDK NuGet trust lists \(`trustedroots` in all 10 SDKs, 8.0 to 10.0\)

Both roots removed, so packages signed through the compromised chain fail `dotnet nuget verify`. Packages signed by Microsoft and Sectigo still verify

Go toolcache 1.22.12, 1.23.12, 1.24.13, 1.25.10

### Known limitsDirect link to heading(known-limits-1)

Cleaning the image's CA bundles does not update browser-managed trust lists or revocation data. Apply the browser vendor's trust and component updates before relying on browser-based TLS tests. See [Microsoft's incident response](https://www.microsoft.com/en-us/msrc/blog/2026/10/microsoft-response-to-compromised-emudhra-certificate-authority-keys).

iOS, tvOS, watchOS and visionOS simulator runtimes still unchanged

Code that imports `pip._vendor.certifi` from Xcode's Python directly

## ReferencesDirect link to heading(references)
- [Sequoia software report](https://github.com/wings-software/harness-docs/blob/main/harness-cloud/macos-15-xcode-26.5-Readme.md)
- [Previous Sequoia software report](https://github.com/wings-software/harness-docs/blob/478d825a2a34de777e9b81b45994b032fab5ccab/harness-cloud/macos-15-xcode-26.4-Readme.md)
- [Tahoe software report](https://github.com/wings-software/harness-docs/blob/main/harness-cloud/macos-26-tahoe-27.2.0-Beta-Readme.md)
- [Microsoft Edge WebDriver version requirements](https://learn.microsoft.com/en-us/microsoft-edge/webdriver/)
- [pip configuration precedence](https://pip.pypa.io/en/stable/topics/configuration/)
- [Homebrew command reference](https://docs.brew.sh/Manpage)

| [Previous CI Cloud Linux VM image updates for eMudhra](../../../harness-ai/knowledge-base-and-faqs/articles/ci-cloud-vm-image-updates-for-emudhra.md) | [Next CI Cloud Windows VM image updates for eMudhra](../../../harness-ai/knowledge-base-and-faqs/articles/ci-cloud-windows-vm-image-updates-for-emudhra.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page describes the Harness Cloud macOS image updates that mitigate the compromise of eMudhra intermediate certificate authority \(CA\) private keys.

Go to [CI Cloud Linux VM image updates for eMudhra](../../../harness-ai/knowledge-base-and-faqs/articles/ci-cloud-vm-image-updates-for-emudhra.md) to review the Linux image changes.

Go to [CI Cloud Windows VM image updates for eMudhra](../../../harness-ai/knowledge-base-and-faqs/articles/ci-cloud-windows-vm-image-updates-for-emudhra.md) to review the Windows image changes.

Check the Breaking changes section of each release before you upgrade pipelines that depend on a specific tool version or default.

For image labels and complete software inventories, see [Harness Cloud VM images](../../../harness-ai/use-harness-platform/references/harness-cloud-vm-images.md). These changes apply to the tools and certificate stores included in the images. Tools, containers, or CA bundles installed or restored by your pipeline must be updated separately.