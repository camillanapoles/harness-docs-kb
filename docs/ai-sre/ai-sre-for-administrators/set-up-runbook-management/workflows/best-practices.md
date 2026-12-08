---
title: "best-practices"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/best-practices.md
depth: 4
in_degree: 7
out_degree: 3
images_b64: 0
---
### Use the data pickerDirect link to heading(use-the-data-picker)
- Always use the data picker UI when possible \(avoids typos\)
- The data picker shows only fields available in your configured context
- Hover over fields in the picker to see descriptions
* * *

### Test with sample dataDirect link to heading(test-with-sample-data)
- Use the runbook test mode to validate Mustache variables render correctly
- Test with different incident types to ensure custom fields work as expected
- Verify output from one action can be consumed by the next
* * *

### Handle missing valuesDirect link to heading(handle-missing-values)
- Not all fields are guaranteed to be populated
- Use descriptive defaults: `{{Activity.commander.display_name | default: "Unassigned"}}`
- Consider optional vs. required fields when designing runbooks
* * *

### Keep Mustache syntax cleanDirect link to heading(keep-mustache-syntax-clean)
- Use clear, readable syntax
- Add spacing for readability: `{{Activity.title}}` not `{{Activity.title}}`
- Use consistent formatting across runbooks
* * *

### Document custom fieldsDirect link to heading(document-custom-fields)
- Add descriptions to custom fields in incident type configuration
- Name custom fields clearly \(for example, `error_rate` not `field1`\)
- Document expected values and formats
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Use Mustache templates in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-mustache-runbook-actions.md) to apply these practices.
- Go to [Use CEL in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-cel-runbook-actions.md) to review CEL best practices.
- Go to [Common use cases](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/common-use-cases.md) to review practical examples.

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Use Mustache Templates](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-mustache-runbook-actions.md) | [Next Common Use Cases](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/common-use-cases.md) |

Last updated 10 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.