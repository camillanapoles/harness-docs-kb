---
title: "node-type-steps"
path: /sast-and-sca/ocular/cpgql-reference/node-type-steps.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Step

Description

Visits all nodes in the Code Property Graph

Visits BLOCK nodes

Visits CALL nodes; represent call-sites

Visits COMMENT nodes; COMMENT nodes exist only for source-based Code Propert Graphs

Visits FILE nodes; in source-based Code Property Graphs, FILE nodes will point both to the actual source code files of the program under analysis and paths to the referenced files from the standard library, for IR-based Code Property Graphs, the nodes representing source code files will not exist

Visits IDENTIFIER nodes; e.g. occurrences of local variables or class members in method bodies

Visits LITERAL nodes; e.g. numbers or strings

Visits LOCAL nodes; represent local variable

Visits MEMBER nodes; MEMBER nodes refer to members of complex types like classes or structs

Visits the META\_DATA node

Visits METHOD nodes

Visits METHOD\_REF nodes

Visits TYPE\_REF nodes

Visits METHOD\_RETURN nodes; all formal return parameters

Visits MODIFIER nodes; e.g. public, private, static

Visits NAMESPACE nodes

Visits NAMESPACE\_BLOCK nodes

Visits PARAMETER nodes

Visits RETURN nodes

Visits TYPE\_DECL nodes

Visits TAG nodes

Visits TYPE nodes

### allDirect link to heading(all)

The `all` Node-Type Step represents a traversal which visits all nodes of a Code Property Graph. It supports the two only *Property Directives* which are common to all *Node-Type Steps*, `id` and `label`.

#### Supported Property DirectivesDirect link to heading(supported-property-directives)

Property Directive

Return Type

id

int

Unique node identifier

label

string

Returns the value of the LABEL property which represents the node type

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps)

Node-Type Step

file

Visits FILE nodes attached to all nodes in the graph

tag

Visits TAG nodes attached to all nodes in the graph

#### Supported Filter StepsDirect link to heading(supported-filter-steps)

Filter Step

Parameter Type

filter

BooleanReturningExpression

filterNot

where

StepReturningExpression

whereNot

### blockDirect link to heading(block)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-1)

argumentIndex

Identifies different AST children of CALL nodes or BLOCK nodes. Ordered 1 to N, with 0 reserved for implicit arguments like this or self

lineNumber

First line at which the code representing this node is found

order

General ordering property for AST nodes

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-1)

call

local

typ

#### Supported Filter StepsDirect link to heading(supported-filter-steps-1)

### callDirect link to heading(call)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-2)

code

The source code construct this node represents

name

General string identifier for various nodes

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-2)

method

parameter

#### Supported Filter StepsDirect link to heading(supported-filter-steps-2)

RegEx

### commentDirect link to heading(comment)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-3)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-3)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-3)

### fileDirect link to heading(file)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-4)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-4)

namespace

namespaceBlock

typeDecl

#### Supported Filter StepsDirect link to heading(supported-filter-steps-4)

### identifierDirect link to heading(identifier)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-5)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-5)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-5)

### literalDirect link to heading(literal)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-6)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-6)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-6)

### localDirect link to heading(local)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-7)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-7)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-7)

### memberDirect link to heading(member)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-8)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-8)

modifier

#### Supported Filter StepsDirect link to heading(supported-filter-steps-8)

### metaDataDirect link to heading(metadata)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-9)

language

The programming language this graph originates from

version

A version, given as a string

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-9)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-9)

None.

### methodDirect link to heading(method)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-10)

fullName

General string identifier which includes various details of the node it is defined on

isExternal

boolean

Indicates that the node represents a program construct that is not defined directly in its source code

lineNumberEnd

Last line at which the code representing this node is found

signature

The method signature; usually includes the method name, and the number, types and order of its parameters

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-10)

methodReturn

Visit TAG nodes attached to the METHOD nodes; that is, tags found on methods

#### Supported Filter StepsDirect link to heading(supported-filter-steps-10)

### methodRefDirect link to heading(methodref)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-11)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-11)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-11)

### typeRefDirect link to heading(typeref)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-12)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-12)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-12)

### methodReturnDirect link to heading(methodreturn)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-13)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-13)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-13)

### modifierDirect link to heading(modifier)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-14)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-14)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-14)

### namespaceBlockDirect link to heading(namespaceblock)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-15)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-15)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-15)

### namespaceDirect link to heading(namespace)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-16)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-16)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-16)

### parameterDirect link to heading(parameter)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-17)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-17)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-17)

### returnsDirect link to heading(returns)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-18)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-18)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-18)

### tagDirect link to heading(tag)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-19)

value

Generic string value container

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-19)

Visits CALL nodes attached to the TAG nodes

Visits FILE nodes attached to the TAG nodes

literal

Visits LITERAL nodes attached to the TAG nodes

Visits LOCAL nodes attached to the TAG nodes

Visits METHOD nodes attached to the TAG nodes

Visits METHOD\_RETURN nodes attached to the TAG nodes

Visits PARAMETER nodes attached to the TAG nodes

Visits TAG nodes attached to the TAG nodes

#### Supported Filter StepsDirect link to heading(supported-filter-steps-19)

### typeDeclDirect link to heading(typedecl)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-20)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-20)

member

#### Supported Filter StepsDirect link to heading(supported-filter-steps-20)

### typDirect link to heading(typ)

#### Supported Property DirectivesDirect link to heading(supported-property-directives-21)

#### Supported Node-Type StepsDirect link to heading(supported-node-type-steps-21)

#### Supported Filter StepsDirect link to heading(supported-filter-steps-21)

| [Previous Reference Card](../../../sast-and-sca/ocular/cpgql-reference/reference-card.md) | [Next Filter Steps](../../../sast-and-sca/ocular/cpgql-reference/filter-steps.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Node-Type Steps are CPGQL Steps that traverse nodes based on their type.