---
title: "install"
path: /sast-and-sca/ocular/install.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Step 1: Install the Qwiet CLIDirect link to heading(step-1-install-the-qwiet-cli)

```
curl https://cdn.shiftleft.io/download/sl >/usr/local/bin/sl && chmod a+rx /usr/local/bin/sl
```
```bash
Invoke-WebRequest -Uri 'https://cdn.shiftleft.io/download/sl-latest-windows-x64.zip' -OutFile sl-latest-windows-x64.zip
```
### Step 2: Authenticate with your Qwiet accountDirect link to heading(step-2-authenticate-with-your-qwiet-account)

Create an environment variable called `SHIFTLEFT_ACCESS_TOKEN` and set its value to your access token \(your access token is available in the [Dashboard](https://app.shiftleft.io/user/profile)\).

Alternatively, you can run the following, which will also create a configuration file located at `.shiftleft\config.json`:

```bash
sl auth --org "${ORGANISATION_ID}" --token "${ACCESS_TOKEN}"
```
### Step 3: Download OcularDirect link to heading(step-3-download-ocular)

```
sl ocular
```
### Step 4: Run OcularDirect link to heading(step-4-run-ocular)

Use the same Qwiet CLI command to run Ocular:

Ocular requires Java Runtime Environment 8 \(or later\) to run.

If your default java is JDK8 \(check with `java -version`\) *and* you want to scan C code, you need to have an environment variable `JAVA_11_HOME` that points to a JDK11. Otherwise, you need to have an environment variable `JAVA_8_HOME` that points to a JDK8. In doubt, just use ocular and follow the instructions in the error messages.

Background: some components \(specifically `java2cpg`\) require Java 8 \(exactly, not higher\), while others \(specifically `c2cpg`\) require Java >= 9.

| [Previous Quickstart](../../sast-and-sca/ocular/quickstart.md) | [Next Interactive Shell](../../sast-and-sca/ocular/modes.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Ocular is installed via the Qwiet CLI. Follow these steps to get started: