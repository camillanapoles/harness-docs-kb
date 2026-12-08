---
title: "debug-with-jdb"
path: /sast-and-sca/ocular/tutorials/debug-with-jdb.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The following example shows how you can integrate Ocular for use with the Java Debugger \(jdb\):

```bash
export JAVA_OPTS='-Xdebug -Xrunjdwp:transport=dt_socket,address=8002,server=y,suspend=n'
sl ocular
```
The first line of output is `Listening for transport dt_socket at address: 8002`. When you see this, you can connect to remote debug with Java Debugger \(jdb\) or the debugger of your choice, e.g., IntelliJ IDEA.

| [Previous Identify Memory Allocation Bugs in C](../../../sast-and-sca/ocular/tutorials/c-allocation-bugs.md) | [Next Find Deserialization Sinks in a Java Application](../../../sast-and-sca/ocular/tutorials/deserialization.md) |

Last updated 2 months ago

Was this helpful?