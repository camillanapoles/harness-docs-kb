---
title: "custom-hygiene-misses"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/custom-hygiene-misses.md
depth: 5
in_degree: 4
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The uses data from Jira to calculate hygiene scores.

These scores represent *hygiene misses* in a designated time frame. A hygiene miss means that a ticket in your issue management system was missing an important field, failed to change status while sprint was active, or was assigned to an inactive user.

What constitutes a miss depends on your *hygiene categories*. There are several built-in , and you can add custom hygiene categories by configuring **Custom Hygiene Misses** in your issue management integration.

To add custom hygiene categories:
1. In your **Harness Project**, select the **SEI Module**, and go to your **Account**.
2. Select **Integrations** under **Data Settings**.
3. Find your **Jira** integration and edit it.
4. Select **Add Hygiene Miss Criteria** and configure the new hygiene category:
  - **Name:** Enter a name for the category. This name appears on the Issue Hygiene Report widget along with the category's score.
  - **Field:** Select the Jira field that provides data for this category.
  - **Operator:** Specify the operator, such as **Missing** or **Greater Than**, that determines if there was a hygiene miss for this category.
The **Operator** represents an undesired state for the specified **Field**. For example, if your *desired state* is for the specified **Field** to be populated, then your *undesired state* is that the field is empty. Therefore, you would set the **Operator** to **Missing**.
5. To get scores for custom hygiene categories, you must modify the category **Weights** in your Issue Hygiene Report widgets. Custom categories do not have an initial weight, so you must modify all instances of the widget to include your custom categories in the hygiene score calculations. For detail instructions, go to .

| [Previous Connect with Jira Data Center](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/jira-data-center.md) | [Next Add custom field mapping](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/custom-fields.md) |

Last updated 6 days ago

Was this helpful?