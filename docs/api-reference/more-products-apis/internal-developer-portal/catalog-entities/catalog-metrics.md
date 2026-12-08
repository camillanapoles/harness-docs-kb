---
title: "catalog-metrics"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-entities/catalog-metrics.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Metrics of the catalog for the same filters as the entity list \(all of them, apart from sorting and paging\): multi-value filters match ANY of their values, and different filters are ANDed. Returns two metrics. CATALOG\_ENTITIES\_COUNT has the Total number of matching entities across the requested catalog types. CATALOG\_UNOWNED\_ENTITIES\_COUNT has the Total number of those that have no owning team, that is no approved owner edge to a glossary:team entity; it never exceeds the first. With a team filter every match is owned, so it is 0. A type that does not have a filtered field cannot match it and is left out.

get

Authorizations

Query parameters

entity\_type string\[\]Optional

Full entity type ids as returned by /v1/catalog-types \(e.g. glossary:service\). Repeat the parameter for several. Every catalog type of the account when omitted.

name string · max: 200 Optional

Case-insensitive match on the entity name. The term is split on whitespace and - \_ . : / into at most 10 tokens \(only the first 100 characters are used\); every token must appear in the name, in the order given, with any text between them. For example, pay api matches payment-api-service but api payment does not.

lifecycle string\[\]Optional

Only entities with any of these lifecycles. Repeat the parameter for several.

tag string\[\]Optional

Only entities carrying any of these tags. Repeat the parameter for several.

integration\_type string\[\]Optional

Only entities seeded by any of these integration types \(e.g. cd, github\), as listed by /v1/catalog-types/filters. Repeat the parameter for several.

team string\[\]Optional

Only entities owned by any of these teams, given as the entity ids of glossary:team entities. Repeat the parameter for several \(at most 100\). Types with no ownership relationship to a team are left out.

last\_updated\_after integer · int64 Optional

Only entities last updated strictly after this time, in epoch milliseconds. Entities with no last-updated time never match it.

last\_updated\_before integer · int64 Optional

Only entities last updated strictly before this time, in epoch milliseconds. Entities with no last-updated time never match it.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

The metrics.

application/json

metricName string Required

400

An entity type that cannot be listed.

403

The caller lacks the idp\_catalog\_view permission.

404

A requested entity type is not a catalog type of the account.

502

The UDP schema service or the query service is unavailable or not configured.

get/v1/catalog/metrics

```
GET /v1/catalog/metrics HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "metricName": "text",
  "metricValue": {
   "ANY_ADDITIONAL_PROPERTY": 1
  }
 }
]
```
| [Previous Update the lifecycle and tags of a catalog entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities/update-the-lifecycle-and-tags-of-a-catalog-entity.md) | [Next List catalog entities](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities/list-catalog-entities.md) |

Last updated 3 minutes ago

Was this helpful?