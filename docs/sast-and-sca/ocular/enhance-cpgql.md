---
title: "enhance-cpgql"
path: /sast-and-sca/ocular/enhance-cpgql.md
depth: 2
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Code Property Graph Query Language is used to query Code Property Graphs and Security Profiles. The results can be integrated into your security tools and used to share data across the software development lifecycle. Because it is based on Scala, you can easily enhance it by defining implicit extensions.

If you find yourself in need of combining multiple CPGQL Queries into one, or simply want to save a CPGQL Query you use frequently, you can add your own custom CPGQL Component. For example, you could define an CPGQL Component `publicExampleOrg` on *Node-Type Steps* for `METHOD` nodes that filters for those nodes whose `FULL_NAME` property matches the `.*org.example.*` regular expression, and have the `public` modifier, like so:

```cpp
implicit class MyMethodTraversals(method: Traversal[nodes.Method]){
 def publicExampleOrg = method.fullName(".*org.example.*").isPublic
}
```
Usage: `cpg.method.publicExampleOrg.l`

Notes:
- tab completion works, i.e. if you type `cpg.method.pu<TAB>` it will auto-complete
- unless we add additional extensions, this step is not available for other types, e.g. `cpg.namespace.publicExampleOrg` does not compile \(or autocomplete\)
- you can store it in a script, e.g. `myext.sc` and import it on startup of your ocular session, e.g. `sl ocular -- --import myext.sc`

| [Previous Memory Size Recommendations](../../sast-and-sca/ocular/memory-size.md) | [Next Tutorials](../../sast-and-sca/ocular/tutorials.md) |

Last updated 1 month ago

Was this helpful?