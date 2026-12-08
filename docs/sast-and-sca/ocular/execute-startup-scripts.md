---
title: "execute-startup-scripts"
path: /sast-and-sca/ocular/execute-startup-scripts.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
## Executing Scripts for a Specific SessionDirect link to heading(executing-scripts-for-a-specific-session)

You can execute initialization scripts for a specific session

As an example, let's say that you have a script, **myScript1.sc**, with the following contents:

```ruby
echo 'def foo = 42' > scripts/myScript1.sc
```
Start Ocular using `sl ocular`, load your CPG, and use the `runScript` command:

```
cpg.runScript("scripts/myScript1.sc")
```
You'll see the following responses as Ocular runs your script:

```
ocular> foo
res0: Int = 42
```
## Executing Scripts for all SessionsDirect link to heading(executing-scripts-for-all-sessions)

To execute initialization code every time you start Ocular, write it to a **.sc** file in your **~/.shiftleft/ocular** directory. We recommend calling your file **predef.sc**, but by default, Ocular executes all of the files with the **.sc** extension in that directory whenever it starts.

As an example, let's say that you've created your **predef.sc** file as follows:

```ruby
echo 'def foo = 42' > ~/.shiftleft/ocular/predef.sc
```
Start Ocular using `sl ocular`. You'll see the results of the file having been run:

| [Previous Glossary](../../sast-and-sca/ocular/glossary.md) | [Next Updates](../../sast-and-sca/ocular/update.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When starting Ocular, you can choose to have scripts automatically executed.