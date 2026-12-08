---
title: "interpreter"
path: /sast-and-sca/ocular/interpreter.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
## Basic UsageDirect link to heading(basic-usage)

Ocular can be used in non-interactive mode. You would execute commands and operations via a script that you specify as an argument instead of manually typing them after the Ocular prompt. Ocular runs the commands in your script and exits when done.

For example, let's say you have a file named `test.sc` with the following contents:

```ruby
@main def exec(cpgFile: String, outFile: String) = {
  importCpg(cpgFile)
  cpg.namespace.name.l |> outFile
}
```
You can include Scala code in `test.sc` and use the `|>` operator to pipe output into files. The script is then run as follows:

```bash
sl ocular -- --script test.sc --params cpgFile=/src.path.zip,outFile=output.log
```
## Importing Additional ScriptsDirect link to heading(importing-additional-scripts)

If your script depends on code from one or more additional scripts, you can use the `--import` parameter, which accepts a comma-separated list of input scripts:

```bash
sl ocular -- --script test.sc --params cpgFile=/src.path.zip,outFile=output.log --import scripts/hello.sc
```
| [Previous Interactive Shell](../../sast-and-sca/ocular/modes.md) | [Next Top-Level Commands](../../sast-and-sca/ocular/top-level-commands.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Ocular shell can be used as a script interpreter, that is, in non-interactive mode.