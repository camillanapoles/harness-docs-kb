---
title: "faqs"
path: /internal-developer-portal/use-idp/software-catalog/create-entity/catalog-discovery/custom-integrations/faqs.md
depth: 6
in_degree: 2
out_degree: 6
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**General**

How is a Custom Integration different from Catalog Auto-Discovery?

Catalog Auto-Discovery pulls from a fixed set of supported tools and creates or enriches catalog entities. A Custom Integration works with any tool that can send an HTTP request, and it attaches activity records to entities that already exist rather than creating them.

Go to for a comparison with the Catalog Ingestion API as well.

Does ingesting data change my catalog-info.yaml or entity metadata?

No. Ingested records are stored against the entity and displayed on its page. The entity's `owner`, `name`, and `spec` fields are not modified, and the YAML you authored is untouched.

If you want to change a field on an entity, use the [Catalog Ingestion API](../../../../../../internal-developer-portal/use-idp/software-catalog/integrate-tools/catalog-ingestion-api.md) instead.

Do I need the Initial Configuration that other integrations require?

No. The [Initial Configuration](../../../../../../internal-developer-portal/use-idp/software-catalog/create-entity/catalog-discovery/initial-config.md) covering infrastructure \(Harness Cloud or Kubernetes\), Docker, and sync settings applies to catalog discovery integrations, which run data collection on Harness Cloud or in your cluster. Custom Integrations do not collect anything; your systems push data to Harness, so no infrastructure setup is needed.

Can one integration handle both builds and deployments?

No. Each integration is bound to a single data schema chosen at creation. Create one integration per data kind. A Jenkins pipeline that reports builds, deployments, and security findings pushes to three integrations, which is the intended pattern.

Which tools can I ingest from?

Any tool that can make an authenticated HTTP request or fire a webhook. Common examples are Jenkins, GitHub Actions, and CircleCI for builds and deployments, SonarQube or SonarCloud for quality, scanner plugins for security findings, and PagerDuty for incidents.
* * *

**Setup and configuration**

Should I choose API or Webhook?

It depends on your source tool:
- If the tool can send outbound webhooks, choose **Webhook**. You register the generated URL in the tool and it sends data to Harness on its own, so there is no code for you to write or maintain.
- If the tool cannot send webhooks, choose **API** and push the records yourself from a script or a pipeline step.

What can I change after creating an integration?

You can edit the **Integration Name** and the **Catalog YAML Path** of the Correlation Mapping.

The ingestion mode, data schema, Id, and the Ingested Data Path of the Correlation Mapping are fixed after creation. To change any of those, create a new integration.

When should I use JWT versus HMAC for a webhook?

Use **JWT** if the source tool lets you add custom headers to its webhook, so it can pass a Harness token. Harness then authenticates it like any other Harness API call.

Use **HMAC** if the tool signs its payloads but does not allow custom headers. Harness verifies the signature using the shared secret from the tool. PagerDuty is a common example.

Can I store the HMAC secret in an external secret manager?

No. The HMAC signing secret must be stored in the [Harness Secret Manager](../../../../../../harness-platform/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md). Third-party secret managers are not supported for this field.

Where do I get the HMAC secret?

It depends on the tool:
- Tools that generate the secret for you, such as PagerDuty, issue it when you add the webhook and do not accept your own value. Create the webhook there first, copy the secret into a [Harness text secret](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md), then select that secret while configuring the integration.
- Tools that let you supply the secret, such as GitHub, accept a value you choose. Create the [Harness text secret](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) first, then paste the same value into the tool's webhook settings.

Tools in the first group often display the secret only once, so store it immediately.
* * *

**Correlation and linking**

What should I map in Correlation Mapping?

Map a value the sending system already knows to the catalog path that holds the same value. A CI pipeline knows the service name and repository URL it is building, so mapping `service` to `metadata.name` is a reliable choice.

Matching is exact. Partial matching, pattern matching, and other operators are not supported.

Should I use Correlation Mapping or entity\_ref?

Prefer Correlation Mapping. It is configured once on the integration and works without the sender knowing anything about IDP.

Use `entity_ref` only when the sending system genuinely knows the entity reference, such as `component:default/payment-service`. Most pipelines do not.

Why does nothing appear on the entity page after my data ingests successfully?

Work through these in order:
1. **Layout not configured** - This is the most common cause. A tab for that data kind must be added to the entity layout. Go to .
2. **Correlation did not match** - Matching is exact, so confirm the value your payload sends is identical to the value at the catalog path, with no case or formatting differences.
3. **No entity linkage at all.** If the integration has no Correlation Mapping and your records carry no `entity_ref`, records are stored but not linked to any entity and will never appear on a page. Add `entity_ref` directly to the payload to bypass correlation entirely. Find the correct value on the entity's detail page under **Identity → entityRef**, for example `component:account/sampleservice`.
4. **Scope mismatch** - An entity cannot see integrations created in a different project. Go to .

Can an account-level integration send data to entities in a project?

Yes. Entities can use integrations at their own scope and at any parent scope, so an account-level integration reaches entities in every organization and project. An integration created inside one project, however, is not available to entities in another project.
* * *

**Data ingestion**

How do I update a record instead of creating a duplicate?

Send the same `identifier`. Harness treats `identifier` as the record's key, so a second push with a matching identifier updates the existing record.

This is how a build reports `RUNNING` and then `SUCCESS` as one record, and how an incident moves from triggered to resolved in place.

What happens if I map identifier to a value that is not unique?

Records sharing that value overwrite each other, and you lose data. Always map `identifier` to something genuinely unique and stable in the source system, such as an incident ID or a build run ID.

Can I ingest without an identifier?

Only with the **Custom** schema, where `identifier` is optional. If you omit it, Harness assigns each record an internal ID and those records cannot be updated by a later push. Every push creates a new record.

The six out-of-the-box schemas require `identifier`.

Why was my record rejected?

Open the and look for an `Entity rejected` event. Its description gives the reason, most commonly a schema validation failure because a required field is missing or has the wrong type.

For webhook integrations, also verify the payload mapping against a real payload from the tool. Payload shapes often differ between event types, so a mapping that works for one event can fail for another.

How do I make a record link back to the source tool?

Include a `url` field in the record. The record name becomes a link to that URL on the entity page, letting users jump from a row straight to the build, incident, or report in the original tool.
* * *

**Data management**

What is the difference between suspending and deleting?

**Suspend** stops ingestion and keeps your history. New data is rejected, and data already ingested still appears in the catalog. You can re-enable at any time.

**Delete** removes the integration configuration, the data ingested through it, and its event history. It cannot be undone.

Use Suspend when a source is misbehaving and you want to stop the flow without losing what you have.

Does deleting an integration delete my catalog entities?

No. Entities are unaffected. Only the records that this integration contributed are removed, so its tab stops showing that data.

Can I delete individual records?

Yes, for API-based integrations, using the Delete endpoint on the **Overview** tab. You can delete by identifier, by entity, or by type, using one filter per request. Go to .

Webhook-based integrations do not expose a delete endpoint. To remove their data, delete the integration.

Why does my integration not expose a Delete endpoint?

Delete is available for API-based integrations only. Webhook-based integrations show just the webhook URL on the Overview tab.
* * *

**Data display**

How do I change which columns appear on the entity page?

Edit the integration and adjust the **Column** selections in the . Only selected fields become columns. Every field remains visible in the record details panel, so leaving a field unselected hides it from the table without losing it.

Why do I not see the Integration or Type filter on the tab?

Both filters appear only when they would be useful. The **Integration** filter appears when more than one integration has contributed data of that kind to the entity. The **Type** filter appears when the ingested records carry a `type` value.

Can I show data from several integrations in one tab?

Yes, and this happens automatically. A tab is bound to a data kind rather than to a specific integration, so every integration pushing that kind of data to the entity appears in the same tab, with the Integration filter available to separate them.

| [Previous View data in the catalog](../../../../../../internal-developer-portal/use-idp/software-catalog/create-entity/catalog-discovery/custom-integrations/view-data-in-catalog.md) | [Next Metrics](../../../../../../internal-developer-portal/use-idp/software-catalog/create-entity/catalog-discovery/custom-integrations/custom-metrics.md) |

Last updated 2 months ago

Was this helpful?