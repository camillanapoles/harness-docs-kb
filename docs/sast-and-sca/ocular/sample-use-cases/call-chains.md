---
title: "call-chains"
path: /sast-and-sca/ocular/sample-use-cases/call-chains.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In addition to data flows, call chains can be identified using scripts and the REPL. This ability is illustrated using [commons-io](https://repo.maven.apache.org/maven2/commons-io/commons-io/2.5/commons-io-2.5.jar)

Before proceeding, generate a CPG for commons-io:

```bash
/.shiftleft/ocular/java2cpg.sh -f protobufzip -o commons-io-2.5.bin.zip commons-io-2.5.jar -nb
```
Start Ocular and load the CPG you created:

```
sl ocular
```
```
importCpg("commons-io-2.5.bin.zip")
```
You can search for methods of interest \(one of which is `java.lang.Runtime.exec`\):

```
cpg.method.fullName(".*exec.*").fullName.p
java.lang.Runtime.exec:java.lang.Process(java.lang.String[])
```
To answer the questions "Where is the data coming from?" and "Can the data be controlled?, find the call stack by using the keyword `caller`:

```
cpg.method.fullName(".*exec.*").caller.fullName.p
org.apache.commons.io.FileSystemUtils.openProcess:java.lang.Process(java.lang.String[])

cpg.method.fullName(".*exec.*").caller.caller.fullName.p
org.apache.commons.io.FileSystemUtils.performCommand:java.util.List<java.lang.String>(java.lang.String[],int,long)

cpg.method.fullName(".*exec.*").caller.caller.caller.fullName.p
org.apache.commons.io.FileSystemUtils.freeSpaceUnix:long(java.lang.String,boolean,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceWindows:long(java.lang.String,long)

cpg.method.fullName(".*exec.*").caller.caller.caller.caller.fullName.p
org.apache.commons.io.FileSystemUtils.freeSpaceOS:long(java.lang.String,int,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceOS:long(java.lang.String,int,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceOS:long(java.lang.String,int,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceOS:long(java.lang.String,int,boolean,long)

[..]

cpg.method.fullName(".*exec.*").caller.caller.caller.caller.caller.caller.caller.fullName.p
org.apache.commons.io.FileSystemUtils.freeSpaceKb:long()
org.apache.commons.io.FileSystemUtils.freeSpaceKb:long()
org.apache.commons.io.FileSystemUtils.freeSpaceKb:long()
org.apache.commons.io.FileSystemUtils.freeSpaceKb:long()

cpg.method.fullName(".*exec.*").caller.caller.caller.caller.caller.caller.caller.caller.fullName.p
[no results]
```
Even within a small JAR, seven steps are required to find the "beginning" of the call stack, where no caller is present. Though it is clear that the data is coming from somewhere along the call stack, it is unknown if the data can be controlled.

Looking into every method in the call stack, and checking if it consumes the right parameter, is very time consuming. Therefore the steps `repeat`, `until` and `emit` are introduced. The following query starts from a method named `exec` and repeats the method.caller step until it finds a method that is public and consumes a parameter of type `java.lang.String`.

This query answers the question "Where is the data coming from?" And because the methods are public, the data is potentially controllable. Still, it is unclear if the data actually flows from the parameter of the methods to the `exec` method. In order to mark the results of the above query as source, exchange `.fullName.p` with `.parameter`, while the sink is our `exec` method.

You can see that `org.apache.commons.io.FileSystemUtils.freeSpace:long(java.lang.String)` is found to be publically available and there is data flow between this parameter and `exec`.

| [Previous How to Uncover the Attack Surface](../../../sast-and-sca/ocular/sample-use-cases/attack-surface.md) | [Next How to Detect 0-day Vulnerabilities](../../../sast-and-sca/ocular/sample-use-cases/detect-0-day.md) |

Last updated 2 months ago

Was this helpful?

```
cpg.method.name("exec").repeat(_.caller)(_.until(_.isPublic.parameter.evalType("java.lang.String")).emitAllButFirst).fullName.p

org.apache.commons.io.FileSystemUtils.openProcess:java.lang.Process(java.lang.String[])
org.apache.commons.io.FileSystemUtils.performCommand:java.util.List<java.lang.String>(java.lang.String[],int,long)
org.apache.commons.io.FileSystemUtils.freeSpaceUnix:long(java.lang.String,boolean,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceWindows:long(java.lang.String,long)
org.apache.commons.io.FileSystemUtils.freeSpaceOS:long(java.lang.String,int,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceOS:long(java.lang.String,int,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceOS:long(java.lang.String,int,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceOS:long(java.lang.String,int,boolean,long)
org.apache.commons.io.FileSystemUtils.freeSpaceKb:long(java.lang.String,long)
org.apache.commons.io.FileSystemUtils.freeSpace:long(java.lang.String)
org.apache.commons.io.FileSystemUtils.freeSpaceKb:long(java.lang.String,long)
org.apache.commons.io.FileSystemUtils.freeSpace:long(java.lang.String)
org.apache.commons.io.FileSystemUtils.freeSpaceKb:long(java.lang.String,long)
org.apache.commons.io.FileSystemUtils.freeSpace:long(java.lang.String)
org.apache.commons.io.FileSystemUtils.freeSpaceKb:long(java.lang.String,long)
org.apache.commons.io.FileSystemUtils.freeSpace:long(java.lang.String)
```
```ruby
def source = cpg.method.name("exec").repeat(m=>m.caller).until(m=> m.isPublic.parameter.evalType("java.lang.String")).emit().parameter
def sink = cpg.method.name("exec").parameter
sink.reachableBy(source).flows.p
```
```
------ Flow with 15 elements ------
path  142  freeSpace  org/apache/commons/io/FileSystemUtils.java
path  143  freeSpace  org/apache/commons/io/FileSystemUtils.java
path  259  freeSpaceOS   org/apache/commons/io/FileSystemUtils.java
path  269  freeSpaceOS   org/apache/commons/io/FileSystemUtils.java
path  381  freeSpaceUnix  org/apache/commons/io/FileSystemUtils.java
path  401  freeSpaceUnix  org/apache/commons/io/FileSystemUtils.java
param1     <operator>.assignment   N/A
param0    <operator>.assignment   N/A
cmdAttribs[2]   401  freeSpaceUnix  org/apache/commons/io/FileSystemUtils.java
cmdAttribs   398  freeSpaceUnix  org/apache/commons/io/FileSystemUtils.java
cmdAttribs   473  performCommand   org/apache/commons/io/FileSystemUtils.java
cmdAttribs   484  performCommand   org/apache/commons/io/FileSystemUtils.java
cmdAttribs   537  openProcess   org/apache/commons/io/FileSystemUtils.java
cmdAttribs   538  openProcess   org/apache/commons/io/FileSystemUtils.java
param0     exec  java/lang/Runtime.java
```