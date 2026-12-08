---
title: "session-identification"
path: /web-application-and-api-protection/settings/discovery/user-attribution-and-session-identification/session-identification.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will understand:
- What is Session Identification, and how is it useful for tracking user behavior and detection in your application ecosystem.
- How to configure Session Identification rules using request/response fields, conditions, and transformations.
- How to view and manage Session Identification rules.
- How is the Session Identification Rule ID mapped, and how can you use it to validate your rules.
* * *

## Session Identification overviewDirect link to heading(session-identification-overview)

Session identification is the **process of extracting unique IDs** from API traffic that represent a user’s session.

### Session ID locationsDirect link to heading(session-id-locations)

Session IDs can be located in various parts of an API request or response, including headers, cookies, query parameters, and request or response bodies.

### Session ID captureDirect link to heading(session-id-capture)

During a user's interaction with your application, the session ID remains constant across multiple API calls. RPA captures these IDs from incoming requests as *Client Session IDs*, which are the actual values present in the traffic. Depending on the user behavior, RPA processes these client session IDs in the following ways:
- If the session remains active without a refresh, the **Client Session ID** is used as the **Session ID**.
- If the user refreshes the session during an interaction, the Client Session ID changes. In this case, RPA intelligently correlates the multiple **Client Session IDs** into a single **Session ID** that represents a continuous session.

This ensures seamless tracking of the user’s session, even if new IDs are generated, providing a more accurate view.

Harness shows both *Client Session IDs* and *Session ID* on the **Analytics** → **Explorer** page. Go to for details.
* * *

## Benefits of Session IdentificationDirect link to heading(benefits-of-session-identification)

Setting up session identification and enabling rules provides you with the necessary visibility into the API interactions within user sessions in your application ecosystem. It helps you in the following ways:
- **Track User Behavior and Analytics**: Understand and trace the sequence and how a user interacts with your APIs during a session.
- **Anomaly** **Detection**: Identify risks and session misuse by reusing tokens post-session expiration.
- **Enforce Protection Policies**: Use the session-based information to create and apply policies that detect threats, such as Broken Object-Level Authorization \(BOLA\).
* * *

## Configure Session IdentificationDirect link to heading(configure-session-identification)

To configure session identification, complete the following steps:

### Step 1: Define the Session Identification rule detailsDirect link to heading(step-1-define-the-session-identification-rule-details)
1. Navigate to **Settings \(****\) → User Attribution → Session Identification** tab, and click **\+ Add Session Identification**.
2. Specify the following details:
  - **Name**: A name for rule identification.
  - \(Optional\) **Description**: A description of what the rule does.
3. Define the **Scope** by selecting or specifying the following:
  - **Environment**: The environment\(s\) where you want the rule to apply. Default: *All Environments*.
  - **Services**: All or specific services where you want the rule to apply. Default: *All Services*.
**New services in scope**
When you select *All Services*, Harness automatically adds any new services added in the future to the scope.
  - \(Optional\) **URL Regexes**: Granular scoping of session identification according to your requirements.

### Step 2: Define the session identifier\(s\)Direct link to heading(step-2-define-the-session-identifier-s)
1. Select the **Request** or **Response** where you want Harness to find the session ID.
2. \(Optional\) Click **\+ Add Condition** to add one or more conditions that RPA should evaluate before extracting the ID.
**Multiple conditions**
If you add more than one condition, Harness performs an *AND* operation between them, which means that all conditions must be satisifed before the next steps are evaluated.
3. Select the specific **Location**, **Key**, **Operator**, and **Value** from which RPA can extract the session token.
4. \(Optional\) Click **Add Value Transformation \+** to add either of the following custom transformations:
  - **Regex Capture Group**: Enables you to extract specific parts of a string or value that match the pattern you define.
  - **Base64 Decoder**: Enables you to convert encoded Base64 data back to its decoded or original format.
  - **JSON Path**: Enables you to navigate and select a specific key within a nested JSON structure.
  - **JWT Payload Claim**: Enables you to extract the attribute in the JWT payload.
5. \(Optional\) Select the **Obfuscate Session Token Value** checkbox for the session ID post-extraction.
6. \(Optional\) Set **Token Expiration** to define session expiry:
7. **JWT-Based**: RPA automatically derives expiry from the JWT token’s `exp` attribute.
8. **Attribute Based** \(For **Response** only\):
  1. Select the specific **Location**, **Key**, **Operator**, and **Value** from which RPA can extract the session expiry.
  2. Click **Add Value Transformation \+** to add a custom transformation. The available options are similar to those listed in Step 4 above.
  3. Select the **Token Expiration Format** that Harness can use to decode the token expiration:
   - **Duration in Milliseconds**: Specifies the lifetime duration of a session, for example, *60000* for *60* seconds. The session is valid for the specific milliseconds from the time it was first observed.
   - **Duration in Seconds**: Similar to the above, expressed in seconds, for example, *60* for *60* seconds. The session is valid for the specified number of seconds from the time it was first observed.
   - **Timestamp Epoch in Milliseconds**: Specifies the UNIX timestamp represented as milliseconds, for example, *1716297600000*.
   - **Timestamp Epoch in Seconds**: Similar to the above, expressed in seconds, for example, *171629600*.
9. Click **\+ Add Identifier** at the top of the section and add more identifiers, according to your requirements.

### Step 3: Review and saveDirect link to heading(step-3-review-and-save)
1. At the bottom of the page, click **Review**.
2. Verify the details you specified in Steps 1 and 2 above.
3. At the bottom of the page, click **Submit**.

To view the session identification rule you created, see the section below.
* * *

## View and manage Session Identification rulesDirect link to heading(view-and-manage-session-identification-rules)

The following list highlights the available information and action for each session identification rule that you configure:
- **Name**: The name of the session identification rule you specified during creation.
- **Environment**: The environments in which the rule is applicable.
- **Services**: The services on which the rule is applicable.
- **Session Identifiers**: The count of identifiers \(request and response\) added to the rule during creation.
- **Rule ID**: The unique ID for the Session Identification rule. For information on how Harness maps this rule ID in the platform, go to .
- **Status**: The current status \(enabled or disabled\) of the rule. While all rules are enabled by default post-creation, you can disable them according to your requirements.
- **Additional Actions**: Click the **Ellipse** \(\) icon corresponding to a rule to **Edit**, **View**, or **Delete** a rule.
**Rule deletion**
A rule, once deleted, cannot be restored.

### Default Session Identification rulesDirect link to heading(default-session-identification-rules)

Harness adds three default Session Identification rules to every tenant. Each rule obfuscates the value of the request header that matches its name:
- **Default: remember\_token**
- **Default: session**
- **Default: authorization**

Default rules have a higher priority than Data Classification rules. Go to to learn more.

**Edited and custom rules**

User-created Session Identification rules run after Data Classification rules. The same priority applies to default rules that you edit, as Harness treats them as user-created rules.
* * *

## View extracted session IDsDirect link to heading(view-extracted-session-ids)

You can view the extracted Client Session IDs and Session ID in the **Analytics** → **Explorer** → **Endpoint Traces** → **Results** section.

Harness provides two ways to access the IDs:
- **Table Columns**: View the *Client Session IDs* and *Session ID* columns directly in the **Results** table. If these columns are not visible by default, click any column header, select **Edit Columns**, and add the required columns.
- **Trace Attributes**: Expand any trace entry and navigate to the **Attributes** tab under it. The extracted session ID is shown under the key format: `traceableai.session.<rule_id>.<session_identifier_index>.id`.
For information on how Harness maps this field, go to .

**Multiple client session IDs**

If multiple client session IDs are extracted, Harness shows them in both the **Table Columns** and the **Attributes** tab.
* * *

## Identification rule mappingDirect link to heading(identification-rule-mapping)

This section discusses the following:
- Difference between session identifiers and session IDs.
- How Traceable correlates the identification rule, session identifiers, and session ID, along with an example.
- How and where can you view the mapped session IDs

### Session identifiers and session IDsDirect link to heading(session-identifiers-and-session-ids)

In Session Identification, session identifiers and session IDs are crucial parameters that determine how Harness tracks user activity across API calls.

A **session identifier** defines where RPA should search in the API traffic to extract session-related data. This can be a specific location, such as a header, a cookie, or a query parameter within the request or response. You can define one or more session identifiers while creating a session identification rule. Go to for details.

A **session ID** is the actual value that RPA extracts from the location defined in the session identifier.

For example, if you configure a session identifier having the location as the `Authorization` header, RPA extracts the session ID from the incoming traffic. This can be a value such as `e1ab12d3-123d-e2de-a12f-d1ab5cde789f`. RPA uses these session IDs to correlate and track user activity.
* * *

## Session ID mappingDirect link to heading(session-id-mapping)

Each session identification rule configured in Harness is assigned a unique **Rule ID**, which is visible on the **Session Identification** page. This Rule ID helps you trace how Harness extracts and highlights session IDs.

When you create a rule with multiple session identifiers, Harness assigns an index value to each identifier in the following manner:
- The first session identifier is assigned the index `0`.
- The second identifier is assigned the index `1`.
- The third identifier is assigned the index `2`.

This indexing continues incrementally for each identifier you add to a rule. This index serves as a reference to help you trace the identifier that Harness used to extract the session ID.

Once you create a rule, Harness uses a standardized format to map the extracted session IDs. The mapping is as follows:

In the above mapping:
- `<rule_id>` is the unique rule ID for the session identification rule.
- `<session_identifier_index>` is the index of the session identifier within the above rule.

You can view these mapped session IDs in the **Analytics** → **Explorer** page. Go to for details.
* * *

### Session ID mapping exampleDirect link to heading(session-id-mapping-example)

Consider a session identification rule with the following Rule ID:

This rule contains three session identifiers:
- Index `0`: The `Request Header` key equals `authorization_token`
- Index `1`: The `Response Cookie` key equals `SESS_ID`
- Index `2`: The `Request Parameter` key equals `S_ID`

When RPA extracts a Session ID using the `Response Cookie` \(index `1`\), the corresponding attribute field is shown as:

The value of this field is the session ID RPA captured from the API traffic, such as `e1ab12d3-123d-e2de-a12f-d1ab5cde789f`.
* * *

## Benefits of rule mappingDirect link to heading(benefits-of-rule-mapping)

Harness’s mapping of session IDs helps you:
- Trace each session ID to the specific rule and identifier that captured it.
- Debug and refine rules according to your requirements.
- Correlate the sessions across API traffic for analysis and threat detection.

| [Previous Custom Authentication User Attribution](../../../../web-application-and-api-protection/settings/discovery/user-attribution-and-session-identification/custom-authentication-user-attribution.md) | [Next Label Management](../../../../web-application-and-api-protection/settings/discovery/label-management.md) |

Last updated 5 days ago

Was this helpful?
```
traceableai.session.<rule_id>.<session_identifier_index>.id
```
```
fd012c51-7891-45f8-bfd9-e5ea1023e7b2
```
```
traceableai.session.fd012c51-7891-45f8-bfd9-e5ea1023e7b2.1.id
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Session identification in Harness allows you to track user activity across multiple requests by extracting and analyzing session IDs from API traffic. This identification enables the viewing of a user’s session and facilitates the authentication, validation, and enforcement of protection policies for these users. Identifying sessions enables the Runtime Protection Agent \(RPA\) to effectively evaluate user behavior and enforce protection.