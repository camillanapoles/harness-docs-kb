---
title: "policy-as-code-faqs"
path: /harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/policy-as-code-faqs.md
depth: 5
in_degree: 2
out_degree: 5
images_b64: 0
---
#### Can we use our own Gatekeeper and have Harness manage Gatekeeper and policies?Direct link to heading(can-we-use-our-own-gatekeeper-and-have-harness-manage-gatekeeper-and-policies)

No, Harness has an internal policy service that manages the policies and evaluates policies against Harness object payloads.

#### Can policies be managed in Git?Direct link to heading(can-policies-be-managed-in-git)

Yes, you can manage policies in Git. To configure this, go to [Configure Git Experience for OPA](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/configure-gitexperience-for-opa.md).

#### Can you reference Harness variables expressions in policies?Direct link to heading(can-you-reference-harness-variables-expressions-in-policies)

No, you cannot reference Harness variable expressions such as `<+service.name>` directly in a policy. You can map a Harness variable expression to a fixed JSON Key in the Governance Policy Step and then evaluate it against a policy. To configure this, go to [Add a Policy step to a pipeline](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/advanced/cd-governance/add-a-governance-policy-step-to-a-pipeline.md).

#### What can I write policies against?Direct link to heading(what-can-i-write-policies-against)

You can now write policies against:
- Pipelines
- Templates
- Connectors
- Secrets
- Feature Flags
- Custom
- Service

Support for the following entities is on our long-term roadmap:
- Service
- Environments
- RBAC

#### Can policy sets be managed in Git?Direct link to heading(can-policy-sets-be-managed-in-git)

No, you cannot manage policy sets in Git.

#### When can policies be evaluated?Direct link to heading(when-can-policies-be-evaluated)

Policies can be evaluated at the following points:
- **On Save:** Policies can be applied via a policy set to a specific object when a user is trying to update or create it. The following object types are supported:
 - Feature Flags
 - Connectors
 - Secrets
 - Templates
 - Pipelines
 - Service

**NOTE**

Policies applied to the Service entity during **On Run** and **On Save** events is currently behind the feature flag `CDS_ENABLE_SERVICE_ON_RUN_OPA_EVAL`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.
- **On Run:** Policies can be applied when a pipeline is running and a value is computed. The following object type is supported:
 - Pipelines
 - Service
- **On Step:** When using the Governance Step, you can evaluate a policy against the JSON that is generated from the step. The following object type is supported:
 - Custom

#### What version of the OPA library does Harness platform use?Direct link to heading(what-version-of-the-opa-library-does-harness-platform-use)

Harness platform uses the Open Policy Agent \(OPA\) library version **0.62.0**.

For more details, you can review [OPA v0.62.0](https://github.com/open-policy-agent/opa/tree/v0.62.0).

#### Can I use http.send in policies evaluated on Harness SaaS?Direct link to heading(can-i-use-httpsend-in-policies-evaluated-on-harness-saas)

No. The Rego network builtins `http.send` and `net.lookup_ip_addr` are supported **only** when the policy set runs on your own infrastructure. Policies evaluated on Harness SaaS cannot use these builtins.

To use HTTP calls or hostname lookups from Rego, configure the policy set to [run in your own environment](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/run-policies-in-your-environment.md). This is supported only for **Pipeline** policy sets with the **On Run** action.

#### How can I tell what policy sets are using my policy?Direct link to heading(how-can-i-tell-what-policy-sets-are-using-my-policy)

Find a full list of your policies for your scope by going to the relevant settings page: **Project Settings**, **Organization Settings**, or **Account Settings**

Then, go to the **Security and Governance** section > **Policies**.

In the top right of this overview page, select **Policies**.

Here you will see a full list of policies, along with the policy store and the number of referenced policy sets for each one. Click the **View** button to open a modal showing the complete list of referenced policy sets.

| [Previous Policy samples](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/sample-policy-use-case.md) | [Next Status Portal](../../../../../harness-platform/new-experience/harness-platform-resources/status-portal.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic addresses some frequently asked questions about Policy as Code support in Harness.