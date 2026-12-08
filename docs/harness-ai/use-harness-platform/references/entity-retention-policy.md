---
title: "entity-retention-policy"
path: /harness-ai/use-harness-platform/references/entity-retention-policy.md
depth: 3
in_degree: 6
out_degree: 5
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)

Go to these related references for more on entity identifiers and deletion:
- [Entity Identifier Reference](../../../harness-ai/use-harness-platform/references/entity-identifier-reference.md)
- [Harness Entity Reference](../../../harness-ai/use-harness-platform/references/harness-entity-reference.md)
- [Entity Deletion Reference](../../../harness-ai/use-harness-platform/references/entity-deletion-reference.md)

| [Previous Entity name and Id rules](../../../harness-ai/use-harness-platform/references/renaming-entities-and-resources.md) | [Next Permissions and ports for Harness connections](../../../harness-ai/use-harness-platform/references/permissions-and-ports-for-harness-connections.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic lists the Harness entity retention policy.

#### Retention policy defaultsDirect link to heading(retention-policy-defaults)

All Harness entities share the same retention policy. You can change the retention policy.

The default retention policy for deleted entities is 6 months. This includes entity Ids.

#### Reduce the retention policyDirect link to heading(reduce-the-retention-policy)

You can’t reduce the retention policy below the default of 6 months.

You can reduce a policy that is greater than 6 months.

If you reduce the retention policy, it effects existing entities. If existing entities current timestamp is longer than the newly defined policy they are removed from Harness.

#### Extend the retention policyDirect link to heading(extend-the-retention-policy)

You can extend the retention policy by contacting Harness.

If you extend the retention policy:
- The new retention policy applies on all entities. You can’t have different policies per Project, Pipeline, etc.
- The new retention policy will affect all existing entities and their retention will be extended by the new policy. An extended retention policy does not affect newly created entities only.