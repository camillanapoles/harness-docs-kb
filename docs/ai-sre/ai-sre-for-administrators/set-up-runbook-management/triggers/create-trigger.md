---
title: "create-trigger"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/create-trigger.md
depth: 4
in_degree: 5
out_degree: 3
images_b64: 0
---
### Create triggersDirect link to heading(create-triggers)

#### Step 1: Access trigger configurationDirect link to heading(step-1-access-trigger-configuration)

Open the trigger configuration interface for your runbook:
1. Open your existing runbook in the Harness AI SRE platform.
2. Click the **Triggers** tab in your runbook editor.
3. This opens the trigger configuration interface.

#### Step 2: Create a new triggerDirect link to heading(step-2-create-a-new-trigger)

Start the trigger creation wizard:
1. Click **\+ New Trigger** to begin the trigger setup process.
2. This opens the trigger creation wizard.

#### Step 3: Choose a trigger templateDirect link to heading(step-3-choose-a-trigger-template)

Select a template and incident type for the trigger:
1. Select the **Incident Type** template from the available options.
2. Select the specific **Incident Type** from the drop-down menu.
3. The selected incident type determines which fields and values are available for condition configuration.
4. This selection affects what data you can use when setting up trigger conditions.

#### Step 4: Define trigger conditionsDirect link to heading(step-4-define-trigger-conditions)

Set the condition logic and evaluation frequency:
1. **Choose condition type:** Select either **ALL** or **ANY** for your condition logic:
  - **ALL:** All conditions must be met for the trigger to activate
  - **ANY:** Any one of the conditions can activate the trigger
2. **Set frequency:** Select when the trigger should evaluate:
  - **Activity Created:** Trigger when new incidents are created
  - **Activity Updated:** Trigger when incidents are updated
  - **Key Event Created:** Trigger when key events are added to incidents
3. **Add conditions:** Click to add specific field-based conditions for more precise triggering.

#### Step 5: Configure additional conditionsDirect link to heading(step-5-configure-additional-conditions)

To add more specific conditions beyond the basic frequency setting:
1. **Select field:** Select the incident field you want to monitor from the drop-down.
  - Fields available depend on the incident type selected in Step 3
  - Options include standard incident fields and custom fields for that incident type
2. **Choose comparison type:** Select what aspect of the field to monitor:
  - **Old Values:** Compare against the previous value of the field
  - **New Values:** Compare against the current/new value of the field
  - **Changed Field:** Trigger when the field value changes \(regardless of specific values\)
3. **Select comparator:** Select how to compare the field value:
  - **Equals:** Exact match with the specified value
  - **Contains:** Field contains the specified text
  - **Greater Than/Less Than:** Numeric comparisons
  - **Other operators:** Based on field type and requirements
4. **Enter value:** Provide the value to compare against.
5. **Repeat:** Add multiple conditions as needed using the ALL/ANY logic set in Step 4.

#### Step 6: Save and activateDirect link to heading(step-6-save-and-activate)

Save the trigger and confirm it works as expected:
1. **Review configuration:** Verify all trigger settings are correct.
2. **Save trigger:** Click **Save** to create the trigger.
3. **Test trigger:** Test the trigger by creating dummy conditions that match your configuration.
4. **Monitor execution:** Track trigger performance and effectiveness once activated.

Configure Triggers for Runbooks

Follow this interactive guide to configure triggers that automatically execute your runbooks based on specific conditions and events.

**Severity field values**

Harness AI SRE uses numeric string values for severity levels. When configuring trigger conditions, use these exact string values:

Value

Label

Severity Level

`"0"`

SEV0:Critical

Highest severity

`"1"`

SEV1:Major

High severity

`"2"`

SEV2:Moderate

Moderate severity

`"3"`

SEV3:Minor

Low severity

`"4"`

SEV4:Cosmetic

Lowest severity

**Example trigger condition:**

To trigger on critical incidents, use:

To trigger on major incidents, use:

**Supported comparison operators**

Because severity values are strings, only certain comparison operators work correctly.

**Supported operators for severity \(string field\):**
- `=`**\(Equals\)**: Match exact severity level
- `!=`**\(Does not equal\)**: Match all except specified severity level
- `CONTAINS`: Match if severity string contains specified text
- `DOES_NOT_CONTAIN`: Match if severity string does not contain specified text

**Unsupported operators for severity \(string field\):**
- `>`**\(Greater than\)**: Does not work with string values
- `<`**\(Less than\)**: Does not work with string values
- `>=`**\(Greater than or equal to\)**: Does not work with string values
- `<=`**\(Less than or equal to\)**: Does not work with string values

You cannot use `severity > "2"` to match SEV0 and SEV1. This comparison does not work because severity is stored as a string, not a number.

**Match multiple severity levels**

To trigger on multiple severity levels \(for example, SEV0 OR SEV1\), use one of these approaches:

**Option 1: Multiple conditions with OR logic**

Create separate conditions and set the condition match type to **Match Any** \(OR\):
1. Add first condition: `severity = "0"`.
2. Add second condition: `severity = "1"`.
3. Set match type to **Match Any** \(OR\).

The trigger activates when the incident severity is either "0" or "1".

**Option 2: Multiple triggers**

Create separate triggers for each severity level within the same runbook assignment. Each trigger handles one severity level independently.

**Alternative severity naming conventions**

The system accepts alternative severity names from integrations like FireHydrant and PagerDuty. These values are automatically mapped to numeric severity strings:

Alternative Names

Mapped Value

`SEV0`, `SECURITY0`, `CUSTOMER-P0`

`SEV1`, `INTERNAL-PROD`, `SECURITY1`, `CUSTOMER-P1`

`SEV2`, `DEPLOYMENT`, `SECURITY2`

`SEV3`, `INTERNAL-NONPROD`, `MAINTENANCE`

Any other value

When incidents are created from external integrations, the severity value is normalized to the numeric string format automatically.
* * *

### Next stepsDirect link to heading(next-steps)

Now that you have created a trigger, you can configure advanced logic and test your automation.
- Go to [Use CEL expressions in runbook triggers](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/use-cel-triggers.md) to use CEL for advanced trigger conditions.
- Go to [Advanced trigger scenarios](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/advanced-scenarios.md) to learn about complex trigger patterns.
- Go to [Troubleshooting triggers](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/troubleshooting.md) to resolve common trigger issues.

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Overview](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/overview.md) | [Next Use CEL in Runbook Triggers](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/use-cel-triggers.md) |

Last updated 7 days ago

Was this helpful?
```
severity = "0"
```
```
severity = "1"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.