---
title: "for Windows users"
path: /sast-and-sca/getting-started/quickstart/setup.md
depth: 3
in_degree: 23
out_degree: 17
images_b64: 0
---
# for Windows users
.\sl.exe auth --token "YOUR_ACCESS_TOKEN"
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to set up and configure Qwiet AI by Harness so that it runs on a standalone workstation.

## Register for a Qwiet accountDirect link to heading(register-for-a-qwiet-account)

[Register](https://shiftleft.io/register) for a Qwiet account if you haven't already.

You will be prompted to create an organization. Provide a name for your organization and click **Create Organization** to proceed.

## Installing Qwiet AI by HarnessDirect link to heading(installing-qwiet-ai-by-harness)

You can install and use Qwiet AI by Harness via the Qwiet CLI.

To install the Qwiet CLI, run the provided command-line command to download and adjust the permissions for the CLI:

```
curl https://cdn.shiftleft.io/download/sl > $HOME/sl && chmod a+rx $HOME/sl
```php
To make the `sl` executable globally accessible, move it into a directory that is part of your `$PATH`, e.g., `/usr/local/bin`:

```
sudo mv $HOME/sl /usr/local/bin/
```
To install the Qwiet CLI, download [sl.exe](https://cdn.shiftleft.io/download/sl-latest-windows-x64.zip). Unzip the executable, and move it to either a folder in your PATH or the folder where you plan to run Qwiet. When you run the executable for the first time, grant the permissions requested.

Alternatively, run the following Powershell command:

```
Invoke-WebRequest -Uri https://cdn.shiftleft.io/download/sl-latest-windows-x64.zip -UseBasicParsing -OutFile sl-latest-windows-x64.zip
```
Extract the contents of the archive:

```
Expand-Archive -Path sl-latest-windows-x64.zip -DestinationPath .
```
## Authenticating with QwietDirect link to heading(authenticating-with-qwiet)

Once you have the Qwiet CLI installed, you need to associate the CLI with your Qwiet account. This step will accomplish two things: link the CLI running on your machine with your account using Qwiet's API \(the token included is needed to call the API\) and associate your applications with your organization.

First, you'll need your access token, which you can obtain in the [Dashboard](https://app.shiftleft.io/user/profile).

Once you have your access token, create an environment variable called `SHIFTLEFT_ACCESS_TOKEN` and set its value to your access token.

> If you're using Windows, be sure to set the environment variable at the user level, *not* the system level.

While setting an environment variable is the preferred method, you can use `sl auth` instead to authenticate with Qwiet and associate your applications with your organization.

With the `sl auth` method, you can confirm or update your auth values by reviewing the configuration file located at `.shiftleft\config.json`. Note that this is a hidden file that is located in your home directory \(e.g., `<root>\Users\<username>.shiftleft\config.json` for Windows users and `/Users/<username>/.shiftleft/config.json` for macOS users\).

## UninstallDirect link to heading(uninstall)

To uninstall Qwiet:
- Delete the `sl` executable from `/usr/local/bin/` \(macOS/Linux\) or `sl.exe` \(Windows\) executable from the installation location
- Delete the `.shiftleft` folder that's stored in your home directory

## Next stepsDirect link to heading(next-steps)

Ensure that the workstation on which you run Qwiet AI by Harness has all of the [dependencies](../../../sast-and-sca/getting-started/prerequisites.md) required. When done, you are ready to run Qwiet AI by Harness. See the following articles for language-specific information on analyzing your application:
<details>
<summary>Menu</summary>

- [Apex](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/apex.md)
- [C/C\+\+](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c.md)
- [C\#](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md)
- [Go](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/golang.md)
- [Java](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/java.md)
- [JavaScript/Typescript](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/javascript.md)
- [Kotlin](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/kotlin.md)
- [PHP](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/php.md)
- [PL/SQL](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/plsql.md)
- [Python](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/python.md)
- [Ruby](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/ruby.md)
- [Scala](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/scala.md)
- [Swift](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/swift.md)
- [Terraform](../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/terraform.md)

</details>


***Back to*** [***overview***](../../../sast-and-sca/getting-started/quickstart/quickstart.md)***.***

| [Previous Integrating Qwiet AI by Harness into your developer or CI/CD workflow](../../../sast-and-sca/getting-started/quickstart/workflows.md) | [Next preZero](../../../sast-and-sca/prezero.md) |

Last updated 2 months ago

Was this helpful?
```
sl auth --token "YOUR_ACCESS_TOKEN"