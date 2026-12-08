---
title: "investigate-obj-c"
path: /sast-and-sca/ocular/tutorials/investigate-obj-c.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## Sample ApplicationDirect link to heading(sample-application)

For the examples to follow, we will be working with the [Mach-O Browser](https://github.com/dcsch/macho-browser) application, whose repository you can clone via GitHub.

```bash
// clone the project
git clone https://github.com/dcsch/macho-browser.git

// navigate into the working directory and build
cd macho-browser

// build
xcodebuild OTHER_CFLAGS=-flto OTHER_LDFLAGS=-flto CODE_SIGN_IDENTITY="-" DEVELOPMENT_TEAM="" -configuration Debug

// navigate into the folder with the build files
cd "Build/Mach-O Browser.build/Debug/Mach-O Browser.build/Objects-normal/x86_64/"
```
Once you've successfully built macho-browser, you can transform it to a Code Property Graph \(CPG\):

```bash
/Users/<username>/.shiftleft/ocular/llvm2cpg.sh --output=/tmp/macho.cpg.bin.zip *.o
```
If you're not using the default install location for Ocular, you may need to change **/.shiftleft/ocular** to the appropriate path.

Once you have the CPG, start Ocular:

When prompted, load the CPG you generated:

Run `workspace` to ensure that your CPG has been loaded. If `loaded` is `true`, you're ready to proceed with your investigative queries.

## Investigative QueriesDirect link to heading(investigative-queries)

The following examples will walk you through the basics of querying the CPG to gather information about your application.
- Identify functions with more than 4 parameters: `cpg.method.where(_.parameter.size > 4).l`
- Sort methods by the number of callers and exclude the first 1000 results: `val methodList = cpg.method.map(x => (x.start.callIn.size, x.name)).l.sorted.reverse.take(1000)`
- Filter for methods that have callers: `methodList.filter(_._1>0).sorted`
- Filter for methods that do *not* have callers: `methodList.filter(_._1==0)`
- Get all of the hard-coded literals in the code: `cpg.literal.code.l`
- Get all types and associated properties/members in the code: `val typesList = cpg.typeDecl.map { t => (t.name, t.start.member.name.l) }.l`
- Identify the call site to `malloc` where the first argument contains an arithmetic expression: `cpg.call("malloc").filter(_.argument (1).arithmetics ).l`

## Querying for Method-Specific InformationDirect link to heading(querying-for-method-specific-information)

Let's say that you're interested in a class called **LoadCommand** and how it is used. You can declare variables containing the class name for easy reuse:

You can pick a class and observe its methods:

The result will look something like the following:

You can get a list of all Objective-C classes \(the convention is that class names start with an uppercase later\):

You can find where a method is called:

Get subclasses in it's type hierarchy:

Get superclasses in its type hierarchy:

Get all of the **NSObject** subclasses:

## Example: Protecting Against the Billion Laughs AttackDirect link to heading(example-protecting-against-the-billion-laughs-attack)

iOS offers you two SDK options for parsing XML: [NSXMLParser](https://developer.apple.com/documentation/foundation/nsxmlparser?language=objc) and [libxml2](http://xmlsoft.org/).

If you're using [NSXMLParser](https://developer.apple.com/documentation/foundation/nsxmlparser?language=objc), you should enable the [`shouldResolveExternalEntities` property](https://developer.apple.com/documentation/foundation/nsxmlparser/1414143-shouldresolveexternalentities?language=objc) to protect yourself against the [Billion Laughs Attack](https://en.wikipedia.org/wiki/Billion_laughs_attack):

| [Previous Create Code Property Graphs For LLVM Bitcode](../../../sast-and-sca/ocular/tutorials/cpg-llvm.md) | [Next Solve the iGoat Exercise](../../../sast-and-sca/ocular/tutorials/igoat.md) |

Last updated 2 months ago

Was this helpful?
```
sl ocular
```
```
ocular> importCpg("/tmp/macho.cpg.bin.zip")
```
```
ocular> workspace
res0: Workspace =
 _________________________________________________________________
 | name           | overlays          | loaded|
 |================================================================|
 | macho.cpg.bin.zip    | semanticcpg(l),dataflow(l) | true |
```
```scala
val className="LoadCommand"
```
```
cpg.typeDecl.name(className).method.fullName.p.sorted
```
```
result: List[String] = List(
 "+[LoadCommand loadCommandWithData:offset:]",
 "-[LoadCommand .cxx_destruct]",
 ...
)
```
```
cpg.typeDecl.name("[A-Z][A-Za-z]*").name.p.sorted

res11: List[String] = List(
 "ANY",
 "AlignmentFormatter",
 "CGPoint",
 "NSObject",
 ...
)
```
```
cpg.method.fullNameExact("-[LoadCommand initWithData:offset:]").caller.fullName.p

result: List[String] = List("+[LoadCommand loadCommandWithData:offset:]")
```
```
cpg.typeDecl.name(className).derivedTypeDecl.name.p

result: List[String] = List("SymbolTableLoadCommand", "SegmentLoadCommand")
```
```
cpg.typeDecl.name("LoadCommand").baseTypeDecl.name.p

result: List[String] = List("NSObject")
```
```
cpg.typeDecl.name("NSObject").derivedTypeDeclTransitive.name.p

result: List[String] = List(
 "Symbol",
 "Section",
 ...
)
```
```
// Verify that the NSXMLParser has been imported and shouldResolveExternalEntities has been enabled
cpg.typeDecl.name(".*NSXMLParser.*").member.name(".*shouldResolveExternalEntities.*").l

// [OR] Verify that, if shouldResolveExternalEntities is set, it is associated to the type NSXMLParser
cpg.method.name(".*shouldResolveExternalEntities.*").where(_.astParentFullName.contains("NSXMLParser")).l
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article will walk you through investigating an application with an Objective-C frontend using Ocular.