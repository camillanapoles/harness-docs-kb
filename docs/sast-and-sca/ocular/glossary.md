---
title: "glossary"
path: /sast-and-sca/ocular/glossary.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### AugmentationDirect link to heading(augmentation)

An Augmentation is an operation by which a Code Property Graph is extended with nodes, properties and edges.

### Augmentation DirectiveDirect link to heading(augmentation-directive)

CPGQL Augmentation Directives are Directives which extend a Code Property Graph with nodes, properties and edges.

### Call SiteDirect link to heading(call-site)

Location in a Program Structure where a function or subroutine is called.

### Code Property GraphDirect link to heading(code-property-graph)

Data structure designed for vulnerability discovery. A directed, edge-labeled, attributed multigraph, or *property graph* for short.

### Code Property Graph OverlayDirect link to heading(code-property-graph-overlay)

A set of Nodes, Node Properties and Edges grouped together based on certain criteria. For example, the Dataflow Overlay is the set of Nodes, Node Properties and Edges that are grouped together to represent Dataflows in a Code Property Graph.

### Code Property Graph Query LanguageDirect link to heading(code-property-graph-query-language)

A domain-specific language designed for querying Code Property Graphs.

### Complex StepDirect link to heading(complex-step)

CPGQL Complex Steps are Step which combine the functionality of one or more Node-Type Steps, Repeat Steps, Filter Steps, Core Steps or Execution Directives. They are represented by one or more Directives.

### Core StepDirect link to heading(core-step)

CPGQL Core Steps are Steps which can be combined with any other Step. They are represented by one or more Directives.

### DataflowDirect link to heading(dataflow)

A dataflow represents paths information can take from an external input of a program to an internal procedure.

### Dataflow SinkDirect link to heading(dataflow-sink)

The information consumer in a Dataflow, i.e. an internal procedure of a program.

### Dataflow SourceDirect link to heading(dataflow-source)

The information generator in a Dataflow, i.e. the input of a program.

### Dataflow StepDirect link to heading(dataflow-step)

An atomic traversal on Nodes and Edges that are part of the Dataflow Overlay.

### Dataflow OverlayDirect link to heading(dataflow-overlay)

The set of Nodes, Node Properties and Edges that represent Dataflows in a Code Property Graph.

### DependencyDirect link to heading(dependency)

External program code that is used in another program.

### DirectiveDirect link to heading(directive)

CPGQL Directives are keywords of the Code Property Graph Query Language.

### Entry DirectiveDirect link to heading(entry-directive)

A CPGQL Entry Directive is a Directive which references the entry node of a Code Property Graph.

### Execution DirectiveDirect link to heading(execution-directive)

CPGQL Execution Directives are Directives which execute the traversals they suffix and return the result in a specific format.

### Filter StepDirect link to heading(filter-step)

CPGQL Filter Steps are Steps which filter nodes in a traversal according to a criterion. They are represented by one or more Directives.

### Help DirectiveDirect link to heading(help-directive)

The CPGQL Help Directive is a Directive which returns textual descriptions of other directives.

### Language FrontendDirect link to heading(language-frontend)

Ocular component that generates Code Property Graphs from a program's source.

### Node, Edge, GraphDirect link to heading(node-edge-graph)

A Code Property Graph is a graph, that is, all objects are represented as nodes and their relationships are represented by edges. Objects represented by nodes are, e.g., files, methods, expressions, and even dataflows.

### Node PropertyDirect link to heading(node-property)

A key-value pair attached to a Node.

### Node TypeDirect link to heading(node-type)

A label that defines the set of mandatory and optional Node Properties and Edges for a specific Node.

### Node-Type StepDirect link to heading(node-type-step)

CPGQL Node-Type Steps are Steps that traverse nodes based on their type. They are represented by a single Directive.

### QueryDirect link to heading(query)

A CPGQL Query is a combination of more than two Directives.

### PolicyDirect link to heading(policy)

A set of valid Policy Language instructions.

### Policy FileDirect link to heading(policy-file)

A textual representation of Policy Language instructions.

### Policy LanguageDirect link to heading(policy-language)

A domain-specific language which contains directives for extending and modifying Code Property Graphs.

### Program CodeDirect link to heading(program-code)

Source representation of a program. Can be a directory with multiple source files, a jar file containing Java Bytecode, an LLVM IR binary or anything similar.

### Program StructureDirect link to heading(program-structure)

The overall form of a computer program which represents its control flow and data structures.

### Repeat StepDirect link to heading(repeat-step)

CPGQL Repeat Steps are Steps which repeat another traversal multiple times. They are represented by one or more Directives.

### ScriptDirect link to heading(script)

A file containing instructions for Ocular to execute.

### Semantic OverlayDirect link to heading(semantic-overlay)

The set of Nodes, Node Properties and Edges that represent Program Structure in a Code Property Graph.

### Security ProfileDirect link to heading(security-profile)

A Code Property Graph Overlay comprised of Nodes that hold information about Security Vulnerabilities in the program represented.

### StepDirect link to heading(step)

CPGQL Steps are combinations of one or more Directives that describe graph traversals in the Code Property Graph Query Language. They are represented by one or more Directives.

### Tagging OverlayDirect link to heading(tagging-overlay)

The set of Nodes, Node Properties and Edges of a Code Property Graph that make up for a higher-level abstract representation of Program Structure.

### TransformationDirect link to heading(transformation)

A Transformation is an operation by which a Code Property Graph is generated from Program Code.

### TraversalDirect link to heading(traversal)

A recipe which, given a set of start nodes, describes a walk in the graph to reach a set of end nodes.

| [Previous Calls](../../sast-and-sca/ocular/cpgql-reference/calls.md) | [Next Execute Scripts on Startup](../../sast-and-sca/ocular/execute-startup-scripts.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

> *We can't get systems right if we don't understand them*
> Leslie Lamport