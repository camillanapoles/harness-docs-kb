---
title: "common-queries"
path: /sast-and-sca/ocular/common-queries.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
## Basic AnalysisDirect link to heading(basic-analysis)

### MethodsDirect link to heading(methods)
- List all methods that match `.*parse.*` to the shell

```
ocular> cpg.method.name(".*parse.*").name.l
```
- Dump all methods that match `.*parse.*` to the shell \(syntax-highlighted\)

```
ocular> cpg.method.name(".*parse.*").dump
```
- Create K-V pair of all methods that match `.*parse.*` and their code

```
ocular> cpg.method.name(".*parse.*").map( m=> (m.name, m.start.dump)).l
```
- Dump all methods that match `.*parse.*` to file \(no highlighting\)

```
ocular> cpg.method.name(".*parse.*").dumpRaw |> "/tmp/foo.c"
```
- View all methods that match `.*parse.*` in a pager \(e.g., less\)

```
ocular> browse(cpg.method.name(".*parse.*").dump)
```
- Dump dot representations of ASTs for all methods that match `parse` into file

```
ocular> cpg.method.name("parse_public_key_packet").dot |> "/tmp/foo.dot"
```
- Find all local variables defined in a method

```
ocular> cpg.method.name("parse_public_key_packet").local.name.l
```
- Find which file and line number they are in
- Find the type of the first local variable defined in a method
- Find all outgoing calls \(call-sites\) in a method
- Find which method calls a method

### Types and FiltersDirect link to heading(types-and-filters)
- List all local variables of type `vlc_.*`
- Find member variables of a struct
- Find local variables and filter them by their type
- Which method are they used in?
- Get the filenames where these methods are

## InsightsDirect link to heading(insights)

### OverviewDirect link to heading(overview)
- Identify functions with more than 4 parameters
- Identify functions with > 4 control structures \(cyclomatic complexity\)
- Identify functions with more than 500 lines of code
- Identify functions with multiple return statements
- Identify functions with more than 4 loop statements \(including loops nested inside other loops\)
- Identify functions with nesting depth larger than 3

### Calls into librariesDirect link to heading(calls-into-libraries)
- All names of external methods used by the program
- All calls to strcpy
- All methods that call strcpy
- Looking into parameters: second argument to sprintf is NOT a literal
- Quickly see this method above

| [Previous Traversal Basics](../../sast-and-sca/ocular/traversal-basics.md) | [Next Organizing Projects](../../sast-and-sca/ocular/organizing-projects.md) |

Last updated 2 months ago

Was this helpful?
```
ocular> cpg.method.name("parse_public_key_packet").location.map( x=> (x.lineNumber.get, x.filename)).l
```
```
ocular> cpg.method.name("parse_public_key_packet").local.typ.name.l.head
```
```
ocular> cpg.method.name("parse_public_key_packet").callOut.name.l
```
```
ocular> cpg.method.name("parse_public_key_packet").caller.name.l
```
```
ocular> cpg.types.name("vlc_.*").localsOfType.name.l
```
```
ocular> cpg.types.name("vlc_log_t").map( x=> (x.name, x.start.member.name.l)).l
```
```
ocular> cpg.local.where(_.typ.name("vlc_log_t")).name.l
```
```
ocular> cpg.local.where(_.typ.name("vlc_log_t")).method.dump
```
```
ocular> cpg.local.where(_.typ.name("vlc_log_t")).method.file.name.l
```
```
ocular> cpg.method.filter(_.parameter.size > 4).name.l
```
```
ocular> cpg.method.filter(_.controlStructure.size > 4).name.l
```
```
ocular> cpg.method.filter(_.numberOfLines >= 500).name.l
```
```
ocular> cpg.method.filter(_.ast.isReturn.l.size > 1).name.l
```
```
ocular> cpg.method.filter(_.ast.isControlStructure.parserTypeName("(For|Do|While).*").size > 4).name.l
```
```
ocular> cpg.method.filter(_.depth(_.isControlStructure) > 3).name.l
```
```
ocular> cpg.method.external.name.l.distinct.sorted
```
```
ocular> cpg.call("str.*").code.l
```
```
ocular> cpg.call("str.*").method.name.l
```
```
ocular> cpg.call("sprintf").argument(2).whereNot(_.isLiteral).code.l
```
```
ocular> cpg.call("sprintf").argument(2).whereNot(_.isLiteral).dump
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The following examples were written for the source code of the VLC Media Player v3.0.8. You can download the source code [here](https://github.com/videolan/vlc/archive/3.0.0-git.tar.gz).