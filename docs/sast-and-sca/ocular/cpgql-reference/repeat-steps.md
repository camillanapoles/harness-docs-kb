---
title: "repeat-steps"
path: /sast-and-sca/ocular/cpgql-reference/repeat-steps.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### repeat..timesDirect link to heading(repeattimes)

```
ocular> cpg.method.name("main").repeat(_.astChildren).times(4).l
res123: List[AstNode] = List(
 Call(
  id -> 13L,
  code -> "argc > 1",
  name -> "<operator>.greaterThan",
// ...output trimmed for brevity
 ),
 Call(
  id -> 16L,
  code -> "strcmp(argv[1], \"42\") == 0",
  name -> "<operator>.equals",
// ...output trimmed for brevity
 ),
 Call(
  id -> 24L,
  code -> "fprintf(stderr, \"It depends!\\n\")",
  name -> "fprintf",
// ...output trimmed for brevity
 ),
 Call(
  id -> 27L,
  code -> "exit(42)",
  name -> "exit",
// ...output trimmed for brevity
 )
)
```
### repeat..untilDirect link to heading(repeatuntil)

### repeat..emit..timesDirect link to heading(repeatemittimes)

### repeat..emit..untilDirect link to heading(repeatemituntil)

| [Previous Core Steps](../../../sast-and-sca/ocular/cpgql-reference/core-steps.md) | [Next Complex Steps](../../../sast-and-sca/ocular/cpgql-reference/complex-steps.md) |

Last updated 2 months ago

Was this helpful?
```
ocular> cpg.method.name("main").repeat(_.astChildren)(_.until(_.isCall)).l
res124: List[AstNode] = List(
 Call(
  id -> 29L,
  code -> "printf(\"What is the meaning of life?\\n\")",
  name -> "printf",
// ...output trimmed for brevity
 ),
 Call(
  id -> 31L,
  code -> "exit(0)",
  name -> "exit",
// ...output trimmed for brevity
 ),
 Call(
  id -> 12L,
  code -> "argc > 1 && strcmp(argv[1], \"42\") == 0",
  name -> "<operator>.logicalAnd",
// ...output trimmed for brevity
 ),
 Call(
  id -> 24L,
  code -> "fprintf(stderr, \"It depends!\\n\")",
  name -> "fprintf",
// ...output trimmed for brevity
 ),
 Call(
  id -> 27L,
  code -> "exit(42)",
  name -> "exit",
// ...output trimmed for brevity
 )
)
```
```
ocular> cpg.method.name("main").repeat(_.astChildren).until(_.isCall.name("exit")).l
res125: List[AstNode] = List(
 Call(
  id -> 31L,
  code -> "exit(0)",
  name -> "exit",
// ...output trimmed for brevity
 ),
 Call(
  id -> 27L,
  code -> "exit(42)",
  name -> "exit",
// ...output trimmed for brevity
 )
)
```
```
ocular> cpg.method.name("main").repeat(_.astChildren)(_.emit(_.isControlStructure).times(4)).l
res130: List[AstNode] = List(
 ControlStructure(
  id -> 11L,
  code -> "if (argc > 1 && strcmp(argv[1], \"42\") == 0)",
// ...output trimmed for brevity
 ),
 Call(
  id -> 13L,
  code -> "argc > 1",
  name -> "<operator>.greaterThan",
// ...output trimmed for brevity
 ),
 Call(
  id -> 16L,
  code -> "strcmp(argv[1], \"42\") == 0",
  name -> "<operator>.equals",
// ...output trimmed for brevity
 ),
 Call(
  id -> 24L,
  code -> "fprintf(stderr, \"It depends!\\n\")",
  name -> "fprintf",
// ...output trimmed for brevity
 ),
 Call(
  id -> 27L,
  code -> "exit(42)",
  name -> "exit",
// ...output trimmed for brevity
 )
)
```
```
ocular> cpg.method.name("main").repeat(_.astChildren)(_.until(_.isCall).emitAllButFirst).l
res124: List[AstNode] = List(
 Call(
  id -> 29L,
  code -> "printf(\"What is the meaning of life?\\n\")",
  name -> "printf",
// ...output trimmed for brevity
 ),
 Call(
  id -> 31L,
  code -> "exit(0)",
  name -> "exit",
// ...output trimmed for brevity
 ),
 Call(
  id -> 12L,
  code -> "argc > 1 && strcmp(argv[1], \"42\") == 0",
  name -> "<operator>.logicalAnd",
// ...output trimmed for brevity
 ),
 Call(
  id -> 24L,
  code -> "fprintf(stderr, \"It depends!\\n\")",
  name -> "fprintf",
// ...output trimmed for brevity
 ),
 Call(
  id -> 27L,
  code -> "exit(42)",
  name -> "exit",
// ...output trimmed for brevity
 )
)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Repeat Steps are CPGQL Steps which repeat another traversal multiple times.