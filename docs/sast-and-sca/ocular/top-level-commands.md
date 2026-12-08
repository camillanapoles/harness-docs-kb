---
title: "top-level-commands"
path: /sast-and-sca/ocular/top-level-commands.md
depth: 2
in_degree: 5
out_degree: 3
images_b64: 0
---
### helpDirect link to heading(help)
- Interactive help

```
ocular> help
res33: Helper = Welcome to the interactive help system. Below you find a table of all available
top-level commands. To get more detailed help on a specific command, just type

`help.<command>`.

Try `help.importCode` to begin with.
_______________________________________________________________________________
 command   | description             | example         |
==============================================================================|
 close    | Close project by name        | close(projectName)    |
 cpg     | CPG of the active project      | cpg.method.l       |
 delete   | Close and remove project from disk | delete(projectName)   |
 importCode | Create new project from code    | importCode("example.jar")|
 importCpg  | Create new project from existing CPG| importCpg("cpg.bin.zip") |
 open    | Open project            | open("projectName")   |
 project   | Currently active project      | project         |
 reloadPolicy| reload policy            | reloadPolicy       |
 run     | Run analyzer on active CPG     | run.securityprofile   |
 save    | Write all changes to disk      | save           |
 undo    | undo effects of analyzer      | undo           |
 workspace  | Access to the workspace directory  | workspace        |
```
### workspaceDirect link to heading(workspace)

The Workspace object - see [Organizing Projects](../../sast-and-sca/ocular/organizing-projects.md)
- List available projects in workspace and see which one is open
- Reset workspace and delete all projects and CPGs

### importCodeDirect link to heading(importcode)

Create code property graph from code and create a new project in the workspace for it.
- List available language frontends
- Import code - guessing programming language
- Import code using a specific language frontend
- Import code from string

### importCpgDirect link to heading(importcpg)
- Import Code Property Graph for analysis

### cpgDirect link to heading(cpg)
- Cpg of the active project

### projectDirect link to heading(project)
- Currently active project

### openDirect link to heading(open)
- Open project by name

### closeDirect link to heading(close)
- Close project by name

### saveDirect link to heading(save)
- Write all changes to disk

### deleteDirect link to heading(delete)
- Close project and remove it from disk

### runDirect link to heading(run)
- List available layer creators that can be run to enhance the graph. The command `run.$name` executes the layer creator named `$name`. `run($query)` runs the `$query` as a custom layer creator, e.g., `run(cpg.method.newTagNode("foo"))` applies the tag "foo" to all methods.

### undoDirect link to heading(undo)
- Undo effects of analyzer

### regenerateCacheOnNextLoadDirect link to heading(regeneratecacheonnextload)

Applies to Ocular only
- create new policy cache on next load/import
- use e.g. if you edited the policy text files - on first usage they are being converted to an efficient binary format, which is being cached

### reloadPolicyDirect link to heading(reloadpolicy)
- Reload policies

### configDirect link to heading(config)
- Print the Ocular installation path

### versionDirect link to heading(version)
- Print the Ocular version

### bannerDirect link to heading(banner)
- Print the 1337 Ocular banner

| [Previous Ocular Interpreter](../../sast-and-sca/ocular/interpreter.md) | [Next Traversal Basics](../../sast-and-sca/ocular/traversal-basics.md) |

Last updated 2 months ago

Was this helpful?
```
ocular> workspace
res0: io.shiftleft.console.workspacehandling.WorkspaceManager[io.shiftleft.repl.OcularProject] =
_______________________________________________________________________________
| name  | overlays          | inputPath           | open|
|==============================================================================|
| x42-c  | semanticcpg,dataflow,tagging| /home/user/x42/c      | true|
| x42-java| semanticcpg,dataflow,tagging| /home/user/x42/java/X42.jar| true|
```
```
// warning, highly destructive action
ocular> workspace.reset
```
```
ocular> importCode
______________________________________________________
| name   | description         | available|
|=====================================================|
| c     | Fuzzy Parser for C/C++    | true   |
| csharp  | C# Source Frontend (Roslyn) | false  |
| golang  | Golang Source Frontend    | false  |
| java   | Java/Dalvik Bytecode Frontend| false  |
| javascript| Javascript Source Frontend  | false  |
| llvm   | LLVM Bitcode Frontend    | false  |
```
```
ocular> importCode("/path/to/vlc-3.0.8")
```
```
ocular> importCode.c("/path/to/vlc-3.0.8")
ocular> importCode.java("/path/to/a.jar")
...
```
```
ocular> importCode.c.fromString("int main() { return 0; } ")
```
```
ocular> importCpg("/path/to/cpg.bin.zip")
```
```
ocular> cpg
```
```
ocular> project
```
```
ocular> open("project-name")
```
```
ocular> close("project-name")
```
```
ocular> save
```
```
ocular> delete("x42-java")
res26: Option[Unit] = Some(())
```
```
ocular> run

________________________________________________________________________
| name      | description                     |
|=======================================================================|
| semanticcpg  | linked code property graph              |
| securityprofile| vulnerability analysis performed by Qwiet AI by Harness|
| dataflow    | graph enhancements required for data flow engine   |
| tagging    | applies tags based on policy             |
```
```
ocular> undo
res2: better.files.File = /home/user/.shiftleft/ocular/workspace/x42-java/overlays/tagging

ocular> undo
res3: better.files.File = /home/user/.shiftleft/ocular/workspace/x42-java/overlays/dataflow
```
```
ocular> regenerateCacheOnNextLoad
```
```
ocular> reloadPolicy
Loading dynamic policies from /home/user/.shiftleft/ocular/policy/dynamic/jvm
Loading static policies from /home/user/.shiftleft/ocular/policy/static
```
```
ocular> config.install.rootPath
res0: better.files.File = /home/user/.shiftleft/ocular
```
```
ocular> version
res0: String = "0.3.114"
```
```
ocular> banner

 ██████╗ ██████╗██╗  ██╗██╗   █████╗ ██████╗
██╔═══██╗██╔════╝██║  ██║██║   ██╔══██╗██╔══██╗
██║  ██║██║   ██║  ██║██║   ███████║██████╔╝
██║  ██║██║   ██║  ██║██║   ██╔══██║██╔══██╗
╚██████╔╝╚██████╗╚██████╔╝███████╗██║ ██║██║ ██║
 ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝╚═╝ ╚═╝╚═╝ ╚═╝
Version: 0.3.114
Type `help` or `browse(help)` to begin
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Command

Description

Access to the workspace directory

Create new project from code

Create new project from existing CPG

Open project

Close and remove project from disk

reload policy

Run analyzer on active CPG

The Ocular configuration object

Prints the version of Ocular

Prints the Ocular banner