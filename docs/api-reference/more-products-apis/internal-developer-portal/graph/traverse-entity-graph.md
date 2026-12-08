---
title: "traverse-entity-graph"
path: /api-reference/more-products-apis/internal-developer-portal/graph/traverse-entity-graph.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traverse the catalog entity graph starting from a given entity, following relationships up to a specified depth. Returns a graph structure with nodes and edges.

get

Authorizations

Query parameters

entityRef string Required

The starting entity reference in format kind:account\[.org\[.project\]\]/identifier

relationshipType string\[\]Optional

Relationship types to follow \(repeatable, e.g. ?relationshipType=dependsOn&relationshipType=consumesApi\). If not specified, all relationship types are followed.

kind string\[\]Optional

Entity kinds to include \(repeatable, e.g. ?kind=component&kind=api\). If not specified, all kinds are included.

depth integer · int32 · min: 1 · max: 10 Optional

Maximum depth of traversal \(1-10\). Depth 1 returns immediate neighbors.

Default: `1`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Graph traversal response containing nodes, edges, and metadata

application/json

Response containing the graph traversal results with a normalized structure of nodes and edges

404

Root entity not found

get/v1/graph/entity

```
GET /v1/graph/entity?entityRef=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "nodes": [
  {
   "entityRef": "text",
   "kind": "text",
   "name": "text",
   "type": "text"
  }
 ],
 "edges": [
  {
   "source": "text",
   "target": "text",
   "relation": "text",
   "reverseRelation": "text",
   "depth": 1
  }
 ],
 "metadata": {
  "baseEntityRef": "text",
  "maxDepthReached": 1,
  "totalEdges": 1
 }
}
```
| [Previous Graph](../../../../api-reference/more-products-apis/internal-developer-portal/graph.md) | [Next Groups](../../../../api-reference/more-products-apis/internal-developer-portal/groups.md) |

Last updated 3 minutes ago

Was this helpful?