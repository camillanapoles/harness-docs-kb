---
title: "PII"
path: /sast-and-sca/prezero/customization/policies/sensitive-data-dictionary.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
# PII
DATA pii = VAR first name, last name, middle name, middle initials, full name, maiden name, player name, family name
DATA pii = VAR email, email addr, email address, alternate email
DATA pii = VAR phone number, phone, mobile, landline number, home phone number, home phone num, office phone number, office phone num, alternate phone num, alternate phone number, phone number extension
```
```
sl policy validate my-app-dictionary.policy
```
```
sl policy push myNewDictionary my-app-dictionary.policy
```
```bash
sl analyze --policy <policyLabel> --app <name>
```
```bash
sl analyze --policy ebad68...ff7e/myNewDictionary --app myApp ~/path/to/app
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article will show you how to modify the sensitive data dictionary Qwiet AI by Harness uses when analyzing your code.

> Detecting sensitive data leaks is a subscription-only feature; please reach out to Qwiet for more information.

## Step 1: Create a new file to hold new definitionsDirect link to heading(step-1-create-a-new-file-to-hold-new-definitions)

Use the Qwiet command-line interface to create a file to hold your newly defined dictionary. For this exercise, you'll create a file named `filepath/my-app-dictionary.policy` that uses the `no-dictionary` template provided by Qwiet:

```
sl policy create no-dictionary filepath/my-app-dictionary.policy
```
Make sure to change `filepath` to reflect the location you want to save your policy file.

## Step 2: Define your dictionaryDirect link to heading(step-2-define-your-dictionary)

Once you've created `my-app-dictionary.policy`, you can begin adding your sensitive-data directives to the file. Such directives have the following form:

```php
DATA $group = VAR $term1, ..., $term_n
```
Parameter

Description

`$group`

The name of the sensitive data group, e.g., `internalSecrets`

`$term1` ... `$term_n`

Keywords to search for

### ExampleDirect link to heading(example)

the Qwiet AI by Harness default policy contains the following directive to characterize highly-sensitive data:

```
DATA highlySensitive = VAR master key, cvv num, cvv, cvc num, cvc, encrypt key, crypt key
```
This directive instructs Qwiet AI by Harness to look for exact matches to the specified terms, any variations, and combinations of those terms. You can add \(or remove\) additional terms to the directive instructing Qwiet AI by Harness to look for the presence of sensitive variables in your code.

Let's say that you want to return a limited number of data-sensitive Personal Identifying Information \(PII\) categories. You want to find names, email addresses, and phone numbers while ignoring all other categories. To do so, you can append the following example to the `my-app-dictionary.policy` file:

The policy directive is, therefore:

**Please note that:**
- Variables are case insensitive
- Terms with spacing will match alternative forms \(e.g., `first name` will also find `first_name`, `first-name`, etc.\)

## Step 3: Validate your dictionary fileDirect link to heading(step-3-validate-your-dictionary-file)

Once you've defined your dictionary, validate the file by running the following command:

If your policy has syntax or semantic issues, you will receive a non-zero exit status code in return.

## Step 4: Upload the dictionary to Qwiet's repositoryDirect link to heading(step-4-upload-the-dictionary-to-qwiets-repository)

Before you can use your dictionary, you must upload it to the Qwiet repository using `sl policy push <policyLabel> <filepath>`:

If your upload is successful, you'll get in return the full name under which the dictionary file is available, e.g., `ebad68...ff7e/myNewDictionary:latest`. Note that:
- `ebad68...ff7e` is your Qwiet organization ID
- `myNewDictionary` is the policy label
- `latest` is the tag Qwiet assigned to the policy by default

## Step 5: Assign the dictionaryDirect link to heading(step-5-assign-the-dictionary)

Assigning the dictionary to your application ensures that Qwiet AI by Harness uses it the next time it analyzes the app's code:

Using the sample dictionary we created in this article, the sample command is, therefore:

At this point, you are ready to proceed with your next code analysis. In general, the number of sensitive-data categories in a modified dictionary is smaller than the default dictionary, so the number of results you see will likely be lower.

## ConclusionDirect link to heading(conclusion)

In this tutorial, you learned how to create a custom dictionary that identifies the sensitive data variables you provide and how to assign it for use with Qwiet AI by Harness.

| [Previous Exclude vulnerabilities with sanitization functions](../../../../sast-and-sca/prezero/customization/policies/policy-sanitization-function.md) | [Next UI](../../../../sast-and-sca/prezero/ui.md) |

Last updated 2 months ago

Was this helpful?
```
DATA pii = VAR first name, last name, middle name, middle initials, full name, maiden name, player name, family name
DATA pii = VAR email, email addr, email address, alternate email
DATA pii = VAR phone number, phone, mobile, landline number, home phone number, home phone num, office phone number, office phone num, alternate phone num, alternate phone number, phone number extension
```
```
IMPORT io.shiftleft/default