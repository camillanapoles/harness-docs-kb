---
title: "organizing-projects"
path: /sast-and-sca/ocular/organizing-projects.md
depth: 2
in_degree: 4
out_degree: 3
images_b64: 0
---
### The Ocular WorkspaceDirect link to heading(the-ocular-workspace)

The Ocular Workspace is a directory on your file system in which all files generated during analyses are saved. Every Ocular installation has exactly one Workspace and it provides access to it with the `workspace` command. Type `workspace` in your Ocular Shell now and press `ENTER` to evaluate:

```
ocular> workspace
The workpace is empty. Use `importCode` or `importCpg` to populate it
res0: io.shiftleft.console.workspacehandling.WorkspaceManager[io.shiftleft.repl.OcularProject] = empty
```
The Ocular Workspace will be empty if you haven't used Ocular before. While empty, it's not of much use, but you can still print its path on the filesystem using the `workspace.getPath` method:

```
ocular> workspace.getPath
res1: String = "/home/user/.shiftleft/ocular/workspace"
```
OK. You now know what the Workspace is, and where it is located, let us move on to something more exciting, Ocular Projects.

### Ocular ProjectsDirect link to heading(ocular-projects)

An Ocular Project is a collection of files related to a single analysis. Just like the Ocular Workspace, Ocular Projects are represented by directories on your filesystem. Each project directory contains the project metadata \(like its name, or the absolute path of the program under analysis\), a binary representation of the Code Property Graph for the program under analysis, and, optionally, binary representations of the Code Property Graph Overlays that have been generated. Other files may be part of project directories, but we will leave their description for later.

For now, let us create two Ocular Projects using the `importCode` [top-level command](../../sast-and-sca/ocular/top-level-commands.md) of the Ocular Shell. `importCode` does four things: 1\) it creates a new Ocular Project for a program found at a path, 2\) it generates a Code Property Graph for that program, 3\) it loads the generated Code Property Graph into memory, and 4\) it generates Code Property Graph Overlays for that Code Property Graph. For the purposes of this demonstration, you will create the two Ocular Projects from a sample program named `X42`. Clone the following git repository which contains its implementation in a few different programming languages:

```perl
git clone git@github.com:ShiftLeftSecurity/x42.git
```
Now run `importCode`, first for the *C* implementation of the `X42` program:

```
ocular> importCode("./x42/c", "x42-c")
Creating project `x42-c` for code at `./x42/c`
// ...output trimmed
res1: Option[Cpg] = Some(io.shiftleft.codepropertygraph.Cpg@7923e12c)
```
If you see an error and a return value of `None`, you have probably pointed Ocular to the wrong input path for the directory containing the source code for the sample project. Ensure it is correct by navigating to the git repository you cloned and using its absolute path in the `importCode` command.

Then, for the *Java* implementation of the same `X42` program:

If you did everything right, the output of `workspace` will look something like this:

The output is fairly self-explanatory. The Ocular Workspace contains two Ocular Projects, one named `x42-c` and one named `x42-java`. The second column, *overlays*, lists the Code Property Graph Overlays that have been created for each project. Values in the *inputPath* column refer to the absolute filesystem paths of the programs these projects represent. And finally, *open* specifies whether the Code Property Graphs are currently loaded in memory.

You might have noticed that the paths pointing to the different language implementations of the X42 program differ slightly. One points to a directory, another to a file. That is because of the way Ocular creates Code Property Graphs for programs. For Java, JAR files are supported. For other languages, directories with source files.

Each Ocular Shell session has one active project at a time, and you can find out which one it is using the `project` command:

The active project is the project which contains the Code Property Graph you want to focus your analysis on at a given time. Some important Ocular Shell commands always refer to the *current active project*. For example, if you run `cpg.metaData.l`, the return value will be the *META\_DATA* node of the Code Property Graph of the *currently active project*, which in this case, is `x42-c`:

If instead you'd like access to the *META\_DATA* node of the `x42-java` project, you'd first make it the active project using `workspace.setActiveProject`:

And then run the `cpg.metaData.l` command again to see its *META\_DATA* node:

Other top-level commands that refer to the currently active project are , , , and .

That concludes this gentle introducton into the commands the Ocular Shell provides you with for organizing your Ocular Projects. Have fun with your analysis\!

| [Previous Common Queries](../../sast-and-sca/ocular/common-queries.md) | [Next CPGQL Reference](../../sast-and-sca/ocular/cpgql-reference.md) |

Last updated 2 months ago

Was this helpful?
```
ocular> importCode("./x42/java/X42.jar", "x42-java")
Creating project `x42-java` for code at `./x42/java/X42.jar`
// ...output trimmed
res2: Option[Cpg] = Some(io.shiftleft.codepropertygraph.Cpg@5d41bf70)
```
```
ocular> workspace
res3: io.shiftleft.console.workspacehandling.WorkspaceManager[io.shiftleft.repl.OcularProject] =
____________________________________________________________________________
| name  | overlays          | inputPath         | open|
|==========================================================================|
| x42-java| semanticcpg,dataflow,tagging| /home/user/x42/java/X42.jar| true|
| x42-c  | semanticcpg,dataflow,tagging| /home/user/x42/c      | true|
```
```
ocular> project
res4: io.shiftleft.repl.OcularProject = Project(
 ProjectFile("/home/user/x42/c", "x42-c"),
 /home/user/.shiftleft/ocular/workspace/x42-c,
 Some(io.shiftleft.codepropertygraph.Cpg@28ce038d)
)
```
```
ocular> cpg.metaData.l
res5: List[MetaData] = List(
 MetaData(
  id -> 2L,
  language -> "C",
  version -> null,
  overlays -> List("semanticcpg", "dataflow", "tagging"),
  policyDirectories -> List(),
  spid -> None
 )
)
```
```
ocular> workspace.setActiveProject("x42-java")
res6: Option[io.shiftleft.repl.OcularProject] = Some(
 Project(
  ProjectFile("/home/user/x42/java/X42.jar", "x42-java"),
  /home/user/.shiftleft/ocular/workspace/x42-java,
  Some(io.shiftleft.codepropertygraph.Cpg@13a6e76f)
 )
)
```
```
ocular> cpg.metaData.l
res7: List[MetaData] = List(
 MetaData(
  id -> 1L,
  language -> "JAVA",
  version -> "0.1",
  overlays -> List("semanticcpg", "dataflow", "tagging"),
  policyDirectories -> List(),
  spid -> None
 )
)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When working with Ocular, a common set of commands is focused around organizing files generated during analyses. This walk-through provides a detailed description of these commands.