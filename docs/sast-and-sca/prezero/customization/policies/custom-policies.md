---
title: "custom-policies"
path: /sast-and-sca/prezero/customization/policies/custom-policies.md
depth: 4
in_degree: 9
out_degree: 2
images_b64: 0
---
## Qwiet AI by Harness policy templatesDirect link to heading(qwiet-ai-by-harness-policy-templates)

Qwiet AI by Harness offers two default policy templates that you can use as the foundation when creating new custom policies:
- **default**: creates a policy that imports all standard definitions used by Qwiet **and** the generic dictionary of sensitive data variables
- **no-dictionary**: creates a policy that *excludes* the use of Qwiet's generic dictionary of sensitive data variables; Qwiet only uses the standard definitions to identify vulnerabilities

We recommend using one of the default policy templates to create a custom policy instead of creating one from scratch.

## Creating a custom policyDirect link to heading(creating-a-custom-policy)

To create and use a custom policy, you will need to:
1. Create the new policy file
2. Write the policy definition
3. Validate your policy
4. Upload the policy to the Qwiet repository
5. Assign the policy to an application

### Step 1: Create a new policy fileDirect link to heading(step-1-create-a-new-policy-file)

Run the following to create a new policy file:

**Parameter**

**Description**

`default`

Indicates Qwiet AI by Harness should use the default policy template. Choose this or `no-dictionary`; do not use both

`no-dictionary`

Indicates Qwiet AI by Harness should use the policy template that omits the sensitive data dictionary; Choose this or `default`; do not use both

`<filepath>`

The location where you want Qwiet AI by Harness to create your new policy; policy files use the `.policy` extension

### Step 2: Write the policy definitionDirect link to heading(step-2-write-the-policy-definition)

Open your newly created policy file using a text editor. You can either:
- Write new policy definitions
- Edit the imported policy definitions \(if you created the file using the **default** policy as your template\)

### Step 3: Validate the new policyDirect link to heading(step-3-validate-the-new-policy)

After you write new policy definitions or edit the existing definitions, you must validate your new policy to make sure that there are no errors. To do so, run:

The file path to your policy

This command returns a non-zero exit status code if there is a problem with either your policy's syntax or semantics.

If there are no issues with your policy, you'll see a message similar to the following:

Otherwise, you'll receive a notification similar to the following with error-related information:

### Step 4: Upload the policy to the Qwiet repositoryDirect link to heading(step-4-upload-the-policy-to-the-qwiet-repository)

Qwiet AI by Harness can only use a policy if it is located in the Qwiet repository. To upload a custom policy, run:

`<policyLabel>`

The name of your new policy. You may use underscores, but you may not use hyphens \(e.g., `test-policy` isn't valid, but `test_policy` is valid\)

`<policyTag>`

**Optional.** The policy version \(e.g., if your policy is **myPolicy:0.0.1**, then your policy version is **0.0.1**\)

If you successfully upload your policy, Qwiet returns to the CLI your Org ID policy and tag:

You can check for this policy in the repository by using the **info** command. The **info** command lists all policies uploaded with the specified label available to you.

Please note that you must provide the *complete* policy name \(e.g., `<OrgId>/<policyLabel>:<policyTag>` \)

The name of the policy you want found; if omitted, Qwiet returns all available policies

**Optional.** The policy version \(e.g., if your policy is **myPolicy:0.0.1**, then your policy version is **0.0.1**\); if omitted, the response includes all authorized policies

You can expect a response similar to the following:

Since you can overwrite policy filenames, you may get multiple policy entries returned for a single table/tag.

### Step 5: Assign the new policyDirect link to heading(step-5-assign-the-new-policy)

When running Qwiet AI by Harness to analyze your application, you'll need to assign the policy for use with the app:

The name of the policy you want to be used for code analysis; if omitted, Qwiet uses its baseline policy

`name`

The name of your application

A sample command might look like the following:

## How to turn a custom policy into a default policyDirect link to heading(how-to-turn-a-custom-policy-into-a-default-policy)

If you find yourself using a custom policy frequently, you can turn it into a default policy that Qwiet AI by Harness automatically uses whenever it analyzes code:

Alternatively, you can also set a custom policy as the default policy for a specific application or application version \(instead of globally for use with all applications\):

When using a custom policy, Qwiet AI by Harness tends to identify fewer vulnerabilities in your application than when using a default policy.

## Editing a custom policyDirect link to heading(editing-a-custom-policy)

You can edit a custom policy at any time by opening the file up in a text editor, making the required changes, and saving the file. You will also need to and .

| [Previous About policies](../../../../sast-and-sca/prezero/customization/policies/about-policies.md) | [Next Use the default policy with best practices](../../../../sast-and-sca/prezero/customization/policies/best-practices.md) |

Last updated 2 months ago

Was this helpful?
```
sl policy create [default|no-dictionary] <filepath>
```
```
sl policy validate <filepath_to_policy>
```
```
policy `test-policy.policy` is valid
```
```
Error: policy verification failed: invalid policies:
Policy format error:
pos:   6:19
message: mismatched input 'ssn' expecting {'VAR', 'VAR_REGEX'}

[ERROR] policy verification failed: invalid policies:
Policy format error:
pos:   6:19
message: mismatched input 'ssn' expecting {'VAR', 'VAR_REGEX'}
 | issuer=/go/src/github.com/ShiftLeftSecurity/go-services/cmd/sl/main.go:1259
```
```
sl policy push <policyLabel>:<policyTag> <filepath>
```
```
uploaded policy: d64...2399/test_policy:latest
```
```
sl policy info <policyLabel>:<policyTag>
```
```
Found policies:
[1] Policy:
 Name: d64...99/test_policy
 Tag: latest
 Created at: 2020-06-02T11:43:30-05:00
 Updated at: 2020-06-02T11:43:30-05:00
 Hash: a0200f87452439017b6d1403d90919923ae739d048ac38b95fa490557f19ba4c
```
```bash
sl analyze --policy <policyLabel> --app <name>
```
```bash
sl analyze --policy d64f...399/test_policy:latest
```
```
sl policy assignment set <policyLabel>
```
```bash
sl policy assignment set --project <name> <policyLabel>:<policyTag>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article will show you how to create a custom policy for Qwiet AI by Harness.

> You must have administrative privileges to create or modify policies.