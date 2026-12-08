---
title: "renaming-entities-and-resources"
path: /harness-platform/new-experience/harness-platform-resources/references/renaming-entities-and-resources.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
#### Entities of the same type in the same Project cannot use use Identical IdsDirect link to heading(entities-of-the-same-type-in-the-same-project-cannot-use-use-identical-ids)

Entities of the same type in the same Project can have the same names but must have different Ids. For example, these secrets are both named **foo**, but they have different Ids:

For example, if you try to add a Connector to a Project that already has a Connector with the same Id, you will get an error:

#### You can use the Same Id in Different Orgs and ProjectsDirect link to heading(you-can-use-the-same-id-in-different-orgs-and-projects)

Entities in different Harness Orgs can use identical Ids, and entities in the different Projects in the same Org can use identical Ids.

For information on Organizations and Projects, see [Organizations and Projects Overview](../../../../harness-platform/new-experience/in-harness-new-experience/overview.md).For example, here are two GitHub Connectors with the same names and Ids but in different Harness Orgs:

You can also have identical entities in different Projects in the same Org:

#### Different Types of Entities can have Identical IdsDirect link to heading(different-types-of-entities-can-have-identical-ids)

Two entities of the same type, like Connectors, cannot have identical Ids in the same Project.

Two entities of different types, like Connectors and Pipelines, or even Pipelines and Stages, can have identical Ids in the same Project.

For example, in this Project there are four different types of entities with identical Ids:

#### See alsoDirect link to heading(see-also)
- [Organizations and Projects Overview](../../../../harness-platform/new-experience/in-harness-new-experience/overview.md)
- [Entity Deletion Reference](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-deletion-reference.md)
- [Entity Retention Policy](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-retention-policy.md)
- [Entity Identifier Reference](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)

| [Previous Entity Identifier Reference](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) | [Next Entity retention policy](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-retention-policy.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Entities and Resources in Harness have names and Ids \([entity Identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/harness-entity-reference.md)\). For example, here's a GitHub Connector with the name **scm-hge** and the Id **scmhge**:

Entity Ids are used to refer to Harness entities in [Harness variable expressions](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md).

Ids are immutable once the entity has been created, but names can be changed at any time.

Once the entity is created, you can change the name but the Id remains the same.

There are some important rules to know: