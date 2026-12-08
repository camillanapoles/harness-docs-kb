---
title: "c-allocation-bugs"
path: /sast-and-sca/ocular/tutorials/c-allocation-bugs.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## Sample ProgramDirect link to heading(sample-program)

This article will use `allocation.c` as an example.

```css
#include <stdio.h>
#include <stdlib.h>

int getNumber() {
  int number = atoi("8");
  number = number + 10;
  return number;
}

void *scenario1(int x) {
  void *p = malloc(x);
  return p;
}

void *scenario2(int y) {
  int z = 10;
  void *p = malloc(y * z);
  return p;
}

void *scenario3() {
  int a = getNumber();
  void *p = malloc(a);
  return p;
}
```
## AnalysisDirect link to heading(analysis)

First, identify the call sites of `malloc` in the code. There are three call sites in the sample program, and we can find them using Ocular as follows:

### Looking at the atoi CaseDirect link to heading(looking-at-the-atoi-case)

The following query examines data flow from the return of `atoi` to the argument of `malloc` at all `malloc` call sites

The query returns the following:

You can check to see if the data flow passed through arithmetic operations using the following query:

If the condition is true, the query will return the same flow as the previous query you ran.

### Verifying Arithmetic OperationsDirect link to heading(verifying-arithmetic-operations)

The following query looks for a parameter of some function to an argument of malloc \(at all malloc call sites\) that pass through an arithmetic operation:

If you want to generalize the source and examine all parameters for all functions, use:

### Generalizing the Query using FiltersDirect link to heading(generalizing-the-query-using-filters)

This query defines a source by:
1. Examining all call sites of all methods
2. Filtering out the methods with malloc \(sink of interest\) and any arithmetic operation
3. Making the source a return \(`methodReturn`\) of the call sites' methods \(`atoi` and `getnumber`\)
4. Finding data flow from the methods to the malloc call site argument as a sink

To further filter the results, you can use `passes` and `passesNot` to check if operations were performed on the malloc argument.

## Advanced Control Flow Graph AnalysisDirect link to heading(advanced-control-flow-graph-analysis)

You can use the following query to examine a specific malloc call site, then looking at the Control Flow Graph, listing expressions, line numbers, etc. to reach the source.

This action is typically performed ad hoc to reach the source variable by listing code expressions during a backward trace.

The following example is a follow-up to the you ran in this article, where the second-to-last row of the results table indicated that line 23 was of interest.

| [Previous Investigate a C Application](../../../sast-and-sca/ocular/tutorials/c-language.md) | [Next Debug Ocular Scripts with jdb](../../../sast-and-sca/ocular/tutorials/debug-with-jdb.md) |

Last updated 2 months ago

Was this helpful?
```
cpg.method.callOut.name("malloc").map(x => (x.location.filename, x.lineNumber.get)).l

List[(String, Integer)] = List(
 ("../../Projects/tarpitc/src/alloc/allocation.c", 23),
 ("../../Projects/tarpitc/src/alloc/allocation.c", 17),
 ("../../Projects/tarpitc/src/alloc/allocation.c", 11)
)
```
```ruby
def sink = cpg.method.callOut.name("malloc").argument
def source = cpg.method.name("atoi").methodReturn
sink.reachableBy(source).flows.p
```
```
 _______________________________________________________________________________________________
 | tracked  | lineNumber| method        | file                     |
 |==============================================================================================|
 | ret    | N/A    | atoi         | N/A                     |
 | atoi("8") | 5     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p2     | N/A    | <operator>.assignment| N/A                     |
 | p1     | N/A    | <operator>.assignment| N/A                     |
 | number   | 5     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | number   | 6     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p1     | N/A    | <operator>.addition | N/A                     |
 | ret    | N/A    | <operator>.addition | N/A                     |
 | number + 10| 6     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p2     | N/A    | <operator>.assignment| N/A                     |
 | p1     | N/A    | <operator>.assignment| N/A                     |
 | number   | 6     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | number   | 7     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | ret    | 4     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | getNumber()| 23    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p2     | N/A    | <operator>.assignment| N/A                     |
 | p1     | N/A    | <operator>.assignment| N/A                     |
 | a     | 23    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | a     | 24    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|
```
```
sink.reachableBy(source).flows.passes(".*(multiplication|addition).*").p
```
```ruby
def sink = cpg.method.callOut.name("malloc").argument
def source = cpg.method.name(".*scenario.*").parameter
sink.reachableBy(source).flows.passes(".*multiplication.*").p
```
```
 _______________________________________________________________________________________________
 | tracked| lineNumber| method          | file                     |
 |==============================================================================================|
 | y   | 15    | scenario2        | ../../Projects/tarpitc/src/alloc/allocation.c|
 | y   | 17    | scenario2        | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p1   | N/A    | <operator>.multiplication| N/A                     |
 | ret  | N/A    | <operator>.multiplication| N/A                     |
 | y * z | 17    | scenario2        | ../../Projects/tarpitc/src/alloc/allocation.c|
```
```ruby
def source = cpg.method.parameter
```
```ruby
def sink = cpg.method.callOut.name("malloc").argument
def source = cpg.method.callOut.nameNot(".*(<operator>|malloc).*").calledMethod.methodReturn
sink.reachableBy(source).flows.p
```
```
 _______________________________________________________________________________________________
 | tracked  | lineNumber| method        | file                     |
 |==============================================================================================|
 | ret    | N/A    | atoi         | N/A                     |
 | atoi("8") | 5     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p2     | N/A    | <operator>.assignment| N/A                     |
 | p1     | N/A    | <operator>.assignment| N/A                     |
 | number   | 5     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | number   | 6     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p1     | N/A    | <operator>.addition | N/A                     |
 | ret    | N/A    | <operator>.addition | N/A                     |
 | number + 10| 6     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p2     | N/A    | <operator>.assignment| N/A                     |
 | p1     | N/A    | <operator>.assignment| N/A                     |
 | number   | 6     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | number   | 7     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | ret    | 4     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | getNumber()| 22    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p2     | N/A    | <operator>.assignment| N/A                     |
 | p1     | N/A    | <operator>.assignment| N/A                     |
 | a     | 22    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | a     | 23    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|

 _______________________________________________________________________________________________
 | tracked  | lineNumber| method        | file                     |
 |==============================================================================================|
 | ret    | 4     | getNumber      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | getNumber()| 22    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | p2     | N/A    | <operator>.assignment| N/A                     |
 | p1     | N/A    | <operator>.assignment| N/A                     |
 | a     | 22    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|
 | a     | 23    | scenario3      | ../../Projects/tarpitc/src/alloc/allocation.c|
```
```
cpg.method.callOut.name("malloc").filter(_.lineNumber(23)).repeat(_.cfgPrev)(_.emitAllButFirst).map( x=> (x.code, x.location.filename, x.lineNumber.get)).l

result: List[(String, String, Integer)] = List(
 ("a", "alloc/allocation.c", 23),
 ("p", "alloc/allocation.c", 23),
 ("a = getNumber()", "alloc/allocation.c", 22),
 ("getNumber()", "alloc/allocation.c", 22),
 ("a", "alloc/allocation.c", 22)
)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

One common bug relating to heaps involves arithmetic operations performed on the parameters of memory allocation functions such as **malloc\(\)**. These arithmetic operations can lead to integer overflow \(and therefore less memory than desired being allocated\) or compute to zero. In either instance, the condition may lead to exploitable vulnerabilities.

This article will walk you through three scenarios using Ocular to determine if such conditions exist.