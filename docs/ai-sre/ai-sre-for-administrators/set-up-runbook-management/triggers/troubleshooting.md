---
title: "troubleshooting"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/troubleshooting.md
depth: 4
in_degree: 2
out_degree: 4
images_b64: 0
---
### Troubleshooting triggersDirect link to heading(troubleshooting-triggers)

Trigger not activating for severity-based conditions

Verify you are using numeric string values for severity \(for example, severity = '0' for SEV0:Critical, not severity = 0 or severity = 'SEV0'\). Check that you are using supported comparison operators \(=, \!=, CONTAINS, DOES\_NOT\_CONTAIN\) and not numeric operators \(>, <, >=, <=\) which do not work with string fields.

Trigger with severity greater than condition does not work

Severity values are stored as strings, not numbers. You cannot use > or < operators with severity. To trigger on multiple severity levels \(for example, SEV0 or SEV1\), create separate conditions with severity = '0' and severity = '1', then set the match type to Match Any \(OR\).

Trigger not activating for any incidents despite correct configuration

Verify trigger conditions match actual event data. Check the incident type selected in the trigger matches the incidents you are creating. Test triggers with realistic scenarios before deployment. Review the trigger execution logs for error messages.

Trigger activating too frequently or causing performance issues

Optimize trigger conditions and reduce evaluation frequency. Add more specific conditions to narrow the trigger scope. Consider using Activity Updated frequency only when necessary, as it evaluates on every field change. Review and refine conditions regularly based on trigger execution patterns.

CEL trigger condition syntax error when saving

Check for common CEL syntax errors: use == for comparison not =, close all strings with matching quotes, use correct field names \(case-sensitive\), ensure boolean expression returns true or false. The error message indicates the position of the syntax error. Verify field names match exactly: use Activity.severity.id, not Activity.severity.

CEL trigger condition does not activate even though condition seems correct

Verify the CEL expression returns a boolean \(true/false\), not a value. Check that field names match exactly \(case-sensitive\). Add null checks for fields that may not always be present: has\(Activity.commander\) && Activity.commander.email == "value". Test the condition with actual incident data. Check execution logs for runtime errors.

CEL trigger runtime error: No such field

The field you are referencing does not exist or is null. Verify the field name is spelled correctly and exists in your incident or alert type. Add null safety checks before accessing custom fields. Check that you are using the Activity. namespace, which covers both incidents and alerts.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Create dynamic content](../../../../ai-sre/ai-sre-for-administrators/get-started/expression-languages.md) to review complete CEL syntax and troubleshooting.
- Go to [Create runbook triggers](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/create-trigger.md) to review trigger configuration basics.
- Go to [Trigger overview](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/overview.md) to understand trigger fundamentals.

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Best Practices](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/advanced-scenarios.md) | [Next Configure Inputs and Outputs](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/configure-inputs-outputs.md) |

Last updated 24 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.