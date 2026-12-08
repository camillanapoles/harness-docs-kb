---
title: "complex-steps"
path: /sast-and-sca/ocular/cpgql-reference/complex-steps.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## Generic Complex StepsDirect link to heading(generic-complex-steps)

### dumpDirect link to heading(dump)

`dump` is a *Complex Step* which executes the traversal and returns the value of the CODE property of the nodes it suffixes with syntax-highlighting.

```
ocular> cpg.method.name("main").dump
res0: List[String] = List(
 """int main(int argc, char *argv[]) { /* <=== */
 if (argc > 1 && strcmp(argv[1], "42") == 0) {
  fprintf(stderr, "It depends!\n");
  exit(42);
 }
 printf("What is the meaning of life?\n");
 exit(0);
}"""
)
```
### dumpRawDirect link to heading(dumpraw)

`dumpRaw` is a *Complex Step* which executes the traversal and returns the value of the CODE property of the nodes it suffixes.

### tagListDirect link to heading(taglist)

`tagList` is a *Complex Step* which executes the traversal and returns the list of all TAG nodes found at each node visited by the traversal it suffixes.

## Call Graph StepsDirect link to heading(call-graph-steps)

*Call Graph Steps* are *Complex Steps* which traverse the nodes of a *Code Property Graph* which represent a program's Call Graph.

The following examples are run on the simple program named `X42`:

### calleeDirect link to heading(callee)

`callee` is a *Call Graph Step* which lists all nodes representing Call Graph callees of the traversed nodes.

### callerDirect link to heading(caller)

`caller` is a *Call Graph Step* which lists all nodes representing Call Graph callers of the traversed nodes.

### callInDirect link to heading(callin)

`callIn` is a *Call Graph Step* which lists all nodes representing Call Graph parent call-sites of the traversed nodes.

### inCallDirect link to heading(incall)

`inCall` is a *Call Graph Step* which lists all nodes representing surrounding Call Graph call-sites of the traversed nodes.

## Dataflow StepsDirect link to heading(dataflow-steps)

*Dataflow Steps* are *Complex Steps* which traverse the nodes of a *Code Property Graph* which represent a program's data-flow. `controlledBy`, `flows`,`passes`, `passesNot`, `source`, `sink`, `reachableBy` are all CPGQL Components that are combined to construct *Dataflow Steps*.

| [Previous Repeat Steps](../../../sast-and-sca/ocular/cpgql-reference/repeat-steps.md) | [Next Execution Directives](../../../sast-and-sca/ocular/cpgql-reference/execution-directives.md) |

Last updated 2 months ago

Was this helpful?
```
ocular> cpg.method.name("main").dumpRaw
res0: List[String] = List(
 """int main(int argc, char *argv[]) { /* <=== */
 if (argc > 1 && strcmp(argv[1], "42") == 0) {
  fprintf(stderr, "It depends!\n");
  exit(42);
 }
 printf("What is the meaning of life?\n");
 exit(0);
}"""
)
```
```
ocular> cpg.method.tagList
res0: List[List[TagBase]] = List(List(NewTag("MY_TAG", "")))
```
```java
public class X42 {
 public static void main(String[] args) {
  if (args.length > 0 && args[0].equals("42")) {
   System.err.println("It depends!");
   System.exit(42);
  }
  System.out.println("What is the meaning of life?");
  System.exit(0);
 }
}
```
```
ocular> cpg.method.name("main").callee.name.l
res0: List[String] = List(
 "printf",
 "exit",
 "exit",
 "<operator>.logicalAnd",
 "<operator>.greaterThan",
 "<operator>.equals",
 "fprintf",
 "strcmp",
 "<operator>.indirectIndexAccess"
)
```
```
ocular> cpg.method.name("exit").caller.code.l
res0: List[String] = List("main (int argc,char *argv[])", "main (int argc,char *argv[])")
```
```
ocular> cpg.method.name("exit").callIn.code.l
res0: List[String] = List("exit(0)", "exit(42)")
```
```
ocular> cpg.call.name("<operator>.indirectIndexAccess").inCall.code.l
res0: List[String] = List("strcmp(argv[1], \"42\")")
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Complex Steps are CPGQL Steps which combine the functionality of one or more Node-Type Steps, Repeat Steps, Filter Steps, Core Steps or Execution Directives. They are represented by one or more Directives and can be of three types: *Generic Complex Steps*, *Call Graph Steps* or *Dataflow Complex Steps*.