---
title: "use-cel-triggers"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/use-cel-triggers.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
### Access CEL mode in triggersDirect link to heading(access-cel-mode-in-triggers)

To switch a trigger from Rule mode to CEL mode:
1. Open your runbook and go to the **Triggers** tab.
2. Click **\+ New Trigger** or edit an existing trigger.
3. In the conditions section, look for the **Rule/CEL toggle** or mode selector.
4. Select **CEL mode**.
5. The UI switches to show `${{}}` delimiters with a text input area.
6. Type your CEL boolean expression.
7. The input provides syntax highlighting for CEL keywords and operators.
* * *

### CEL trigger syntaxDirect link to heading(cel-trigger-syntax)

CEL trigger conditions must evaluate to a boolean \(`true` or `false`\). When the expression evaluates to `true`, the runbook executes.

**Basic structure**:

The `${{}}` delimiters are displayed in the UI but you only need to write the expression inside them.
* * *

### Available data in trigger conditionsDirect link to heading(available-data-in-trigger-conditions)

**Incident-based triggers** can access:

**Alert-based triggers** can access:
* * *

### Common CEL trigger patternsDirect link to heading(common-cel-trigger-patterns)

The examples in this section use `affected_users`, `source`. These are custom fields, not built-in fields. They resolve only if your incident or alert template has a field with that exact field ID, so replace them with your own field IDs.

**Severity and environment**:

**Multiple severities**:

**Service pattern matching**:

**Complex multi-condition logic**:

**Alert source filtering**:
* * *

### CEL trigger examples by use caseDirect link to heading(cel-trigger-examples-by-use-case)

The examples in this section use `error_rate`. These are custom fields, not built-in fields. They resolve only if your incident or alert template has a field with that exact field ID, so replace them with your own field IDs.

**1. Critical production incidents only**:

**2. High-severity incidents in any environment**:

**3. Payment service issues**:

**4. Production issues affecting multiple users**:

**5. Database incidents requiring immediate escalation**:

**6. API errors above threshold**:

**7. Unassigned critical incidents**:

**8. Multi-service outages**:

**10. Customer-impacting incidents**:
* * *

### CEL versus Rule mode comparisonDirect link to heading(cel-versus-rule-mode-comparison)

**Rule mode example**:
- Condition Type: ALL
- Field: severity
- Operator: equals
- Value: "0"
- AND
- Field: tags
- Operator: contains
- Value: "production"

**Equivalent CEL expression**:

**Rule mode limitations overcome by CEL**:
- Cannot use regex matching. CEL: `.matches()`
- Cannot check multiple values efficiently. CEL: `in ["0", "1"]`
- Cannot perform calculations. CEL: `(errors / total) > 0.05`
- Cannot check null values. CEL: `owner != null`
- Limited string operations. CEL: `.contains()`, `.startsWith()`, `.endsWith()`
* * *

### Trigger frequency with CELDirect link to heading(trigger-frequency-with-cel)

CEL conditions work with all trigger frequency options:

**Activity Created**:

**Activity Updated**:

**Key Event Created**:

**ACTIVITY UPDATED WITH CEL**

Using "Activity Updated" with CEL evaluates the expression on every field change. This can cause frequent trigger evaluations. Use specific field-change logic or narrow your CEL condition to reduce execution frequency.
* * *

### Troubleshooting CEL triggersDirect link to heading(troubleshooting-cel-triggers)

Trigger not activating when expected

Check your condition returns a boolean, not a value. Activity.severity returns a string, not a boolean. Use Activity.severity.id == "0" to return true or false. Verify the condition is true when the trigger should fire.

Syntax validation errors when saving trigger

Use == for comparison, not single =. Check for unclosed strings, missing parentheses, or typos in field names. Use the Activity. prefix. The error message shows the position of the syntax error.

Field not found errors in trigger execution logs

Verify the field name matches exactly \(case-sensitive\). Use the Activity. prefix. For custom fields, make sure they exist on the incident or alert type. Check for typos like Activity.severty instead of Activity.severity.

Null pointer errors in trigger execution

Add null checks before accessing fields: Activity.commander \!= null && Activity.commander.email.contains\( "@example.com"\). Custom fields and optional fields may be null or missing.

Regex pattern not matching expected incidents

Escape special characters with backslashes. Use ^ for start and $ for end. Test your regex pattern separately. Example: Activity.impacted\_services.exists\(s, s.name.matches\("^payment-api\\\\."\)\) with escaped dot.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Create dynamic content](../../../../ai-sre/ai-sre-for-administrators/get-started/expression-languages.md) to review the complete CEL syntax reference, additional operators, and advanced patterns.
- Go to [Create runbook triggers](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/create-trigger.md) to learn about trigger configuration.
- Go to [Use Mustache templates in runbooks](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/overview.md) to learn about accessing incident and alert data in runbook actions.

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Create Triggers](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/create-trigger.md) | [Next Trigger on Key Events](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/key-events.md) |

Last updated 7 days ago

Was this helpful?
```
${{Activity.severity.id == "0" && Activity.tags.exists(t, t == "production")}}
```
```
Activity.id
Activity.title
Activity.severity.id   // "0", "1", "2", "3", "4"
Activity.severity.label // Display label, such as the name shown in the UI
Activity.status
Activity.impacted_services
Activity.tags
Activity.commander
Activity.created_at
Activity.activity_url
Activity.custom_field_name  // Any custom fields
```
```
Activity.title
Activity.description
Activity.priority.id      // p1_critical, p2_error, p3_warning, p4_info
Activity.status
Activity.deduplication_id
Activity.monitoring_link
Activity.started_at
Activity.custom_field_id  // Any field you add to the alert template, by field id
```
```
Activity.severity.id in ["0", "1"]
```
```
Activity.impacted_services.exists(s, s.name.matches("^payment-.*"))
```
```
(Activity.severity.id in ["0", "1"] && Activity.tags.exists(t, t == "production")) ||
Activity.affected_users > 5000 // custom field
```
```
Activity.source == "datadog" && Activity.priority.id == "p1_critical" && Activity.impacted_services.exists(s, s.name.matches("^prod-.*")) // custom field
```
```
Activity.impacted_services.exists(s, s.name.matches("^(payment|billing)-.*"))
```
```
Activity.tags.exists(t, t == "production") && Activity.affected_users > 100 // custom field
```
```
Activity.impacted_services.exists(s, s.name.matches(".*-db$")) &&
Activity.severity.id in ["0", "1"] &&
Activity.tags.exists(t, t == "production")
```
```
Activity.source == "datadog" && // custom field
Activity.error_rate > 0.05 && // custom field
Activity.impacted_services.exists(s, s.name.matches(".*-api$"))
```
```
Activity.severity.id in ["0", "1"] &&
!has(Activity.commander)
```
```
Activity.severity.id == "0" &&
size(Activity.impacted_services) > 3
```
```
Activity.severity.id in ["0", "1", "2"] &&
Activity.tags.exists(t, t == "production") &&
Activity.tags.exists(t, t == "customer-impact")
```
```
// Triggers when new incident created AND condition is true
Activity.severity.id == "0" && Activity.tags.exists(t, t == "production")
```
```
// Triggers on ANY field update when condition is true
Activity.status == "resolved"
```
```
// Triggers when key event created AND condition is true
Activity.severity.id in ["0", "1"]
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CEL \(Common Expression Language\) expressions provide conditional logic for trigger conditions that go beyond simple field comparisons.

CEL expressions cannot be tested or previewed before they execute. Syntax validation occurs when you save, but runtime errors only appear in execution logs. Test triggers in non-production environments first.

**FEATURE FLAG REQUIRED**

CEL expression mode requires the `IR_CEL_CONDITIONS` feature flag. Contact your Harness account team to enable this feature.