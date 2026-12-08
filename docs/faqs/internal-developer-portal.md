---
title: "internal-developer-portal"
path: /faqs/internal-developer-portal.md
depth: 1
in_degree: 3
out_degree: 2
images_b64: 0
---
#### How does Harness IDP compare with self-managed Backstage for extensibility and flexibility?Direct link to heading(how-does-harness-idp-compare-against-self-managed-backstage-in-terms-of-extensibility-and-flexibilit)

In Harness IDP we offer the support for [custom plugins](../internal-developer-portal/use-idp/plugins/custom-plugins/overview.md) wherein you could build your own and upload the package in IDP or provide the link to their published package on npm registry.

We support the code customers write and build and deploy it to the IDP on their behalf. This solves most of the use cases customers have that could be supported by extensibility. We are yet to receive the support for [dynamic frontend plugins](https://github.com/backstage/backstage/tree/master/beps/0002-dynamic-frontend-plugins) on Backstage, which is just on the proposal phase also it would be supported along with the new backend and frontend system, most plugins we see in the [Backstage Plugins marketplace](https://backstage.io/plugins) are built out of legacy backend system because that's what most adopters of Backstage are running. Today we support almost all the plugins from marketplace required by our customers and are open for customers request to enable any plugin, usually within one week, that's already on backstage marketplace but isn't available in Harness IDP.

Harness IDP does not yet support [custom entity provider](https://backstage.io/docs/features/software-catalog/external-integrations/#custom-entity-providers) and [custom catalog processors](https://backstage.io/docs/features/software-catalog/external-integrations#custom-processors). In Backstage, these are complex code-level customizations that require TypeScript knowledge.

#### Can we create a resource group containing specific workflows and specific catalogue entries?Direct link to heading(can-we-create-a-resource-group-containing-specific-workflows-and-specific-catalogue-entries)

No. You cannot create a resource group from Software Catalog components. These entities reside in Backstage, and [platform RBAC](../docs/internal-developer-portal/rbac/resources-roles.md) does not apply to them.

#### How do I use git based data-sources in a scorecard to evaluate a repository/file that is not present in the source-location path?Direct link to heading(how-do-i-use-git-based-data-sources-in-a-scorecard-to-evaluate-a-repositoryfile-that-is-not-present)

Users can use the additional annotation `harnessData` in their `catalog-info.yaml` and add the `path` that they want to evaluate in relative to the source-location of the software component which can further be used as an . for eg., if the source location mentioned is `https://github.com/harness/developer-hub` and the `path` added is `/src/service-name/file-name.extension`\(adding the leading slash `/src` is required\) then the final path would be `https://github.com/harness/developer-hub/src/service-name/file-name.extension`.

#### Can I use .md files as a doc?Direct link to heading(can-i-use-md-files-as-a-doc)

Yes we support markdown files in docs, but only if they are present in `mkdocs` format with a `mkdocs.yaml` present in the directory.

#### I have registered a template, but it does not appear on my workflows page.Direct link to heading(i-have-registered-a-new-template-but-it-doesnt-show-up-on-my-workflows-page)

It usually takes 3-5 minutes for IDP to process the entity before it's available to use in the workflows. You can check about failed or processing entities using the devtools plugin.

#### Why did software component registration fail?Direct link to heading(failed-to-register-software-components)

If you cannot find an entity after registering it, check the Devtools Plugin for unprocessed entities. If it is under the **Pending** tab, wait a few minutes for registration to complete. If it is under the **Failed** tab, register the entity again.

#### Can I use RBAC to show workflows only to specific user groups?Direct link to heading(can-we-currently-use-rbac-to-only-show-workflows-to-specific-usergroups)

Workflows inherit the . If you add only specific users, groups, or roles to the pipeline project, only they can trigger the workflow. They can still see the workflow in IDP.

#### What are the supported annotations for CI/CD plugins?Direct link to heading(what-are-the-supported-annotations-for-cicd-plugins)

We only support `harness.io/pipelines` and `harness.io/services` annotations at present, previously supported annotations like `harness.io/serviceid` and `harness.io/project-url` are deprecated, also the annotations should be provided as a key value pair as given in the example below `label: pipeline URL` to avoid the **Failed to construct URL: Invalid URL** error.

#### How can we import teams to Harness IDP from third-party applications?Direct link to heading(how-can-we-import-teams-to-harness-idp-from-third-party-applications)

The teams/groups in Harness IDP are the same as the platform user groups which can be setup today to [sync from third party sources using the SCIM protocol](../harness-platform/use-harness-platform/platform-access-control/add-user-groups.md).

#### As a user how can I rid of Catalog entities for which there is no valid YAML file location a.k.a orphaned entities?Direct link to heading(as-a-user-how-can-i-rid-of-catalog-entities-for-which-there-is-no-valid-yaml-file-location-aka-orpha)

During onboarding into IDP we mass onboard all the services using a `catalog-info.yaml` for each of them and add it to the catalog as an entity. But when we get rid of multiple of those services together or the location where we stored the `catalog-info.yaml` changes for multiple of these entities, it becomes a daunting task to all of these entities individually. To make it easy for users we recommend you to use the catalog deletion API to get rid of such entities.
1. Use .
2. In case the entities are already **orphaned**, you can use the `metadata.uid` to them.
3. In some cases the entities get into the `hasError` state. You can know whether the entity is in orphaned state or `hasError` state, by checking for the **Processing Status** dropdown on the Catalog page
4. Additionally, here is an example [script](https://github.com/harness-community/idp-samples/blob/main/catalog-scripts/identify-and-delete-orphan-entity.py) that finds and delete all the entities that has `NotFoundError`, because the `source-location` for these entities are no more valid \(YAML files moved or renamed\).

[Previous Harness Self-Managed Enterprise Edition FAQs](../faqs/self-managed-ee-faq.md)

Last updated 2 months ago

Was this helpful?
```
harness.io/pipelines: |
  labelA: <harness_pipeline_url>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.